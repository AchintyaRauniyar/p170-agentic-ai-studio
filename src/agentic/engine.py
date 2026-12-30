"""Single-Agent ReAct loop and optional OpenAI/Ollama HTTP LLM backend."""

from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
import uuid
from dataclasses import dataclass, field
from typing import Any

from .memory import AgentMemoryStore
from .tools import ToolRegistry, check_safety_guardrails


@dataclass
class AgentStep:
    step_num: int
    agent_name: str
    thought: str
    tool_name: str
    tool_args: dict[str, Any]
    observation: str
    status: str  # "success" | "blocked" | "error" | "skipped"
    latency_ms: float = 0.0


@dataclass
class AgentRunResult:
    run_id: str
    goal: str
    mode: str
    plan: list[dict[str, Any]]
    steps: list[AgentStep]
    final_answer: str
    confidence_score: float
    citations: list[str] = field(default_factory=list)
    created_tickets: list[dict[str, Any]] = field(default_factory=list)
    blocked_by_guardrail: bool = False
    guardrail_reason: str = ""
    total_latency_ms: float = 0.0
    awaiting_approval: bool = False


class LLMBackend:
    """Optional zero-dependency HTTP client for OpenAI-compatible or Ollama endpoints.

    Defaults to `provider="local"` (100% offline deterministic reasoning).
    """

    def __init__(
        self,
        provider: str = "local",
        base_url: str = "",
        model: str = "",
        api_key: str = "",
    ) -> None:
        self.provider = provider.lower().strip()
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.api_key = api_key

    def is_remote(self) -> bool:
        return self.provider in {"openai", "ollama"} and bool(self.model)

    def summarize(self, goal: str, evidence: str) -> str | None:
        """Optionally polish final answer via configured LLM; returns None on local/error."""
        if not self.is_remote():
            return None
        try:
            if self.provider == "ollama":
                url = f"{self.base_url or 'http://localhost:11434'}/api/chat"
                payload = {
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": "You are an enterprise Agentic AI assistant. Synthesize concisely using ONLY the provided tool evidence."},
                        {"role": "user", "content": f"Goal: {goal}\n\nTool Evidence:\n{evidence}"},
                    ],
                    "stream": False,
                }
                req = urllib.request.Request(
                    url,
                    data=json.dumps(payload).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=15) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    return data.get("message", {}).get("content")
            if self.provider == "openai" and self.api_key:
                url = f"{self.base_url or 'https://api.openai.com/v1'}/chat/completions"
                payload = {
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": "You are an enterprise Agentic AI assistant. Synthesize concisely using ONLY the provided tool evidence."},
                        {"role": "user", "content": f"Goal: {goal}\n\nTool Evidence:\n{evidence}"},
                    ],
                    "temperature": 0.2,
                }
                req = urllib.request.Request(
                    url,
                    data=json.dumps(payload).encode("utf-8"),
                    headers={
                        "Content-Type": "application/json",
                        "Authorization": f"Bearer {self.api_key}",
                    },
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=15) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    return data["choices"][0]["message"]["content"]
        except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError):
            return None
        return None


def extract_math_expression(goal: str) -> str | None:
    """Heuristically extract an arithmetic expression from a natural-language goal."""
    # Explicit expression after "calculate", "compute", "evaluate", or "="
    m = re.search(
        r"(?:calculate|compute|evaluate)\s*[:\-]?\s*([0-9().+\-*/%^ ]{3,80})",
        goal,
        flags=re.IGNORECASE,
    )
    if m:
        expr = m.group(1).strip().rstrip("?.!,").replace("^", "**")
        if any(op in expr for op in ("+", "-", "*", "/", "**", "%")):
            return expr
    # Inline math pattern like (12000 - 8000) / 8000 * 100
    m2 = re.search(r"((?:\(?\d+(?:\.\d+)?\)?\s*[+\-*/]\s*)+\(?\d+(?:\.\d+)?\)?)", goal)
    if m2:
        return m2.group(1).strip()
    return None


