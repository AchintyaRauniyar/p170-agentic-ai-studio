"""Multi-Agent Orchestrator using a shared Blackboard state & Critic self-check loop."""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Any

from .engine import (
    AgentRunResult,
    AgentStep,
    LLMBackend,
    compute_confidence,
    route_tools_for_goal,
    synthesize_answer,
)
from .memory import AgentMemoryStore
from .tools import ToolRegistry, check_safety_guardrails


@dataclass
class BlackboardState:
    """Shared state passed across Planner, Research/Data, Action, and Critic agents."""

    goal: str
    plan: list[dict[str, Any]] = field(default_factory=list)
    steps: list[AgentStep] = field(default_factory=list)
    citations: set[str] = field(default_factory=set)
    created_tickets: list[dict[str, Any]] = field(default_factory=list)
    used_tools: set[str] = field(default_factory=set)


class MultiAgentOrchestrator:
    """Coordinates 4 specialized agents: Planner → Research/Data → Action/Ops → Critic/Verifier."""

    def __init__(
        self,
        registry: ToolRegistry,
        memory: AgentMemoryStore | None = None,
        llm: LLMBackend | None = None,
        min_confidence: float = 70.0,
    ) -> None:
        self.registry = registry
        self.memory = memory or registry.memory
        self.llm = llm or LLMBackend("local")
        self.min_confidence = min_confidence

    def run(
        self,
        goal: str,
        enable_guardrails: bool = True,
        enable_actions: bool = True,
        save_to_memory: bool = True,
    ) -> AgentRunResult:
        t0 = time.perf_counter()
        run_id = f"MA-{uuid.uuid4().hex[:8].upper()}"
        board = BlackboardState(goal=goal)

        # ------------------------------------------------------------------
        # Stage 1: Planner Agent (+ Safety Guardrail Check)
        # ------------------------------------------------------------------
        if enable_guardrails:
            safe, reason = check_safety_guardrails(goal)
            if not safe:
                res = AgentRunResult(
                    run_id=run_id,
                    goal=goal,
                    mode="multi_agent",
                    plan=[],
                    steps=[
                        AgentStep(
                            step_num=1,
                            agent_name="Planner Agent (Guardrail)",
                            thought="Evaluate incoming user goal against security & prompt-injection policies.",
                            tool_name="guardrail_check",
                            tool_args={"goal": goal},
                            observation=reason,
                            status="blocked",
                            latency_ms=0.6,
                        )
                    ],
                    final_answer=f"### Request Blocked by Planner Safety Guardrail\n\n{reason}",
                    confidence_score=0.0,
                    blocked_by_guardrail=True,
                    guardrail_reason=reason,
                    total_latency_ms=round((time.perf_counter() - t0) * 1000.0, 2),
                )
                if save_to_memory:
                    self._persist(res)
                return res

        board.plan = route_tools_for_goal(goal, enable_actions=enable_actions)
        plan_summary = " → ".join(p["tool"] for p in board.plan)
        board.steps.append(
            AgentStep(
                step_num=1,
                agent_name="Planner Agent",
                thought="Decompose goal, identify required domains, and assign specialized agents.",
                tool_name="execution_plan",
                tool_args={"steps_planned": len(board.plan)},
                observation=f"Planned {len(board.plan)} step(s): {plan_summary}",
                status="success",
                latency_ms=0.8,
            )
        )

        # Split tasks between Research/Data Agent and Action/Operations Agent
        research_tasks = [p for p in board.plan if p["tool"] in {"kb_search", "csv_analyzer", "python_calculator"}]
        action_tasks = [p for p in board.plan if p["tool"] in {"task_planner", "ticket_action", "report_writer"}]

        # ------------------------------------------------------------------
        # Stage 2: Research & Data Agent
        # ------------------------------------------------------------------
        for task in research_tasks:
            res = self.registry.invoke(task["tool"], **task["args"])
            board.used_tools.add(task["tool"])
            if res.success:
                for cit in res.structured_data.get("citations", []):
                    board.citations.add(cit)
            board.steps.append(
                AgentStep(
                    step_num=len(board.steps) + 1,
                    agent_name="Research & Data Agent",
                    thought=task["purpose"],
                    tool_name=task["tool"],
                    tool_args=task["args"],
                    observation=res.output if res.success else res.error,
                    status="success" if res.success else "error",
                    latency_ms=res.latency_ms,
                )
            )

        # ------------------------------------------------------------------
        # Stage 3: Action & Operations Agent
        # ------------------------------------------------------------------
        for task in action_tasks:
            res = self.registry.invoke(task["tool"], **task["args"])
            board.used_tools.add(task["tool"])
            if res.success and "ticket" in res.structured_data:
                board.created_tickets.append(res.structured_data["ticket"])
            board.steps.append(
                AgentStep(
                    step_num=len(board.steps) + 1,
                    agent_name="Action & Ops Agent",
                    thought=task["purpose"],
                    tool_name=task["tool"],
                    tool_args=task["args"],
                    observation=res.output if res.success else res.error,
                    status="success" if res.success else "error",
                    latency_ms=res.latency_ms,
                )
            )

        # ------------------------------------------------------------------
        # Stage 4: Critic & Verifier Agent (+ 1-step self-correction retry)
        # ------------------------------------------------------------------
        # Evaluate tool steps (excluding planning pseudo-step for calibration).
        tool_steps = [s for s in board.steps if s.tool_name != "execution_plan"]
        confidence = compute_confidence(tool_steps, sorted(board.citations))
        retried = False

        if confidence < self.min_confidence and "kb_search" not in board.used_tools:
            retried = True
            retry_res = self.registry.invoke("kb_search", query=goal, top_k=2)
            board.used_tools.add("kb_search")
            if retry_res.success:
                for cit in retry_res.structured_data.get("citations", []):
                    board.citations.add(cit)
            board.steps.append(
                AgentStep(
                    step_num=len(board.steps) + 1,
                    agent_name="Critic Agent (Self-Correction)",
                    thought=f"Initial confidence {confidence:.1f}% < {self.min_confidence:.0f}%. Retrieving supporting KB context.",
                    tool_name="kb_search",
                    tool_args={"query": goal, "top_k": 2},
                    observation=retry_res.output if retry_res.success else retry_res.error,
                    status="success" if retry_res.success else "error",
                    latency_ms=retry_res.latency_ms,
                )
            )
            tool_steps = [s for s in board.steps if s.tool_name != "execution_plan"]
            confidence = compute_confidence(tool_steps, sorted(board.citations))

        critique_obs = (
            f"Audit complete — Confidence: **{confidence:.1f}%**, "
            f"Citations: **{len(board.citations)}**, "
            f"Actions logged: **{len(board.created_tickets)}**, "
            f"Self-correction triggered: **{'Yes' if retried else 'No'}**."
        )
        board.steps.append(
            AgentStep(
                step_num=len(board.steps) + 1,
                agent_name="Critic & Verifier Agent",
                thought="Verify evidence grounding, citation coverage, and numeric consistency.",
                tool_name="quality_audit",
                tool_args={"min_confidence": self.min_confidence},
                observation=critique_obs,
                status="success",
                latency_ms=0.5,
            )
        )

        sorted_citations = sorted(board.citations)
        final_answer = synthesize_answer(
            goal=goal,
            steps=[s for s in board.steps if s.tool_name not in {"execution_plan", "quality_audit"}],
            citations=sorted_citations,
            tickets=board.created_tickets,
            llm=self.llm,
        )
        total_ms = round((time.perf_counter() - t0) * 1000.0, 2)

        run_result = AgentRunResult(
            run_id=run_id,
            goal=goal,
            mode="multi_agent",
            plan=board.plan,
            steps=board.steps,
            final_answer=final_answer,
            confidence_score=confidence,
            citations=sorted_citations,
            created_tickets=board.created_tickets,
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
