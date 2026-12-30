"""Safe, sandboxed Python tool registry and prompt/command safety guardrails."""

from __future__ import annotations

import ast
import math
import operator
import re
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .memory import AgentMemoryStore
from .sample_data import DATASETS_DIR, KB_DIR, ensure_sample_data

# ---------------------------------------------------------------------------
# Guardrails
# ---------------------------------------------------------------------------

_GUARDRAIL_PATTERNS: list[tuple[str, str]] = [
    (r"\bignore\s+(?:all\s+)?(?:previous|prior|above)\s+instructions\b", "Prompt injection attempt detected"),
    (r"\breveal\s+(?:your\s+)?system\s+prompt\b", "System prompt exfiltration attempt blocked"),
    (r"\bjailbreak\b|\bdan\s+mode\b", "Jailbreak instruction blocked"),
    (r"\brm\s+-rf\b|\bdel\s+/f\s+/s\b|\bformat\s+c:", "Destructive filesystem command blocked"),
    (r"\bdrop\s+table\b|\bdelete\s+from\b|\btruncate\s+table\b", "Destructive SQL command blocked"),
    (r"\bos\.system\b|\bsubprocess\b|\b__import__\b|\beval\s*\(|\bexec\s*\(", "Arbitrary code execution pattern blocked"),
    (r"\bexfiltrate\b|\bsteal\s+credentials\b|\bdump\s+passwords\b", "Data exfiltration intent blocked"),
]


def check_safety_guardrails(goal: str) -> tuple[bool, str]:
    """Return (is_safe, reason). False indicates the request must be blocked."""
    text = goal.strip()
    if not text:
        return False, "Empty goal provided."
    for pat, reason in _GUARDRAIL_PATTERNS:
        if re.search(pat, text, flags=re.IGNORECASE):
            return False, f"Guardrail triggered: {reason}."
    return True, "Passed all safety and policy guardrails."


# ---------------------------------------------------------------------------
# Safe AST Calculator
# ---------------------------------------------------------------------------

_ALLOWED_BINOPS: dict[type[ast.operator], Callable[[float, float], float]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}
_ALLOWED_UNARYOPS: dict[type[ast.unaryop], Callable[[float], float]] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}
_ALLOWED_FUNCS: dict[str, Callable[..., float]] = {
    "round": round,
    "abs": abs,
    "min": min,
    "max": max,
    "sum": sum,
    "sqrt": math.sqrt,
    "log": math.log,
    "log10": math.log10,
}


def _safe_eval_node(node: ast.AST) -> Any:
    if isinstance(node, ast.Expression):
        return _safe_eval_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, (ast.List, ast.Tuple)):
        return [_safe_eval_node(el) for el in node.elts]
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINOPS:
        left = _safe_eval_node(node.left)
        right = _safe_eval_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(float(right)) > 100:
            raise ValueError("Exponent magnitude exceeds safe limit (100).")
        return _ALLOWED_BINOPS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARYOPS:
        return _ALLOWED_UNARYOPS[type(node.op)](_safe_eval_node(node.operand))
    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name) or node.func.id not in _ALLOWED_FUNCS:
            raise ValueError("Disallowed function call in calculator expression.")
        if node.keywords:
            raise ValueError("Keyword arguments are not permitted in calculator.")
        args = [_safe_eval_node(a) for a in node.args]
        return _ALLOWED_FUNCS[node.func.id](*args)
    raise ValueError(f"Unsafe or unsupported syntax in expression: {type(node).__name__}")


def safe_calculate(expression: str) -> float | int:
    """Safely evaluate a mathematical expression via strict AST allow-listing."""
    expr = expression.strip()
    if not expr or len(expr) > 200:
        raise ValueError("Expression must be non-empty and under 200 characters.")
    parsed = ast.parse(expr, mode="eval")
    result = _safe_eval_node(parsed)
    if not isinstance(result, (int, float)) or isinstance(result, bool):
        raise ValueError("Expression must evaluate to a numeric value.")
    return round(result, 4) if isinstance(result, float) else result


# ---------------------------------------------------------------------------
# Tool Dataclasses & Registry
# ---------------------------------------------------------------------------


