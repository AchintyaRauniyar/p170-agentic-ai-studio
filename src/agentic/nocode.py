"""No-Code / Low-Code Agentic AI workflow schema, executor, JSON I/O, and Python code generator."""

from __future__ import annotations

import json
import time
import uuid
from dataclasses import asdict, dataclass, field
from typing import Any

from .engine import AgentRunResult, AgentStep, compute_confidence, route_tools_for_goal, synthesize_answer
from .memory import AgentMemoryStore
from .tools import ToolRegistry, check_safety_guardrails


@dataclass
class WorkflowNode:
    node_id: str
    name: str
    role: str
    instructions: str
    allowed_tools: list[str] = field(default_factory=list)
    require_approval: bool = False
    max_steps: int = 2


@dataclass
class WorkflowSpec:
    workflow_id: str
    name: str
    description: str
    min_confidence: float = 70.0
    enable_guardrails: bool = True
    nodes: list[WorkflowNode] = field(default_factory=list)


WORKFLOW_TEMPLATES: dict[str, WorkflowSpec] = {
    "Enterprise Support & Incident Triage Agent": WorkflowSpec(
        workflow_id="wf_incident_triage",
        name="Enterprise Support & Incident Triage Agent",
        description="Checks IT SOP/SLA policies, analyzes support tickets, opens prioritized escalation tickets (with optional human approval), and synthesizes a brief.",
        min_confidence=70.0,
        enable_guardrails=True,
        nodes=[
            WorkflowNode(
                node_id="n1",
                name="Policy & SLA Lookup",
                role="Knowledge Agent",
                instructions="Search IT Incident SOP and Product SLA policies for matching response targets.",
                allowed_tools=["kb_search"],
            ),
            WorkflowNode(
                node_id="n2",
                name="Ticket Queue Analyzer",
                role="Data Agent",
                instructions="Inspect support_tickets.csv to surface escalated categories and response latency.",
                allowed_tools=["csv_analyzer", "python_calculator"],
            ),
            WorkflowNode(
                node_id="n3",
                name="Escalation Ticket Creator",
                role="Action Agent",
                instructions="Create a prioritized follow-up action ticket inside SQLite memory.",
                allowed_tools=["ticket_action"],
                require_approval=True,
            ),
            WorkflowNode(
                node_id="n4",
                name="Executive Summary Writer",
                role="Verifier Agent",
                instructions="Synthesize findings, citations, and next steps into a concise brief.",
                allowed_tools=["report_writer"],
            ),
        ],
    ),
    "Autonomous Data Analyst & Anomaly Reporter": WorkflowSpec(
        workflow_id="wf_data_analyst",
        name="Autonomous Data Analyst & Anomaly Reporter",
        description="Detects statistical outliers in CSV datasets, computes impact formulas safely, and generates a structured recommendation report.",
        min_confidence=70.0,
        enable_guardrails=True,
        nodes=[
            WorkflowNode(
                node_id="n1",
                name="Anomaly & KPI Scanner",
                role="Data Agent",
                instructions="Scan CSV telemetry/sales data for statistical anomalies and top leaders.",
                allowed_tools=["csv_analyzer"],
            ),
            WorkflowNode(
                node_id="n2",
                name="Numeric Verifier",
                role="Compute Agent",
                instructions="Run safe AST calculations for ratios, savings, or ROI.",
                allowed_tools=["python_calculator"],
            ),
            WorkflowNode(
                node_id="n3",
                name="Insight Brief Generator",
                role="Reporter Agent",
                instructions="Produce a concise executive summary grounded in computed data.",
                allowed_tools=["report_writer"],
            ),
        ],
    ),
    "Policy & Campus Operations Copilot": WorkflowSpec(
        workflow_id="wf_policy_copilot",
        name="Policy & Campus Operations Copilot",
        description="Answers HR, FinOps, and Campus Placement Handbook queries with ranked citations and creates structured preparation plans.",
        min_confidence=65.0,
        enable_guardrails=True,
        nodes=[
            WorkflowNode(
                node_id="n1",
                name="Document Retriever",
                role="Research Agent",
                instructions="Retrieve top relevant policy/handbook sections using TF-IDF similarity.",
                allowed_tools=["kb_search"],
            ),
            WorkflowNode(
                node_id="n2",
                name="Action Plan Builder",
                role="Planner Agent",
                instructions="Generate a milestone checklist aligned with retrieved guidelines.",
                allowed_tools=["task_planner"],
            ),
        ],
    ),
    "End-to-End Project Planning & Ticket Automation": WorkflowSpec(
        workflow_id="wf_project_automation",
        name="End-to-End Project Planning & Ticket Automation",
        description="Combines knowledge retrieval, milestone planning, and persistent ticket logging with human-in-the-loop sign-off.",
        min_confidence=70.0,
        enable_guardrails=True,
        nodes=[
            WorkflowNode(
                node_id="n1",
                name="Context Gatherer",
                role="Research Agent",
                instructions="Search policies and datasets relevant to the user goal.",
                allowed_tools=["kb_search", "csv_analyzer"],
            ),
            WorkflowNode(
                node_id="n2",
                name="Milestone Decomposer",
                role="Planner Agent",
                instructions="Break the goal into concrete milestone tasks with owners and effort.",
                allowed_tools=["task_planner"],
            ),
            WorkflowNode(
                node_id="n3",
                name="Ticket Automation",
                role="Action Agent",
                instructions="Log the kickoff action ticket into persistent SQLite storage.",
                allowed_tools=["ticket_action"],
                require_approval=True,
            ),
        ],
    ),
}