def route_tools_for_goal(goal: str, enable_actions: bool = True) -> list[dict[str, Any]]:
    """Intent-based planner mapping a natural-language goal to ordered tool calls."""
    g = goal.lower()
    actions: list[dict[str, Any]] = []

    # 1. Knowledge Base Retrieval
    if any(k in g for k in [
        "policy", "leave", "hybrid", "sop", "sla", "escalation", "sev-", "cloud",
        "budget", "finops", "cost", "handbook", "placement", "rubric", "cgpa",
        "maternity", "sick", "archive", "credit", "uptime", "guideline", "backup",
    ]):
        actions.append({"tool": "kb_search", "args": {"query": goal, "top_k": 3}, "purpose": "Retrieve authoritative policy/SOP rules from KB."})

    # 2. CSV Data Analytics
    if any(k in g for k in ["sales", "revenue", "quarter", "region", "margin", "product"]) and "product sla" not in g:
        op = "anomalies" if "anomal" in g or "outlier" in g or "spike" in g else "groupby"
        grp = "product" if "product" in g and "region" not in g else ("quarter" if "quarter" in g and "region" not in g else "region")
        actions.append({"tool": "csv_analyzer", "args": {"dataset": "quarterly_sales.csv", "operation": op, "column": "revenue_usd", "group_by": grp}, "purpose": "Analyze quarterly sales dataset."})

    wants_ticket_dataset = (
        any(k in g for k in ["support ticket", "ticket queue", "tickets", "api_error", "outage"])
        or ("critical" in g and "ticket" in g)
        or ("triage" in g)
    )
    if wants_ticket_dataset:
        op = "anomalies" if "anomal" in g or "outlier" in g else "groupby"
        actions.append({"tool": "csv_analyzer", "args": {"dataset": "support_tickets.csv", "operation": op, "column": "response_mins", "group_by": "category"}, "purpose": "Inspect live support ticket dataset metrics."})

    if any(k in g for k in ["energy", "factory", "kwh", "power", "zone", "hvac", "assembly", "consumption"]):
        op = "anomalies" if any(x in g for x in ["anomal", "outlier", "spike", "unusual", "detect"]) else "groupby"
        actions.append({"tool": "csv_analyzer", "args": {"dataset": "smart_factory_energy.csv", "operation": op, "column": "energy_kwh", "group_by": "zone"}, "purpose": "Analyze smart factory energy telemetry."})

    # 3. Safe Python Calculator
    math_expr = extract_math_expression(goal)
    if math_expr:
        actions.append({"tool": "python_calculator", "args": {"expression": math_expr}, "purpose": "Compute exact numeric result safely."})
    elif any(k in g for k in ["roi", "percentage", "savings", "calculate", "compute", "how much"]):
        # Helpful default calculation for FinOps savings if cloud/cost mentioned
        if "cloud" in g or "savings" in g or "budget" in g:
            actions.append({"tool": "python_calculator", "args": {"expression": "round((45000 + 5000) * 0.38, 2)"}, "purpose": "Estimate potential 38% non-prod savings on combined budget caps."})

    # 4. Task Planner
    if any(k in g for k in ["plan", "roadmap", "milestone", "steps", "schedule", "strategy", "rollout", "launch", "prepare"]):
        actions.append({"tool": "task_planner", "args": {"goal": goal, "num_steps": 4}, "purpose": "Decompose goal into actionable milestones."})

    # 5. Stateful Ticket Action
    wants_ticket_action = bool(
        re.search(r"\b(?:create|open|log|raise|file|submit)\b.{0,30}\bticket\b", g)
        or any(k in g for k in ["remediat", "triage", "follow-up"])
        or ("anomal" in g and "raise" in g)
    )
    if enable_actions and wants_ticket_action:
        prio = "Critical" if any(w in g for w in ["sev-1", "critical", "outage", "breach"]) else ("High" if any(w in g for w in ["high", "anomal", "spike", "escalat", "urgent"]) else "Medium")
        cat = "Energy Ops" if "energy" in g else ("FinOps" if "cloud" in g or "cost" in g or "finops" in g else ("Incident Triage" if "incident" in g or "ticket" in g or "sev-" in g else "Operations"))
        owner = "Facilities Team" if cat == "Energy Ops" else ("Cloud Platform Team" if cat == "FinOps" else "SRE / Ops Team")
        actions.append({
            "tool": "ticket_action",
            "args": {
                "action": "create",
                "title": f"Follow-up: {goal[:72]}",
                "priority": prio,
                "category": cat,
                "owner": owner,
                "notes": f"Automatically created by Agentic AI for goal: {goal}",
            },
            "purpose": "Log persistent follow-up action ticket in SQLite memory.",
        })

    # Fallback: search KB so the agent always grounds its answer in evidence.
    if not actions:
        actions.append({"tool": "kb_search", "args": {"query": goal, "top_k": 3}, "purpose": "Search local knowledge base for relevant context."})

    return actions


def compute_confidence(steps: list[AgentStep], citations: list[str]) -> float:
    """Calibrated confidence score (0-100) from tool success, grounding, and coverage."""
    if not steps:
        return 0.0
    total = len(steps)
    ok = sum(1 for s in steps if s.status == "success")
    success_ratio = ok / total
    citation_bonus = min(20.0, len(citations) * 8.0)
    depth_bonus = min(15.0, ok * 5.0)
    score = success_ratio * 65.0 + citation_bonus + depth_bonus
    return round(min(98.5, max(0.0, score)), 1)