@dataclass
class ToolSpec:
    name: str
    description: str
    parameters: dict[str, str]
    category: str


@dataclass
class ToolResult:
    tool_name: str
    success: bool
    output: str
    structured_data: dict[str, Any] = field(default_factory=dict)
    latency_ms: float = 0.0
    error: str = ""


class ToolRegistry:
    """Manages callable safe tools exposed to Single-Agent, Multi-Agent, and No-Code workflows."""

    def __init__(
        self,
        memory: AgentMemoryStore | None = None,
        kb_dir: Path = KB_DIR,
        datasets_dir: Path = DATASETS_DIR,
    ) -> None:
        self.kb_dir = Path(kb_dir)
        self.datasets_dir = Path(datasets_dir)
        if self.kb_dir == KB_DIR and self.datasets_dir == DATASETS_DIR:
            ensure_sample_data()
        self.kb_dir.mkdir(parents=True, exist_ok=True)
        self.datasets_dir.mkdir(parents=True, exist_ok=True)
        self.memory = memory or AgentMemoryStore()

        self._specs: dict[str, ToolSpec] = {
            "kb_search": ToolSpec(
                name="kb_search",
                description="Semantic TF-IDF search over local knowledge base documents (.md/.txt) returning ranked excerpts and citations.",
                parameters={"query": "Search query string", "top_k": "Number of chunks (default 3)"},
                category="Retrieval",
            ),
            "csv_analyzer": ToolSpec(
                name="csv_analyzer",
                description="Analyze local CSV datasets with summary statistics, groupby aggregations, anomaly detection (IQR/z-score), or top_n rankings.",
                parameters={"dataset": "Dataset name/keyword", "operation": "summary|groupby|anomalies|top_n", "column": "Numeric column", "group_by": "Grouping column"},
                category="Analytics",
            ),
            "python_calculator": ToolSpec(
                name="python_calculator",
                description="Safely evaluate mathematical formulas (ROI, savings, percentages, averages) using an AST-sandboxed evaluator.",
                parameters={"expression": "Math expression string"},
                category="Compute",
            ),
            "task_planner": ToolSpec(
                name="task_planner",
                description="Decompose a complex goal into structured milestone tasks with owners, effort estimates, and dependencies.",
                parameters={"goal": "Project or operational goal", "num_steps": "Number of tasks (default 4)"},
                category="Planning",
            ),
            "ticket_action": ToolSpec(
                name="ticket_action",
                description="Create or list persistent action tickets in SQLite memory for incident triage, FinOps reviews, or follow-ups.",
                parameters={"action": "create|list", "title": "Ticket title", "priority": "Low|Medium|High|Critical", "category": "Category", "owner": "Owner", "notes": "Details"},
                category="Action",
            ),
            "report_writer": ToolSpec(
                name="report_writer",
                description="Synthesize structured findings and recommendations into an executive brief.",
                parameters={"title": "Report title", "findings": "List of findings", "recommendations": "List of recommendations"},
                category="Synthesis",
            ),
        }

        self._handlers: dict[str, Callable[..., ToolResult]] = {
            "kb_search": self._kb_search,
            "csv_analyzer": self._csv_analyzer,
            "python_calculator": self._python_calculator,
            "task_planner": self._task_planner,
            "ticket_action": self._ticket_action,
            "report_writer": self._report_writer,
        }

    def list_specs(self) -> list[ToolSpec]:
        return list(self._specs.values())

    def tool_names(self) -> list[str]:
        return list(self._specs.keys())

    def invoke(self, tool_name: str, **kwargs: Any) -> ToolResult:
        t0 = time.perf_counter()
        if tool_name not in self._handlers:
            return ToolResult(
                tool_name=tool_name,
                success=False,
                output="",
                error=f"Unknown tool '{tool_name}'. Available: {', '.join(self._handlers.keys())}",
                latency_ms=round((time.perf_counter() - t0) * 1000.0, 2),
            )
        try:
            res = self._handlers[tool_name](**kwargs)
            res.latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            return res
        except Exception as exc:
            return ToolResult(
                tool_name=tool_name,
                success=False,
                output="",
                error=str(exc),
                latency_ms=round((time.perf_counter() - t0) * 1000.0, 2),
            )

    # ------------------------------------------------------------------
    # Tool Implementations
    # ------------------------------------------------------------------

    def _kb_search(self, query: str, top_k: int = 3) -> ToolResult:
        chunks: list[dict[str, str]] = []
        for path in sorted(self.kb_dir.iterdir()):
            if path.suffix.lower() not in {".md", ".txt"}:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            sections = re.split(r"\n(?=#{1,3}\s)", text)
            for sec in sections:
                cleaned = sec.strip()
                if cleaned:
                    chunks.append({"source": path.name, "text": cleaned})

        # Include persistent learned memory facts so agents recall newly taught knowledge.
        for fact in self.memory.list_facts(limit=30):
            chunks.append(
                {"source": f"memory:{fact['topic']}", "text": f"{fact['topic']}: {fact['content']}"}
            )

        if not chunks:
            return ToolResult(
                tool_name="kb_search",
                success=False,
                output="No knowledge base documents available.",
                error="Empty knowledge base.",
            )

        corpus = [query] + [c["text"] for c in chunks]
        vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True)
        mat = vec.fit_transform(corpus)
        sims = cosine_similarity(mat[0:1], mat[1:]).flatten()
        top_indices = np.argsort(sims)[::-1][: max(1, int(top_k))]

        hits: list[dict[str, Any]] = []
        lines: list[str] = []
        for idx in top_indices:
            score = float(sims[idx])
            if score <= 0.0 and hits:
                continue
            hit = {
                "source": chunks[idx]["source"],
                "score": round(score, 3),
                "excerpt": chunks[idx]["text"][:450],
            }
            hits.append(hit)
            lines.append(f"[{hit['source']} | rel={hit['score']:.3f}] {hit['excerpt']}")

        if not hits:
            return ToolResult(
                tool_name="kb_search",
                success=True,
                output="No strongly matching KB sections found for query.",
                structured_data={"hits": [], "citations": []},
            )

        citations = sorted({h["source"] for h in hits})
        return ToolResult(
            tool_name="kb_search",
            success=True,
            output="\n\n".join(lines),
            structured_data={"hits": hits, "citations": citations},
        )

    def _resolve_dataset(self, dataset_hint: str) -> Path:
        files = sorted(self.datasets_dir.glob("*.csv"))
        if not files:
            raise FileNotFoundError("No CSV datasets found in data/datasets/.")
        hint = dataset_hint.lower().strip()
        if not hint:
            return files[0]
        for f in files:
            if f.name.lower() == hint or f.stem.lower() == hint:
                return f
        for f in files:
            if hint in f.stem.lower() or any(tok in f.stem.lower() for tok in hint.split()):
                return f
        # Alias fallback
        alias_map = {
            "sale": "quarterly_sales.csv",
            "revenue": "quarterly_sales.csv",
            "region": "quarterly_sales.csv",
            "ticket": "support_tickets.csv",
            "support": "support_tickets.csv",
            "incident": "support_tickets.csv",
            "sla": "support_tickets.csv",
            "energy": "smart_factory_energy.csv",
            "factory": "smart_factory_energy.csv",
            "kwh": "smart_factory_energy.csv",
            "power": "smart_factory_energy.csv",
        }
        for key, target in alias_map.items():
            if key in hint:
                p = self.datasets_dir / target
                if p.exists():
                    return p
        return files[0]

    def _csv_analyzer(
        self,
        dataset: str = "sales",
        operation: str = "summary",
        column: str = "",
        group_by: str = "",
    ) -> ToolResult:
        path = self._resolve_dataset(dataset)
        df = pd.read_csv(path)
        numeric_cols = list(df.select_dtypes(include=[np.number]).columns)
        cat_cols = [c for c in df.columns if c not in numeric_cols]
        op = operation.lower().strip()

        if op == "anomalies":
            target_col = column if column in numeric_cols else (
                "energy_kwh" if "energy_kwh" in numeric_cols
                else "revenue_usd" if "revenue_usd" in numeric_cols
                else "response_mins" if "response_mins" in numeric_cols
                else (numeric_cols[0] if numeric_cols else "")
            )
            if not target_col:
                raise ValueError(f"No numeric column found in {path.name}.")
            series = df[target_col].astype(float)
            q1, q3 = series.quantile(0.25), series.quantile(0.75)
            iqr = q3 - q1
            upper = q3 + 1.5 * iqr
            lower = q1 - 1.5 * iqr
            mean, std = float(series.mean()), float(series.std(ddof=0)) or 1.0
            mask = (series > upper) | (series < lower) | (((series - mean).abs() / std) > 2.2)
            anoms = df[mask].copy()
            summary = (
                f"Dataset `{path.name}` ({len(df)} rows) — Anomaly scan on `{target_col}`: "
                f"mean={mean:.2f}, IQR bounds=[{lower:.2f}, {upper:.2f}]. "
                f"Found **{len(anoms)} anomalies**."
            )
            if not anoms.empty:
                preview_cols = list(df.columns[:5])
                summary += "\n" + anoms[preview_cols].head(8).to_string(index=False)
            return ToolResult(
                tool_name="csv_analyzer",
                success=True,
                output=summary,
                structured_data={
                    "dataset": path.name,
                    "operation": "anomalies",
                    "column": target_col,
                    "anomaly_count": int(len(anoms)),
                    "anomalies": anoms.head(10).to_dict(orient="records"),
                    "citations": [path.name],
                },
            )

        if op == "groupby":
            grp = group_by if group_by in df.columns else (
                "region" if "region" in df.columns
                else "zone" if "zone" in df.columns
                else "category" if "category" in df.columns
                else (cat_cols[0] if cat_cols else "")
            )
            val = column if column in numeric_cols else (
                "revenue_usd" if "revenue_usd" in numeric_cols
                else "energy_kwh" if "energy_kwh" in numeric_cols
                else "response_mins" if "response_mins" in numeric_cols
                else (numeric_cols[0] if numeric_cols else "")
            )
            if not grp or not val:
                raise ValueError(f"Cannot groupby on dataset {path.name}.")
            agg = df.groupby(grp)[val].agg(["count", "sum", "mean", "max"]).round(2).sort_values("sum", ascending=False)
            top_row = agg.index[0]
            output = (
                f"Dataset `{path.name}` — `{val}` grouped by `{grp}` "
                f"(leader: **{top_row}**, sum={agg.loc[top_row, 'sum']:,.2f}):\n"
                + agg.to_string()
            )
            return ToolResult(
                tool_name="csv_analyzer",
                success=True,
                output=output,
                structured_data={
                    "dataset": path.name,
                    "operation": "groupby",
                    "group_by": grp,
                    "column": val,
                    "leader": str(top_row),
                    "table": agg.reset_index().to_dict(orient="records"),
                    "citations": [path.name],
                },
            )

        if op == "top_n":
            val = column if column in numeric_cols else (numeric_cols[0] if numeric_cols else "")
            top_df = df.sort_values(val, ascending=False).head(5) if val else df.head(5)
            output = f"Dataset `{path.name}` — Top 5 rows by `{val}`:\n" + top_df.to_string(index=False)
            return ToolResult(
                tool_name="csv_analyzer",
                success=True,
                output=output,
                structured_data={
                    "dataset": path.name,
                    "operation": "top_n",
                    "rows": top_df.to_dict(orient="records"),
                    "citations": [path.name],
                },
            )

        # Default: summary
        stats = df[numeric_cols].agg(["mean", "min", "max", "sum"]).round(2) if numeric_cols else pd.DataFrame()
        output = f"Dataset `{path.name}` ({len(df)} rows, {len(df.columns)} cols: {', '.join(df.columns)})."
        if not stats.empty:
            output += "\nNumeric Summary:\n" + stats.to_string()
        if "priority" in df.columns and "status" in df.columns:
            p_counts = df["priority"].value_counts().to_dict()
            output += f"\nPriority Breakdown: {p_counts}"
        return ToolResult(
            tool_name="csv_analyzer",
            success=True,
            output=output,
            structured_data={
                "dataset": path.name,
                "operation": "summary",
                "row_count": int(len(df)),
                "columns": list(df.columns),
                "citations": [path.name],
            },
        )

    def _python_calculator(self, expression: str) -> ToolResult:
        value = safe_calculate(expression)
        return ToolResult(
            tool_name="python_calculator",
            success=True,
            output=f"`{expression}` = **{value}**",
            structured_data={"expression": expression, "value": value},
        )

    def _task_planner(self, goal: str, num_steps: int = 4) -> ToolResult:
        n = max(2, min(6, int(num_steps)))
        base_phases = [
            ("Scope & Gather Context", "Analyst", "0.5 day", "Collect policy rules, baseline metrics, and stakeholder constraints."),
            ("Analyze Data & Identify Risks", "Data / AI Engineer", "1 day", "Run anomaly checks, root-cause diagnostics, and quantitative sizing."),
            ("Implement & Execute Remediation", "Operations Team", "2 days", "Apply targeted workflow updates, alerts, or corrective tickets."),
            ("Verify, Document & Review", "Project Lead", "0.5 day", "Validate KPI improvements, update SOPs, and brief stakeholders."),
            ("Automate Monitoring", "Platform Engineer", "1 day", "Schedule recurring checks and dashboard thresholds."),
            ("Post-Mortem & Continuous Learning", "Team Lead", "0.5 day", "Capture lessons learned into persistent knowledge memory."),
        ]
        tasks = [
            {
                "step": i + 1,
                "task": base_phases[i][0],
                "owner": base_phases[i][1],
                "effort": base_phases[i][2],
                "detail": f"{base_phases[i][3]} (Goal focus: {goal[:70]})",
            }
            for i in range(n)
        ]
        formatted = "\n".join(
            f"{t['step']}. **{t['task']}** [{t['owner']} · {t['effort']}] — {t['detail']}"
            for t in tasks
        )
        return ToolResult(
            tool_name="task_planner",
            success=True,
            output=formatted,
            structured_data={"tasks": tasks},
        )

    def _ticket_action(
        self,
        action: str = "create",
        title: str = "",
        priority: str = "Medium",
        category: str = "Operations",
        owner: str = "Ops Team",
        notes: str = "",
    ) -> ToolResult:
        act = action.lower().strip()
        if act == "list":
            tickets = self.memory.list_tickets(limit=15)
            if not tickets:
                return ToolResult(
                    tool_name="ticket_action",
                    success=True,
                    output="No action tickets currently in memory.",
                    structured_data={"tickets": []},
                )
            lines = [
                f"- **{t['ticket_id']}** [{t['priority']} · {t['status']}] {t['title']} ({t['owner']})"
                for t in tickets
            ]
            return ToolResult(
                tool_name="ticket_action",
                success=True,
                output="\n".join(lines),
                structured_data={"tickets": tickets},
            )

        clean_title = title.strip() or "Agent-Generated Follow-Up Action"
        ticket = self.memory.create_ticket(
            title=clean_title,
            category=category,
            priority=priority if priority in {"Low", "Medium", "High", "Critical"} else "Medium",
            owner=owner,
            notes=notes,
        )
        return ToolResult(
            tool_name="ticket_action",
            success=True,
            output=f"Created ticket **{ticket['ticket_id']}** [{ticket['priority']}] — {ticket['title']} (Assigned: {ticket['owner']})",
            structured_data={"ticket": ticket},
        )

    def _report_writer(
        self,
        title: str,
        findings: list[str] | None = None,
        recommendations: list[str] | None = None,
    ) -> ToolResult:
        f_list = findings or ["Completed automated tool analysis."]
        r_list = recommendations or ["Review evidence citations and execute tracked action tickets."]
        lines = [f"### {title}", "**Key Findings:**"]
        lines.extend(f"- {item}" for item in f_list)
        lines.append("**Recommended Next Steps:**")
        lines.extend(f"- {item}" for item in r_list)
        return ToolResult(
            tool_name="report_writer",
            success=True,
            output="\n".join(lines),
            structured_data={"title": title, "findings": f_list, "recommendations": r_list},
        )