def workflow_to_json(spec: WorkflowSpec) -> str:
    """Serialize a WorkflowSpec to pretty declarative JSON (low-code format)."""
    return json.dumps(asdict(spec), indent=2)


def workflow_from_json(raw_json: str) -> WorkflowSpec:
    """Deserialize and validate a low-code JSON workflow definition."""
    data = json.loads(raw_json)
    if not isinstance(data, dict) or "name" not in data or "nodes" not in data:
        raise ValueError("Workflow JSON must contain 'name' and 'nodes' keys.")
    nodes: list[WorkflowNode] = []
    for idx, n in enumerate(data["nodes"], start=1):
        if not isinstance(n, dict) or "name" not in n:
            raise ValueError(f"Node #{idx} must be an object with a 'name'.")
        nodes.append(
            WorkflowNode(
                node_id=str(n.get("node_id", f"n{idx}")),
                name=str(n["name"]),
                role=str(n.get("role", "Agent")),
                instructions=str(n.get("instructions", "")),
                allowed_tools=[str(t) for t in n.get("allowed_tools", [])],
                require_approval=bool(n.get("require_approval", False)),
                max_steps=int(n.get("max_steps", 2)),
            )
        )
    return WorkflowSpec(
        workflow_id=str(data.get("workflow_id", f"wf_{uuid.uuid4().hex[:6]}")),
        name=str(data["name"]),
        description=str(data.get("description", "")),
        min_confidence=float(data.get("min_confidence", 70.0)),
        enable_guardrails=bool(data.get("enable_guardrails", True)),
        nodes=nodes,
    )