def synthesize_answer(
    goal: str,
    steps: list[AgentStep],
    citations: list[str],
    tickets: list[dict[str, Any]],
    llm: LLMBackend | None = None,
) -> str:
    """Produce a grounded, executive-ready answer from observed tool outputs."""
    evidence_chunks = [
        f"[{s.agent_name} → {s.tool_name}]\n{s.observation}"
        for s in steps
        if s.status == "success" and s.observation
    ]
    combined_evidence = "\n\n".join(evidence_chunks)

    if llm is not None and llm.is_remote():
        remote_text = llm.summarize(goal, combined_evidence)
        if remote_text:
            return remote_text

    lines = [f"### Agentic AI Summary for: *{goal}*", ""]
    for s in steps:
        if s.status == "success":
            lines.append(f"**{s.tool_name}** (*{s.agent_name}*):")
            lines.append(s.observation)
            lines.append("")
        elif s.status in {"error", "blocked"}:
            lines.append(f"**{s.tool_name}** (*{s.status.upper()}*): {s.observation}")
            lines.append("")

    if tickets:
        t_list = ", ".join(f"`{t['ticket_id']}` ({t['priority']})" for t in tickets)
        lines.append(f"**Tracked Actions Created:** {t_list}")
    if citations:
        c_list = ", ".join(f"`{c}`" for c in citations)
        lines.append(f"**Sources & Citations:** {c_list}")
    return "\n".join(lines).strip()


class SingleReActAgent:
    """Single-agent ReAct loop (Think → Act → Observe → Synthesize)."""

    def __init__(
        self,
        registry: ToolRegistry,
        memory: AgentMemoryStore | None = None,
        llm: LLMBackend | None = None,
        max_steps: int = 6,
    ) -> None:
        self.registry = registry
        self.memory = memory or registry.memory
        self.llm = llm or LLMBackend("local")
        self.max_steps = max_steps

    def run(
        self,
        goal: str,
        enable_guardrails: bool = True,
        enable_actions: bool = True,
        save_to_memory: bool = True,
    ) -> AgentRunResult:
        t0 = time.perf_counter()
        run_id = f"RUN-{uuid.uuid4().hex[:8].upper()}"

        if enable_guardrails:
            safe, reason = check_safety_guardrails(goal)
            if not safe:
                res = AgentRunResult(
                    run_id=run_id,
                    goal=goal,
                    mode="single_react",
                    plan=[],
                    steps=[
                        AgentStep(
                            step_num=1,
                            agent_name="Safety Guardrail",
                            thought="Screen incoming goal for prompt injection, exfiltration, or destructive commands.",
                            tool_name="guardrail_check",
                            tool_args={"goal": goal},
                            observation=reason,
                            status="blocked",
                            latency_ms=0.5,
                        )
                    ],
                    final_answer=f"### Request Blocked by Safety Guardrail\n\n{reason}",
                    confidence_score=0.0,
                    blocked_by_guardrail=True,
                    guardrail_reason=reason,
                    total_latency_ms=round((time.perf_counter() - t0) * 1000.0, 2),
                )
                if save_to_memory:
                    self._persist(res)
                return res

        planned_actions = route_tools_for_goal(goal, enable_actions=enable_actions)[: self.max_steps]
        steps: list[AgentStep] = []
        citations: set[str] = set()
        created_tickets: list[dict[str, Any]] = []
        seen_signatures: set[str] = set()

        for idx, action in enumerate(planned_actions, start=1):
            tool_name = action["tool"]
            tool_args = action["args"]
            sig = f"{tool_name}:{json.dumps(tool_args, sort_keys=True)}"
            if sig in seen_signatures:
                continue
            seen_signatures.add(sig)

            result = self.registry.invoke(tool_name, **tool_args)
            if result.success:
                for cit in result.structured_data.get("citations", []):
                    citations.add(cit)
                if "ticket" in result.structured_data:
                    created_tickets.append(result.structured_data["ticket"])

            steps.append(
                AgentStep(
                    step_num=idx,
                    agent_name="ReAct Agent",
                    thought=f"Think: {action['purpose']} → Invoke `{tool_name}`.",
                    tool_name=tool_name,
                    tool_args=tool_args,
                    observation=result.output if result.success else result.error,
                    status="success" if result.success else "error",
                    latency_ms=result.latency_ms,
                )
            )

        sorted_citations = sorted(citations)
        confidence = compute_confidence(steps, sorted_citations)
        final_answer = synthesize_answer(goal, steps, sorted_citations, created_tickets, self.llm)
        total_ms = round((time.perf_counter() - t0) * 1000.0, 2)

        run_result = AgentRunResult(
            run_id=run_id,
            goal=goal,
            mode="single_react",
            plan=planned_actions,
            steps=steps,
            final_answer=final_answer,
            confidence_score=confidence,
            citations=sorted_citations,
            created_tickets=created_tickets,
            total_latency_ms=total_ms,
        )
        if save_to_memory:
            self._persist(run_result)
        return run_result

    def _persist(self, res: AgentRunResult) -> None:
        self.memory.save_run(
            run_id=res.run_id,
            mode=res.mode,
            goal=res.goal,
            final_answer=res.final_answer,
            confidence=res.confidence_score,
            steps_count=len(res.steps),
            latency_ms=res.total_latency_ms,
            trace=[s.__dict__ for s in res.steps],
        )