def execute_workflow(
    spec: WorkflowSpec,
    goal: str,
    registry: ToolRegistry,
    memory: AgentMemoryStore | None = None,
    approved: bool = True,
    save_to_memory: bool = True,
) -> AgentRunResult:
    """Execute a custom No-Code / Low-Code WorkflowSpec node-by-node."""
    t0 = time.perf_counter()
    mem = memory or registry.memory
    run_id = f"WF-{uuid.uuid4().hex[:8].upper()}"

    if spec.enable_guardrails:
        safe, reason = check_safety_guardrails(goal)
        if not safe:
            res = AgentRunResult(
                run_id=run_id,
                goal=goal,
                mode="nocode_workflow",
                plan=[],
                steps=[
                    AgentStep(
                        step_num=1,
                        agent_name="Workflow Guardrail",
                        thought="Enforce workflow-level safety policy.",
                        tool_name="guardrail_check",
                        tool_args={"goal": goal},
                        observation=reason,
                        status="blocked",
                        latency_ms=0.5,
                    )
                ],
                final_answer=f"### Workflow Blocked by Guardrail\n\n{reason}",
                confidence_score=0.0,
                blocked_by_guardrail=True,
                guardrail_reason=reason,
                total_latency_ms=round((time.perf_counter() - t0) * 1000.0, 2),
            )
            if save_to_memory:
                mem.save_run(res.run_id, res.mode, res.goal, res.final_answer, res.confidence_score, len(res.steps), res.total_latency_ms, [s.__dict__ for s in res.steps])
            return res

    # Derive smart arguments per tool using the shared intent router.
    routed_by_tool: dict[str, dict[str, Any]] = {}
    for act in route_tools_for_goal(goal, enable_actions=True):
        routed_by_tool.setdefault(act["tool"], act["args"])

    steps: list[AgentStep] = []
    citations: set[str] = set()
    created_tickets: list[dict[str, Any]] = []
    awaiting_approval = False

    for node in spec.nodes:
        if node.require_approval and not approved:
            awaiting_approval = True
            steps.append(
                AgentStep(
                    step_num=len(steps) + 1,
                    agent_name=f"{node.name} ({node.role})",
                    thought="Human-in-the-Loop approval gate active.",
                    tool_name="approval_gate",
                    tool_args={"allowed_tools": node.allowed_tools},
                    observation="Paused awaiting human approval before executing action step.",
                    status="skipped",
                    latency_ms=0.2,
                )
            )
            break

        tools_to_run = node.allowed_tools[: max(1, node.max_steps)]
        for tname in tools_to_run:
            if tname == "kb_search":
                targs = routed_by_tool.get("kb_search", {"query": goal, "top_k": 3})
            elif tname == "csv_analyzer":
                targs = routed_by_tool.get("csv_analyzer", {"dataset": "support_tickets.csv", "operation": "summary"})
            elif tname == "python_calculator":
                targs = routed_by_tool.get("python_calculator", {"expression": "round(100 * 0.25, 2)"})
            elif tname == "task_planner":
                targs = routed_by_tool.get("task_planner", {"goal": goal, "num_steps": 4})
            elif tname == "ticket_action":
                targs = routed_by_tool.get("ticket_action", {
                    "action": "create",
                    "title": f"[{spec.name[:24]}] {goal[:55]}",
                    "priority": "Medium",
                    "category": "Workflow Action",
                    "owner": node.role,
                    "notes": f"Triggered by workflow '{spec.name}' for goal: {goal}",
                })
            elif tname == "report_writer":
                findings = [s.observation[:180] for s in steps if s.status == "success"][:4]
                targs = {
                    "title": f"{spec.name} — Execution Brief",
                    "findings": findings or ["Executed workflow nodes successfully."],
                    "recommendations": [
                        f"Verify cited sources: {', '.join(sorted(citations)) or 'N/A'}.",
                        "Review open action tickets in Memory tab.",
                    ],
                }
            else:
                targs = {}

            res = registry.invoke(tname, **targs)
            if res.success:
                for cit in res.structured_data.get("citations", []):
                    citations.add(cit)
                if "ticket" in res.structured_data:
                    created_tickets.append(res.structured_data["ticket"])

            steps.append(
                AgentStep(
                    step_num=len(steps) + 1,
                    agent_name=f"{node.name} ({node.role})",
                    thought=node.instructions or f"Execute {tname}",
                    tool_name=tname,
                    tool_args=targs,
                    observation=res.output if res.success else res.error,
                    status="success" if res.success else "error",
                    latency_ms=res.latency_ms,
                )
            )

    sorted_citations = sorted(citations)
    confidence = compute_confidence([s for s in steps if s.status != "skipped"], sorted_citations)
    final_answer = synthesize_answer(goal, steps, sorted_citations, created_tickets)
    if awaiting_approval:
        final_answer += "\n\n> **Approval Required:** Workflow paused at a Human-in-the-Loop gate. Check *Approve Action Gate* and re-run to continue."

    run_result = AgentRunResult(
        run_id=run_id,
        goal=goal,
        mode="nocode_workflow",
        plan=[asdict(n) for n in spec.nodes],
        steps=steps,
        final_answer=final_answer,
        confidence_score=confidence,
        citations=sorted_citations,
        created_tickets=created_tickets,
        total_latency_ms=round((time.perf_counter() - t0) * 1000.0, 2),
        awaiting_approval=awaiting_approval,
    )
    if save_to_memory:
        mem.save_run(
            run_result.run_id,
            run_result.mode,
            run_result.goal,
            run_result.final_answer,
            run_result.confidence_score,
            len(run_result.steps),
            run_result.total_latency_ms,
            [s.__dict__ for s in run_result.steps],
        )
    return run_result


def generate_python_code(spec: WorkflowSpec) -> str:
    """Auto-generate clean, runnable Python source code matching a No-Code WorkflowSpec."""
    spec_json = workflow_to_json(spec)
    return f'''"""Auto-generated Python Agentic AI Workflow — P_170 Studio.

Workflow: {spec.name}
Description: {spec.description}
"""

from __future__ import annotations

from src.agentic.memory import AgentMemoryStore
from src.agentic.nocode import execute_workflow, workflow_from_json
from src.agentic.tools import ToolRegistry

WORKFLOW_SPEC_JSON = r"""
{spec_json}
"""


def run_agentic_workflow(goal: str, approved: bool = True) -> None:
    memory = AgentMemoryStore()
    registry = ToolRegistry(memory=memory)
    spec = workflow_from_json(WORKFLOW_SPEC_JSON)

    result = execute_workflow(
        spec=spec,
        goal=goal,
        registry=registry,
        memory=memory,
        approved=approved,
    )
    print(f"Run ID: {{result.run_id}} | Confidence: {{result.confidence_score}}%")
    print(f"Steps executed: {{len(result.steps)}} | Latency: {{result.total_latency_ms}} ms")
    print("-" * 60)
    print(result.final_answer)


if __name__ == "__main__":
    sample_goal = "Analyze support tickets, check SLA policy, and escalate critical issues."
    run_agentic_workflow(sample_goal, approved=True)
'''
