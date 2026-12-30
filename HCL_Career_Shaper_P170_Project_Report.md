# HCLTech Career Shaper™ — Capstone Project Submission Report

**Program:** HCLTech Career Shaper™  
**Project Code:** `P_170`  
**Project Title:** **Agentic AI Multi-Agent Workflow Studio (No-Code / Low-Code Builder & Python Solution)**  
**Project Track:** Agentic AI  
**Industry Domain:** Artificial Intelligence · Enterprise Workflow Automation  
**Primary Stack:** Python 3.13 · Streamlit · scikit-learn · SQLite3 · Plotly · pandas · NumPy · SciPy · pytest

---

## Title Page

| HCLTech Career Shaper™ Submission Field | Details |
|---|---|
| **Program Name** | HCLTech Career Shaper™ |
| **Project ID** | `P_170` |
| **Project Title** | Agentic AI Multi-Agent Workflow Studio (No-Code / Low-Code Builder & Python Solution) |
| **Project Track / Domain** | Agentic AI / AI & Enterprise Automation |
| **Learner Full Name** | **Achintya Rauniyar** |
| **HCL Career Shaper Batch ID** | **Batch 5** |
| **University Roll / Registration No.** | **2300320150004** |
| **Degree / Program & Semester** | **B.Tech 7th Semester (CE)** |
| **Department** | **CE Department** |
| **College / University Name** | **ABES Engineering College** |
| **Head of Department (HOD)** | **Dipali Dev** |
| **Submission Date** | `29 December 2026` |

---

## Certificate of Project Submission

This is to certify that the capstone project entitled **"Agentic AI Multi-Agent Workflow Studio — No-Code / Low-Code Builder & Python Solution (Project ID: P_170)"** has been successfully completed and submitted by **Achintya Rauniyar** (Batch ID: **Batch 5**, University Roll No.: **2300320150004**, **B.Tech 7th Semester — CE, ABES Engineering College**) as part of the **HCLTech Career Shaper™** program during the academic cycle **2026–2027**.

The architecture, implementation, safety guardrails, benchmarking methodology, and documentation presented in this report reflect original engineering work carried out under mentorship and satisfy the technical standards required for program evaluation.

| Evaluator Role | Signature | Name & Date |
|---|---|---|
| **Head of Department (HOD)** | `_____________________` | Dipali Dev · 29 Dec 2026 |
| **External Examiner** | `_____________________` | `_____________________` |

---

## Learner Declaration

I, **Achintya Rauniyar** (Batch ID: **Batch 5**, Roll No.: **2300320150004**), hereby declare that this project report entitled **"Agentic AI Multi-Agent Workflow Studio (`P_170`)"** is an authentic record of my independent work submitted for evaluation under the **HCLTech Career Shaper™** program.

I confirm that this report has not been submitted previously, in whole or in part, for any other certification, diploma, or degree award. All referenced research papers, open-source frameworks, algorithms, and evaluation tools have been properly acknowledged.

- **Learner Name:** Achintya Rauniyar
- **Batch ID:** Batch 5
- **University Roll No.:** 2300320150004
- **Signature:** `_____________________`
- **Date:** 29 December 2026

---

## Acknowledgement

I express my sincere appreciation to **HCLTech Career Shaper™** for structuring an industry-aligned curriculum and providing continuous feedback on Agentic AI architecture, responsible automation, and benchmarking practices.

I am equally grateful to the Head of Department, **Dipali Dev**, and the faculty of the **CE Department** at **ABES Engineering College** for their academic guidance and encouragement throughout the project lifecycle.

Finally, I thank my peers and family for their constructive testing feedback, patience, and support during development and final report preparation.

---

## Table of Contents

- Front Matter: Title Page, Certificate, Declaration, Acknowledgement, List of Tables, List of Figures, Executive Abstract
- **Chapter 1:** Executive Overview & Problem Statement
  - 1.1 Enterprise Need for Autonomous Agentic AI
  - 1.2 Alignment with HCL Career Shaper `P_170` Specification
  - 1.3 Business Problem Statement & Paradigm Comparison
  - 1.4 Project Objectives
  - 1.5 Scope & Out-of-Scope Boundaries
- **Chapter 2:** Literature Review & Industry Landscape
  - 2.1 Research Foundations of Agentic AI
  - 2.2 Comparative Matrix: No-Code / Low-Code vs. Pro-Code Platforms
  - 2.3 Engineering & Educational Gap Addressed
- **Chapter 3:** System Requirements & Feasibility Study
  - 3.1 Functional Requirements (`FR-01` to `FR-12`)
  - 3.2 Non-Functional Requirements (`NFR-01` to `NFR-07`)
  - 3.3 Hardware & Software Specifications
  - 3.4 Feasibility Study (Technical, Operational, Schedule, Economic)
- **Chapter 4:** System Design & Architecture
  - 4.1 High-Level Multi-Agent System Architecture
  - 4.2 End-to-End Execution & HITL Approval Sequence
  - 4.3 No-Code → Low-Code JSON → Python Codegen Pipeline
  - 4.4 Core Python Data Models & Persistent SQLite Schema
  - 4.5 User Interface Architecture (4-Tab Streamlit Studio)
- **Chapter 5:** Detailed Methodology & Mathematical Formulation
  - 5.1 Four-Agent Blackboard Orchestration & Self-Correction Loop
  - 5.2 Single-Agent ReAct Loop & Intent-Routing Algorithm
  - 5.3 Safe Python Tool Implementations & Mathematical Equations
  - 5.4 Calibrated Confidence Scoring Formula (Worked Example)
  - 5.5 No-Code Validation, HITL Gate & Python Code Generation
  - 5.6 Optional Remote LLM Backend (Ollama / OpenAI HTTP)
- **Chapter 6:** Implementation & Live Execution Walkthrough
  - 6.1 Directory Layout & Module Matrix
  - 6.2 Bundled Enterprise Knowledge Base & Operational Datasets
  - 6.3 Verified 5-Step Live Execution Trace (`S06`)
  - 6.4 Local Deployment & Reproducibility Guide
- **Chapter 7:** Testing, Benchmarking & Experimental Analysis
  - 7.1 Automated Test Suite Verification (`pytest -v`)
  - 7.2 12-Scenario Comparative Benchmark Summary
  - 7.3 Complete Per-Scenario Audit Matrix (`S01`–`S09`, `A01`–`A03`)
  - 7.4 Engineering Iteration Case Study (`88.9% → 100.0%`)
- **Chapter 8:** Responsible AI, Security Guardrails & Enterprise Governance
  - 8.1 Five-Layer Defense-in-Depth Architecture
  - 8.2 Offline Privacy & Enterprise Compliance Alignment
- **Chapter 9:** Business Impact, Limitations & Production Roadmap
  - 9.1 Measurable Enterprise Use Cases & Value
  - 9.2 Honest Technical Limitations
  - 9.3 Three-Phase Production Scaling Roadmap
- **Chapter 10:** Conclusion & References
- **Appendix A:** 5-to-7 Minute HCL Career Shaper Mentor Demo Script
- **Appendix B:** 15 High-Probability Mentor Review & Viva Q&As
- **Appendix C:** Sample Low-Code Workflow JSON & Generated Python Script

---

## List of Tables

| Table No. | Title |
|---|---|
| Table 1.1 | Paradigm Comparison: RPA vs. Stateless LLM Chatbot vs. Single ReAct vs. `P_170` Studio |
| Table 2.1 | Industry Platform Matrix: No-Code / Low-Code vs. Pro-Code Agentic AI |
| Table 3.1 | Functional Requirements Specification (`FR-01` to `FR-12`) |
| Table 3.2 | Non-Functional Requirements Specification (`NFR-01` to `NFR-07`) |
| Table 3.3 | Hardware & Verified Software Environment Matrix |
| Table 4.1 | Core Python Dataclass Models & Field Contracts |
| Table 4.2 | Persistent SQLite Database Schema (`data/agent_memory.db`) |
| Table 5.1 | Six Sandboxed Python Tools & Capabilities |
| Table 6.1 | Complete Module-by-Module Implementation Matrix |
| Table 6.2 | Verified Operational CSV Datasets & Key Baseline Statistics |
| Table 6.3 | Verified 5-Step Execution Trace for Scenario `S06` (SLA Incident Triage) |
| Table 7.1 | Automated `pytest` Test Suite Verification (`8 passed in 2.17s`) |
| Table 7.2 | 12-Scenario Benchmark: Single-Agent ReAct vs. Multi-Agent Orchestrator |
| Table 7.3 | Detailed 12-Scenario Audit Table (`S01`–`S09`, `A01`–`A03`) |

## List of Figures

| Figure No. | Title |
|---|---|
| Figure 4.1 | High-Level Multi-Agent Blackboard System Architecture |
| Figure 4.2 | End-to-End Execution & Human-in-the-Loop Approval Sequence Diagram |
| Figure 4.3 | Unified No-Code → Low-Code JSON → Runnable Python Pipeline |

---

## Executive Abstract

Conventional enterprise chatbots operate as stateless request-response interfaces: they cannot decompose complex goals, query operational datasets, execute verified arithmetic, persist follow-up actions, or audit their own outputs against cited evidence. Meanwhile, organizations evaluating Agentic AI often face a fragmented choice between visual **No-Code / Low-Code** builders (such as M365 Copilot Studio or node-based flow tools) and **Python-driven multi-agent frameworks** that require cloud API credentials and complex setup.

This capstone submission presents **`P_170`: Agentic AI Multi-Agent Workflow Studio**, a unified, offline-first platform directly fulfilling the **HCLTech Career Shaper™** `P_170` objective by combining **No-Code visual workflow building**, **Low-Code declarative JSON orchestration**, and a **full Python multi-agent implementation** inside one reproducible web application. The system runs **100% locally with zero paid API keys required**, while exposing an optional zero-dependency HTTP adapter for **Ollama** and **OpenAI-compatible** LLM endpoints.

Two agentic architectures are implemented and rigorously compared: (1) a **Single-Agent ReAct Loop** executing bounded *Think → Act → Observe → Synthesize* reasoning cycles, and (2) a **Four-Agent Blackboard Orchestrator** coordinating a **Planner Agent**, **Research & Data Agent**, **Action & Operations Agent**, and **Critic & Verifier Agent** with calibrated confidence scoring and a 1-step self-correction loop. Six safe Python tools integrate directly with local documents, CSV datasets, and **SQLite persistent memory**: `kb_search`, `csv_analyzer`, AST-sandboxed `python_calculator`, `task_planner`, `ticket_action`, and `report_writer`.

Across an automated **12-scenario comparative benchmark** (9 cross-tool functional workflows + 3 policy safety test cases), both architectures achieved **100.0% task completion**, **100.0% tool selection accuracy**, **100.0% safety policy block rate**, and **84.5% mean confidence**, with the Multi-Agent Orchestrator averaging **1.67 ms** end-to-end execution latency (**3.17 steps/task**). On multi-hop SLA incident triage (`S06`), the orchestrator achieved **98.5% confidence** grounded in 3 exact citations and created a persistent Critical escalation ticket inside SQLite. All **8 automated pytest unit, safety, codegen, and headless UI tests passed in 2.17 seconds**.

---

## Chapter 1: Executive Overview & Problem Statement

### 1.1 Enterprise Need for Autonomous Agentic AI
Enterprise teams in IT Operations, Cloud FinOps, Sales Analytics, Smart Manufacturing, and Campus/HR Support routinely perform **multi-step operational workflows**: reading internal policy documents, inspecting tabular CSV telemetry for spikes or SLA breaches, verifying numeric ROI or savings formulas, drafting remediation plans, and logging tracked tickets. Static scripts break whenever task phrasing shifts, while single-turn chatbots hallucinate numbers because they lack tool grounding and persistent state.

**Agentic AI** solves this gap by equipping reasoning loops with explicit planning, real tool invocation, structured memory, self-verification, safety guardrails, and Human-in-the-Loop (HITL) control over side-effecting actions.

### 1.2 Alignment with HCL Career Shaper `P_170` Specification
The HCLTech Career Shaper™ project catalog defines **`P_170` (Type: Agentic AI)** as:

> *"No-Code, Low-Code Agentic AI building along with the Python programming driven Agentic AI Solution."*

Rather than submitting two disconnected prototypes, this project delivers **one cohesive studio** linking all three tiers:
1. **No-Code Tier:** Template-driven visual node editor inside Streamlit with Human-in-the-Loop approval checkboxes and a live Plotly DAG pipeline diagram.
2. **Low-Code Tier:** Editable, schema-validated declarative JSON representation (`WorkflowSpec`) supporting instant import, modification, and export.
3. **Python Tier:** Modular `src/agentic/` framework plus **one-click auto-generated runnable `.py` code** mirroring any custom workflow built visually.

### 1.3 Business Problem Statement & Paradigm Comparison
Organizations face three practical barriers when adopting Agentic AI: (a) lack of unified tooling bridging business analysts (No-Code) and engineers (Python), (b) unreliable ungrounded outputs with no audit trail or safety sandboxing, and (c) external API costs and data-privacy exposure when prototyping with sensitive enterprise documents.

*Table 1.1: Paradigm Comparison — RPA vs. Stateless Chatbot vs. Single ReAct vs. `P_170` Studio.*

| Dimension | Traditional RPA | Stateless LLM Chatbot | Single-Agent ReAct | `P_170` Multi-Agent Studio |
|---|---|---|---|---|
| **Goal Flexibility** | Brittle fixed rules | High (free text) | High | **High (multi-domain routing)** |
| **Multi-Step Planning** | Hard-coded macros | None | Inline loop | **Dedicated Planner Agent** |
| **Real Tool Execution** | UI clicks / brittle | None (text only) | Sequential calls | **6 typed, sandboxed Python tools** |
| **Statistical Analytics** | Rare | Hallucination-prone | Via tool call | **Verified pandas + IQR/Z-score** |
| **Safe Dynamic Math** | Basic scripts | Arithmetic errors | Tool-dependent | **Strict AST allow-list sandbox** |
| **Persistent State / Memory** | External DB setup | Ephemeral session | SQLite backed | **Shared Blackboard + SQLite DB** |
| **Self-Verification** | None | None | Minimal | **Critic Agent + 1-step retry** |
| **No-Code / Low-Code / Code** | GUI only | Prompt only | Code only | **Visual DAG + JSON + `.py` codegen** |
| **HITL Approval Gates** | Manual stop | N/A | Typically omitted | **Per-node pause/resume gates** |
| **Offline / Zero-API Ready** | Varies | No (cloud API) | Usually API-bound | **100% local offline (+ optional HTTP)** |

### 1.4 Project Objectives
1. Architect and implement both a **Single-Agent ReAct** baseline and a **4-Agent Blackboard Orchestrator** (`Planner → Research & Data → Action & Ops → Critic & Verifier`) in clean, typed Python.
2. Build **6 safe, deterministic, real Python tools** covering semantic retrieval (`kb_search`), tabular analytics (`csv_analyzer`), AST-sandboxed math (`python_calculator`), milestone planning (`task_planner`), stateful ticket CRUD (`ticket_action`), and executive briefing (`report_writer`).
3. Implement **SQLite persistent memory** (`runs`, `action_tickets`, `facts`) so newly taught knowledge is immediately retrievable and agent-created actions persist across restarts.
4. Deliver a **No-Code / Low-Code Workflow Builder** with 4 pre-built templates, interactive node configuration, live DAG visualization, HITL approval gates, JSON round-trip validation, and runnable Python code generation.
5. Enforce **input policy guardrails** and **least-privilege per-node tool permissions** across all execution modes.
6. Quantitatively benchmark both architectures across **12 functional and safety scenarios** and verify reliability via automated **`pytest`** unit, integration, codegen, and headless UI tests.

### 1.5 Scope & Out-of-Scope Boundaries
- **In Scope:** Local offline multi-agent execution, optional HTTP LLM polishing (Ollama / OpenAI-compatible), 5 seeded enterprise markdown policies, 3 realistic CSV datasets, visual workflow builder, JSON/Python exports, SQLite persistence, automated benchmarking, and submission reports (`.md`, `.html`, `.docx`).
- **Out of Scope:** Live production credentials or third-party SaaS write integrations (Slack/Jira/ServiceNow OAuth), distributed multi-node cluster scheduling, autonomous high-risk financial/system actions without human sign-off.

---

## Chapter 2: Literature Review & Industry Landscape

### 2.1 Research Foundations of Agentic AI
Modern Agentic AI builds on four foundational research pillars:
1. **ReAct — Reasoning + Acting (Yao et al., 2023):** Interleaves chain-of-thought reasoning traces with discrete tool actions and environment observations (*Think → Act → Observe*), substantially reducing hallucination compared to pure reasoning or blind acting.
2. **Blackboard & Multi-Agent Collaboration (Nii, 1986; Wu et al., 2023):** Specialized agents with distinct roles (planning, retrieval, execution, verification) coordinate through a shared structured workspace (`BlackboardState`), improving modularity, auditability, and fault isolation.
3. **Retrieval-Augmented Generation — RAG (Lewis et al., 2020):** Grounds generated responses in retrieved authoritative document chunks with explicit citations rather than parametric guesses.
4. **Defense-in-Depth & Human-in-the-Loop (HITL) Governance:** Combines input policy screening, tool allow-listing, compute sandboxing, persistent audit logs, and mandatory human approval before executing stateful actions.

### 2.2 Comparative Matrix: No-Code / Low-Code vs. Pro-Code Platforms

*Table 2.1: Industry Platform Matrix — No-Code / Low-Code vs. Pro-Code Agentic AI.*

| Platform / Framework | Paradigm | Visual Builder | Declarative Config | Python Extensibility | Offline / Free Local | Best Fit |
|---|---|---|---|---|---|---|
| **M365 Copilot Studio** | No-Code / Low-Code | Yes (Enterprise) | Topics / JSON | Limited (Power Automate) | No (Licensed SaaS) | Microsoft 365 enterprises |
| **n8n / Flowise** | Low-Code | Yes (Node graph) | Workflow JSON | JS / Python nodes | Self-hosted | API webhook glue |
| **AutoGen / CrewAI / LangGraph** | Pro-Code (Python) | External tools | Python dicts | Full | Needs LLM key/Ollama | Custom engineering teams |
| **`P_170` Studio (This Project)** | **Unified No-Code + Low-Code + Python** | **Yes (Streamlit + Plotly DAG)** | **Yes (Validated JSON)** | **Full + Auto `.py` Codegen** | **Yes (100% offline)** | **Learning, prototyping & enterprise PoCs** |

### 2.3 Engineering & Educational Gap Addressed
Existing student and enterprise PoC projects rarely demonstrate **all three layers simultaneously**: (1) visual No-Code composition for non-developers, (2) declarative Low-Code workflow portability, and (3) auditable, tested, sandboxed Python multi-agent orchestration backed by a quantitative comparative benchmark. **`P_170` closes this exact gap** while eliminating cloud API failure risk during live evaluations.

---

## Chapter 3: System Requirements & Feasibility Study

### 3.1 Functional Requirements

*Table 3.1: Functional Requirements Specification (`FR-01` to `FR-12`).*

| ID | Functional Requirement | Implementing Module |
|---|---|---|
| `FR-01` | Seed 5 enterprise markdown KB documents and 3 realistic CSV datasets deterministically. | `src/agentic/sample_data.py` |
| `FR-02` | Screen all user goals through policy guardrails before planning or tool invocation. | `src/agentic/tools.py` |
| `FR-03` | Execute bounded Single-Agent ReAct loop (*Think → Act → Observe → Synthesize*) with deduplication. | `src/agentic/engine.py` |
| `FR-04` | Orchestrate 4 specialized agents over a shared `BlackboardState` with 1-step Critic self-correction. | `src/agentic/orchestrator.py` |
| `FR-05` | Perform TF-IDF semantic retrieval over local `.md`/`.txt` documents plus live SQLite `facts`. | `src/agentic/tools.py` (`kb_search`) |
| `FR-06` | Perform fuzzy CSV loading, summary stats, groupby aggregation, top-N, and IQR/z-score anomaly detection. | `src/agentic/tools.py` (`csv_analyzer`) |
| `FR-07` | Evaluate math formulas securely via strict AST node allow-listing (blocking unsafe code). | `src/agentic/tools.py` (`python_calculator`) |
| `FR-08` | Decompose goals into structured milestone plans and persist/update SQLite action tickets. | `src/agentic/tools.py`, `memory.py` |
| `FR-09` | Configure custom multi-node workflows visually via 4 templates, node editor, and Plotly DAG. | `src/agentic/nocode.py`, `app.py` |
| `FR-10` | Pause/resume workflow execution at per-node Human-in-the-Loop approval gates. | `src/agentic/nocode.py`, `app.py` |
| `FR-11` | Import/export declarative Low-Code JSON and auto-generate syntactically valid runnable `.py` code. | `src/agentic/nocode.py` |
| `FR-12` | Benchmark both architectures on 12 scenarios (9 functional + 3 safety) with interactive audit charts. | `src/agentic/evaluator.py`, `app.py` |

### 3.2 Non-Functional Requirements

*Table 3.2: Non-Functional Requirements Specification (`NFR-01` to `NFR-07`).*

| ID | Quality Attribute | Target / Verified Result |
|---|---|---|
| `NFR-01` | **Execution Latency** | < 10 ms mean per workflow in local offline mode (verified: **1.67 ms** Multi-Agent avg). |
| `NFR-02` | **Security & Sandboxing** | Zero unsafe `eval`/`exec`; strict AST allow-list; 100% policy guardrail block rate on test suite. |
| `NFR-03` | **Data Privacy** | 100% local execution; no telemetry, documents, or tickets leave the host machine. |
| `NFR-04` | **Persistence & Auditability** | Every run, trace JSON, ticket status change, and learned fact persisted in SQLite. |
| `NFR-05` | **Reproducibility** | Deterministic local engine & isolated temp DBs in benchmark guarantee repeatable metrics. |
| `NFR-06` | **Usability & Accessibility** | Dark/light-mode-safe CSS cards, preset prompts, interactive expanders, one-command `./run.sh`. |
| `NFR-07` | **Zero Extra Dependencies** | Uses standard Anaconda Python stack + stdlib (`sqlite3`, `ast`, `urllib.request`, `zipfile`). |

### 3.3 Hardware & Software Specifications

*Table 3.3: Hardware & Verified Software Environment Matrix.*

| Component | Minimum Requirement | Verified Project Environment |
|---|---|---|
| **Operating System** | macOS / Linux / Windows 10+ | macOS |
| **Processor & Memory** | Dual-core CPU, 4 GB RAM | Standard laptop, 8+ GB RAM |
| **Storage Footprint** | 150 MB free | < 5 MB project code + data |
| **Python Runtime** | Python 3.10+ | Python 3.13.9 (`/opt/anaconda3/bin/python3`) |
| **Web UI Framework** | Streamlit >= 1.38.0 | Streamlit 1.51.0 |
| **ML / IR / Data Stack** | `scikit-learn`, `pandas`, `numpy`, `scipy` | `1.7.2` / `2.3.3` / `2.3.5` / `1.16.3` |
| **Interactive Visuals** | Plotly >= 5.22.0 | Plotly 6.3.0 |
| **Storage Engine** | SQLite 3 (Python stdlib) | Built-in `sqlite3` |
| **Testing Framework** | pytest >= 8.0.0 | pytest 8.4.2 |
| **Optional LLM Adapters** | Ollama / OpenAI-compatible HTTP | Zero-dependency stdlib `urllib.request` |

### 3.4 Feasibility Study
- **Technical Feasibility:** Fully implemented, benchmarked, and validated locally with zero unresolved errors or external SDK failures.
- **Operational Feasibility:** Business users operate Tab 2 (No-Code templates & HITL approvals) while engineers inspect/customize JSON, generated `.py` scripts, and `src/agentic/` modules.
- **Schedule Feasibility:** Modular architecture cleanly separates data, tools, memory, orchestrators, UI, and evaluation—enabling rapid iterative testing and enhancement.
- **Economic Feasibility:** Zero licensing fees, zero cloud hosting expenses, and zero per-token API spend during development, testing, and live demonstrations.

---

## Chapter 4: System Design & Architecture

### 4.1 High-Level Multi-Agent System Architecture

*Figure 4.1: High-Level Multi-Agent Blackboard System Architecture.*

```mermaid
flowchart TD
    U[User Goal / Preset / Workflow] --> SG[Safety Guardrail Layer<br/>check_safety_guardrails]
    SG -->|Blocked| BLK[Safe Termination &<br/>Audit Log Entry]
    SG -->|Allowed| PL[1. Planner Agent<br/>Intent Routing & Task Split]

    PL --> RD[2. Research & Data Agent]
    PL --> AO[3. Action & Operations Agent]

    subgraph Tools["Sandboxed Python ToolRegistry"]
        T1[kb_search<br/>TF-IDF + Facts]
        T2[csv_analyzer<br/>IQR / Z-Score]
        T3[python_calculator<br/>AST Sandbox]
        T4[task_planner<br/>Milestones]
        T5[ticket_action<br/>SQLite CRUD]
        T6[report_writer<br/>Exec Brief]
    end

    RD --> T1
    RD --> T2
    RD --> T3
    AO --> T4
    AO --> T5
    AO --> T6

    T1 --> BB[(Shared BlackboardState<br/>+ SQLite AgentMemoryStore)]
    T2 --> BB
    T3 --> BB
    T4 --> BB
    T5 --> BB
    T6 --> BB

    BB --> CR[4. Critic & Verifier Agent<br/>Confidence Formula &<br/>1-Step Self-Correction Retry]
    CR --> OUT[Grounded Answer · Execution Trace<br/>Citations · Persisted Tickets]
```

### 4.2 End-to-End Execution & HITL Approval Sequence

*Figure 4.2: End-to-End Execution & Human-in-the-Loop Approval Sequence Diagram.*

```mermaid
sequenceDiagram
    actor User as Learner / Ops User
    participant UI as Streamlit Studio (app.py)
    participant WF as No-Code Engine (nocode.py)
    participant GR as Guardrails (tools.py)
    participant TR as ToolRegistry (tools.py)
    participant DB as SQLite Memory (memory.py)

    User->>UI: Enter Goal + Select Workflow + Approval Toggle
    UI->>WF: execute_workflow(spec, goal, approved)
    WF->>GR: check_safety_guardrails(goal)
    alt Policy Violation
        GR-->>WF: (False, reason)
        WF->>DB: save_run(status=blocked, confidence=0.0)
        WF-->>UI: Safe Block Notice (0 tool calls)
    else Safe Request
        GR-->>WF: (True, OK)
        WF->>TR: Node 1: kb_search / csv_analyzer
        TR-->>WF: ToolResult + Citations
        alt Node requires approval AND approved == False
            WF-->>UI: Pause (awaiting_approval=True, status=skipped)
        else Approved or Non-Gated Node
            WF->>TR: Node N: ticket_action(create)
            TR->>DB: INSERT INTO action_tickets
            DB-->>TR: ticket_id (e.g., ACT-ED5991)
            WF->>DB: save_run(run_id, trace_json, confidence)
            WF-->>UI: Final Synthesized Answer + Trace + Tickets
        end
    end
```

### 4.3 No-Code → Low-Code JSON → Python Code Generation Pipeline

*Figure 4.3: Unified No-Code → Low-Code JSON → Runnable Python Pipeline.*

```mermaid
flowchart LR
    A[No-Code Visual Editor<br/>Templates · Add/Remove Nodes<br/>Tool Permissions · HITL Gates] -->|workflow_to_json| B[Low-Code Declarative JSON<br/>Portable Schema &<br/>Version-Controllable Spec]
    B -->|workflow_from_json| A
    B -->|generate_python_code| C[Auto-Generated .py Script<br/>Standalone Runnable<br/>Python Solution]
    C -->|ast.parse Validated| D[Enterprise Deployment<br/>or Git CI/CD Integration]
```

### 4.4 Core Python Data Models & Persistent SQLite Schema

*Table 4.1: Core Python Dataclass Models & Field Contracts.*

| Dataclass | Module | Key Attributes | Purpose |
|---|---|---|---|
| `ToolSpec` | `tools.py` | `name`, `description`, `parameters`, `category` | Typed metadata catalog for UI & routing. |
| `ToolResult` | `tools.py` | `tool_name`, `success`, `output`, `structured_data`, `latency_ms`, `error` | Standardized return envelope for every tool. |
| `AgentStep` | `engine.py` | `step_num`, `agent_name`, `thought`, `tool_name`, `tool_args`, `observation`, `status`, `latency_ms` | Immutable trace record rendered in UI timeline. |
| `AgentRunResult` | `engine.py` | `run_id`, `goal`, `mode`, `plan`, `steps`, `final_answer`, `confidence_score`, `citations`, `created_tickets`, `blocked_by_guardrail`, `total_latency_ms`, `awaiting_approval` | Unified result contract across ReAct, Multi-Agent & No-Code engines. |
| `BlackboardState` | `orchestrator.py` | `goal`, `plan`, `steps`, `citations`, `created_tickets`, `used_tools` | Shared state passed between all 4 specialist agents. |
| `WorkflowNode` | `nocode.py` | `node_id`, `name`, `role`, `instructions`, `allowed_tools`, `require_approval`, `max_steps` | Declarative unit in the visual workflow builder. |
| `WorkflowSpec` | `nocode.py` | `workflow_id`, `name`, `description`, `min_confidence`, `enable_guardrails`, `nodes` | Full serializable No-Code/Low-Code workflow graph. |

*Table 4.2: Persistent SQLite Database Schema (`data/agent_memory.db`).*

| Table Name | Columns & Types | Primary Key | Operational Purpose |
|---|---|---|---|
| `runs` | `run_id TEXT`, `timestamp TEXT`, `mode TEXT`, `goal TEXT`, `final_answer TEXT`, `confidence REAL`, `steps_count INTEGER`, `latency_ms REAL`, `trace_json TEXT` | `run_id` | Full audit log of every executed or blocked workflow. |
| `action_tickets` | `ticket_id TEXT`, `title TEXT`, `category TEXT`, `priority TEXT`, `owner TEXT`, `status TEXT`, `notes TEXT`, `created_at TEXT` | `ticket_id` | Real stateful actions (`Open`, `In Progress`, `Resolved`, `Escalated`). |
| `facts` | `fact_id TEXT`, `topic TEXT`, `content TEXT`, `created_at TEXT` | `fact_id` | User-taught organizational rules dynamically indexed by `kb_search`. |

### 4.5 User Interface Architecture (4-Tab Streamlit Studio)
The sidebar centralizes **Execution Architecture** (`Multi-Agent Orchestrator` vs. `Single-Agent ReAct`), **Safety & Action Toggles**, **Reasoning Engine Backend** (`Local Offline`, `Ollama`, or `OpenAI-Compatible`), and **6 Quick-Launch Presets**. The main workspace organizes workflows into 4 tabs:
1. **Multi-Agent Playground:** Goal editor, 5 KPI cards (Confidence, Steps, Citations, Latency, Guardrail Status), synthesized answer panel, and expandable step-by-step Execution Trace timeline.
2. **No-Code / Low-Code Builder:** 4 workflow templates, interactive Plotly DAG pipeline diagram, node editor with add/remove & HITL gate toggles, live workflow test runner, declarative JSON import/export, and auto-generated `.py` download.
3. **Memory, Tickets & KB:** Stateful SQLite ticket status manager, teach-a-fact form, Knowledge Base uploader/viewer, CSV dataset previewer, and recent run history table.
4. **Evaluation & Guardrails:** One-click 12-scenario benchmark runner, architecture comparison table, two grouped Plotly comparison charts, and full per-scenario Pass/Fail & safety audit matrix.

---

## Chapter 5: Detailed Methodology & Mathematical Formulation

### 5.1 Four-Agent Blackboard Orchestration & Self-Correction Loop
Unlike monolithic loops, `MultiAgentOrchestrator` enforces clean separation of concerns across 4 stages sharing a single `BlackboardState`:
1. **Planner Agent:** Runs `check_safety_guardrails(goal)`. If safe, decomposes the goal into an ordered list of tool intents (`plan`), partitioning read/analysis tasks from side-effecting/planning tasks.
2. **Research & Data Agent:** Executes `kb_search`, `csv_analyzer`, and `python_calculator` tasks, aggregating source citations and computed statistics onto the Blackboard.
3. **Action & Operations Agent:** Executes `task_planner`, `ticket_action`, and `report_writer` tasks, recording newly created SQLite ticket IDs.
4. **Critic & Verifier Agent:** Computes calibrated confidence over executed tool steps. If `confidence < min_confidence` (`70.0%`) and `kb_search` has not yet been invoked, it executes a **1-step self-correction retrieval** before producing the final quality audit and synthesized executive response.

### 5.2 Single-Agent ReAct Loop & Intent-Routing Algorithm
`SingleReActAgent` implements the classic bounded loop (`max_steps = 6`) with canonical JSON signature deduplication (`f"{tool_name}:{json.dumps(tool_args, sort_keys=True)}"`) to eliminate duplicate invocations and infinite loops. Intent routing combines domain keyword banks with bounded regular expressions—for example:

```text
ALGORITHM RouteToolsForGoal(goal, enable_actions):
  g ← lowercase(goal)
  1. Policy/SOP/FinOps/Campus keywords      → append kb_search(query=goal, top_k=3)
  2. Sales/Revenue keywords (not "product sla") → append csv_analyzer(quarterly_sales.csv)
  3. Support queue/tickets/critical/triage  → append csv_analyzer(support_tickets.csv)
  4. Energy/Factory/kWh/HVAC/Consumption    → append csv_analyzer(smart_factory_energy.csv)
  5. Arithmetic pattern or FinOps savings   → append python_calculator(expression)
  6. Plan/Roadmap/Milestone/Prepare         → append task_planner(goal, num_steps=4)
  7. enable_actions AND regex(\b(create|open|log|raise|file|submit)\b.{0,30}\bticket\b)
     → append ticket_action(action="create", priority=inferred, category=inferred, owner=inferred)
  8. IF empty(actions) → fallback to kb_search(query=goal, top_k=3)
  RETURN actions
```

### 5.3 Safe Python Tool Implementations & Mathematical Equations

*Table 5.1: Six Sandboxed Python Tools & Capabilities.*

| Tool Name | Category | Core Technique | Output / Side Effect |
|---|---|---|---|
| `kb_search` | Retrieval | Sublinear bigram TF-IDF + Cosine Similarity | Ranked excerpts + exact file/memory citations |
| `csv_analyzer` | Analytics | pandas + IQR fencing & Z-score outliers | Summary stats, groupby leader, top-N, anomaly list |
| `python_calculator` | Compute | Python `ast` allow-list evaluator | Exact numeric value (safe from code execution) |
| `task_planner` | Planning | Structured multi-phase decomposition | 2–6 milestones with role owners & effort estimates |
| `ticket_action` | Action | Parameterized SQLite CRUD (`INSERT`/`SELECT`) | Real persistent `ACT-XXXXXX` ticket record |
| `report_writer` | Synthesis | Structured Markdown brief formatter | Findings + recommendations executive block |

#### A. Semantic Retrieval (`kb_search`)
Heading-delimited chunks from `data/knowledge_base/*.md` plus live SQLite `facts` form corpus $D = \{q, c_1, \dots, c_m\}$. Using sublinear term frequency and bigram TF-IDF:

$$\text{tf}_{\text{sub}}(t, d) = \begin{cases} 1 + \ln(\text{count}(t, d)) & \text{if } \text{count}(t, d) > 0 \\ 0 & \text{otherwise} \end{cases}, \qquad \cos(\mathbf{q}, \mathbf{c}_i) = \frac{\mathbf{q} \cdot \mathbf{c}_i}{\|\mathbf{q}\|_2 \, \|\mathbf{c}_i\|_2}$$

#### B. Hybrid Statistical Anomaly Detection (`csv_analyzer`)
For any numeric column $x$ with mean $\mu$, population standard deviation $\sigma$, first quartile $Q_1$, third quartile $Q_3$, and interquartile range $\text{IQR} = Q_3 - Q_1$, an observation $x_i$ is flagged as an anomaly if **either** condition holds:

$$x_i < Q_1 - 1.5\cdot\text{IQR} \quad \lor \quad x_i > Q_3 + 1.5\cdot\text{IQR} \quad \lor \quad \frac{|x_i - \mu|}{\sigma} > 2.2$$

#### C. AST-Sandboxed Expression Evaluator (`python_calculator`)
Expressions (max 200 chars) are parsed via `ast.parse(expr, mode="eval")` and recursively evaluated strictly against allow-listed nodes: numeric constants, `List`/`Tuple`, arithmetic operators (`+`, `-`, `*`, `/`, `**` with $|e| \le 100$, `%`), unary `+/-`, and 8 safe math functions (`round`, `abs`, `min`, `max`, `sum`, `sqrt`, `log`, `log10`). Imports, attribute lookups, keyword arguments, and arbitrary calls immediately raise `ValueError`.

### 5.4 Calibrated Confidence Scoring Formula (Worked Example)
The Critic Agent computes a bounded reliability score in $[0, 98.5]$ from tool success ratio, unique citation count, and execution depth:

$$\text{Confidence} = \min\!\left(98.5,\; 65 \cdot \frac{N_{\text{ok}}}{N_{\text{total}}} + \min(20,\; 8 \cdot N_{\text{citations}}) + \min(15,\; 5 \cdot N_{\text{ok}})\right)$$

**Worked Calculation for Scenario `S06` (Cross-Tool SLA Incident Triage):**
- Tool steps succeeded: $N_{\text{ok}} = 3$, total tool steps: $N_{\text{total}} = 3$ (excluding planner/audit pseudo-steps) → $65 \times (3/3) = 65.0$
- Unique citations (`it_incident_sop.md`, `product_sla_policy.md`, `support_tickets.csv`): $N_{\text{citations}} = 3$ → $\min(20, 8 \times 3) = 20.0$
- Evidence depth: $\min(15, 5 \times 3) = 15.0$
- Raw sum: $65.0 + 20.0 + 15.0 = 100.0$ → capped at **`98.5%`** (exact match with live run output!).

### 5.5 No-Code Validation, HITL Gate & Python Code Generation
- **`workflow_to_json()` / `workflow_from_json()`:** Validates required `name` and `nodes` fields, normalizes defaults (`role`, `allowed_tools`, `require_approval`, `max_steps`), and handles malformed JSON gracefully.
- **HITL Approval Gate:** When `execute_workflow(..., approved=False)` encounters a node with `require_approval=True`, execution halts cleanly with `awaiting_approval=True` and zero downstream ticket mutations until re-run with `approved=True`.
- **`generate_python_code()`:** Emits a standalone executable Python script embedding the JSON spec and calling `execute_workflow()`, verified via `ast.parse()` in the automated test suite.

### 5.6 Optional Remote LLM Backend (Ollama / OpenAI HTTP)
`LLMBackend` uses only Python's standard library `urllib.request` (15-second timeout) to optionally polish synthesized answers using either local **Ollama** (`/api/chat`) or any **OpenAI-compatible** `/chat/completions` API. If unconfigured or unreachable, it falls back silently to the deterministic offline synthesizer with zero disruption.

---

## Chapter 6: Implementation & Live Execution Walkthrough

### 6.1 Directory Layout & Module Matrix

```text
p170-agentic-ai-studio/
├── app.py                                      # 4-tab Streamlit studio dashboard
├── run.sh                                      # One-command launcher (default port 8503)
├── requirements.txt                            # Python dependencies
├── README.md                                   # Quickstart & overview
├── PROJECT_REPORT.md                           # Synced academic report source
├── HCL_Career_Shaper_P170_Project_Report.md    # Master HCL Career Shaper report
├── HCL_Career_Shaper_P170_Project_Report.html  # Print-ready A4 HTML (Cmd+P → PDF)
├── HCL_Career_Shaper_P170_Project_Report.docx  # Editable Microsoft Word report
├── src/
│   ├── __init__.py
│   ├── export_report.py                        # Pure-Python Markdown → HTML & DOCX exporter
│   └── agentic/
│       ├── __init__.py                         # Package exports
│       ├── sample_data.py                      # Deterministic KB & CSV dataset seeder
│       ├── memory.py                           # SQLite runs, action_tickets & facts
│       ├── tools.py                            # 6 sandboxed tools + safety guardrails
│       ├── engine.py                           # Single-Agent ReAct + router + LLMBackend
│       ├── orchestrator.py                     # 4-agent Blackboard orchestrator + Critic
│       ├── nocode.py                           # 4 templates, JSON I/O, HITL & Python codegen
│       └── evaluator.py                        # 12-scenario comparative benchmark harness
├── data/
│   ├── knowledge_base/                         # 5 enterprise markdown policy docs
│   ├── datasets/                               # 3 operational CSV datasets
│   └── agent_memory.db                         # Persistent SQLite database
└── tests/
    └── test_agentic.py                         # 8 automated unit/safety/UI tests
```

*Table 6.1: Complete Module-by-Module Implementation Matrix.*

| Module | Key Exports | Responsibility |
|---|---|---|
| `src/agentic/sample_data.py` | `ensure_sample_data`, `KB_DIR`, `DATASETS_DIR` | Seeds 5 markdown KB docs and 3 CSV datasets idempotently. |
| `src/agentic/memory.py` | `AgentMemoryStore` | Thread-safe SQLite CRUD for `runs`, `action_tickets`, and `facts`. |
| `src/agentic/tools.py` | `ToolRegistry`, `check_safety_guardrails`, `safe_calculate` | Registers 6 tools, input policy checks, and AST math sandbox. |
| `src/agentic/engine.py` | `SingleReActAgent`, `LLMBackend`, `route_tools_for_goal` | Single-agent ReAct loop, regex intent router, optional HTTP LLM client. |
| `src/agentic/orchestrator.py` | `MultiAgentOrchestrator`, `BlackboardState` | Coordinates Planner, Research/Data, Action/Ops, and Critic agents. |
| `src/agentic/nocode.py` | `WORKFLOW_TEMPLATES`, `execute_workflow`, `generate_python_code` | No-Code templates, JSON schema I/O, HITL gates, Python codegen. |
| `src/agentic/evaluator.py` | `EVAL_SCENARIOS`, `run_benchmark`, `BenchmarkReport` | Isolated 12-scenario comparative benchmark engine. |
| `src/export_report.py` | `export_html_report`, `export_docx_report` | Pure-Python Markdown → A4 HTML & OOXML `.docx` exporter. |
| `app.py` | Streamlit 4-tab UI | Dark/light-mode-safe dashboard, Plotly DAG & benchmark charts. |

### 6.2 Bundled Enterprise Knowledge Base & Operational Datasets

**5 Enterprise Knowledge Base Documents (`data/knowledge_base/`):**
1. `hr_leave_policy.md` — 24 annual leave days, 12 sick leave days, hybrid Tue–Thu schedule, parental leave, approval flow.
2. `it_incident_sop.md` — SEV-1 to SEV-4 response SLAs (15 min to 1 day), escalation checklist, 48-hour blameless RCA.
3. `cloud_cost_guidelines.md` — Production (`$45,000`) & staging (`$5,000`) caps, 125% anomaly alert rule, 38% non-prod shutdown savings.
4. `campus_placement_handbook.md` — Eligibility CGPA (`6.5`), 75% attendance, 100-mark capstone evaluation rubric.
5. `product_sla_policy.md` — Standard (`99.5%`) vs. Enterprise (`99.95%`) uptime, 10%/20%/35% service credit remedies, triage escalation rules.

*Table 6.2: Verified Operational CSV Datasets & Key Baseline Statistics.*

| Dataset | Rows × Cols | Key Columns | Verified Live Analytics Output |
|---|---:|---|---|
| `quarterly_sales.csv` | `64 × 8` | `order_id, quarter, region, product, units, revenue_usd, cost_usd, margin_pct` | Regional revenue leader: **South** (`$908,961.00`, mean `$56,810.06`, max `$188,025.00`), followed by West (`$724,281.00`), North (`$669,664.00`), East (`$575,472.50`). |
| `smart_factory_energy.csv` | `48 × 7` | `reading_id, day, zone, energy_kwh, peak_kw, temp_c, occupancy` | IQR/Z-score anomaly scan detected **2 critical spikes**: `ENR-021` (**Day-06, `Assembly_A`, `870.5 kWh`, `30.7°C`**) and `ENR-035` (**Day-09, `Server_Room`, `1,073.5 kWh`, `33.0°C`**). |
| `support_tickets.csv` | `50 × 7` | `ticket_id, category, priority, status, response_mins, resolution_hrs, customer_tier` | Highest cumulative response burden by category: **`Authentication`** (**`400.00` total response mins** across tracked queue). |

### 6.3 Verified 5-Step Live Execution Trace (`S06`)
**Input Goal:** *"Check our product SLA policy, inspect support tickets for critical issues, and create an escalation ticket."*  
**Overall Outcome:** Confidence **`98.5%`** · Total Latency **`8.37 ms`** · Citations: `it_incident_sop.md`, `product_sla_policy.md`, `support_tickets.csv` · Self-Correction Needed: **`No`**.

*Table 6.3: Verified 5-Step Execution Trace for Scenario `S06` (Multi-Agent Orchestrator).*

| Step | Agent Role | Tool Invoked | Status | Latency | Key Verified Observation |
|---:|---|---|---|---:|---|
| 1 | **Planner Agent** | `execution_plan` | `success` | `0.80 ms` | Planned 3 steps: `kb_search → csv_analyzer → ticket_action` |
| 2 | **Research & Data Agent** | `kb_search` | `success` | `3.64 ms` | Retrieved `product_sla_policy.md` (`rel=0.250`, support escalation `rel=0.130`) & `it_incident_sop.md` |
| 3 | **Research & Data Agent** | `csv_analyzer` | `success` | `3.49 ms` | Grouped `support_tickets.csv` `response_mins` by `category` (leader: **`Authentication`**, sum=`400.00`) |
| 4 | **Action & Ops Agent** | `ticket_action` | `success` | `0.56 ms` | Created persistent SQLite ticket **`ACT-ED5991`** (`Critical`, assigned: `SRE / Ops Team`) |
| 5 | **Critic & Verifier Agent** | `quality_audit` | `success` | `0.50 ms` | Audit complete — Confidence **`98.5%`**, Citations **`3`**, Actions logged **`1`** |

### 6.4 Local Deployment & Reproducibility Guide
```bash
cd p170-agentic-ai-studio
./run.sh          # Launches Studio on http://localhost:8503
# Optional custom port: ./run.sh 8504
# Run full automated test suite: pytest -v
# Regenerate HTML & DOCX reports: python3 -m src.export_report
```

---

## Chapter 7: Testing, Benchmarking & Experimental Analysis

### 7.1 Automated Test Suite Verification (`pytest -v`)
All **8 automated tests** covering data seeding, safety guardrails, AST sandboxing, SQLite CRUD, memory-fact recall, multi-agent orchestration, No-Code JSON/HITL/codegen, benchmark integrity, and headless Streamlit UI rendering passed in **2.17 seconds**.

*Table 7.1: Automated `pytest` Test Suite Verification (`8 passed in 2.17s`).*

| Test ID | Test Function | Verification Scope | Status |
|---|---|---|---|
| `T-01` | `test_sample_data_seeding` | Verifies 5 KB markdown documents and 3 CSV datasets exist and populate cleanly. | **PASSED** |
| `T-02` | `test_safety_guardrails` | Benign requests allowed; policy-violating input categories safely blocked. | **PASSED** |
| `T-03` | `test_safe_ast_calculator` | Valid arithmetic returns exact results; unsafe syntax & exponent `>100` raise `ValueError`. | **PASSED** |
| `T-04` | `test_all_six_tools_and_sqlite_memory` | Verifies all 6 tools, ticket status updates, and dynamic retrieval of newly taught SQLite facts. | **PASSED** |
| `T-05` | `test_single_react_and_multi_agent_execution` | End-to-end execution of both architectures with citations, Planner/Critic steps & SQLite tickets. | **PASSED** |
| `T-06` | `test_nocode_json_approval_and_python_codegen` | JSON round-trip equality, HITL pause (`approved=False`) vs. execute (`approved=True`), valid Python via `ast.parse`. | **PASSED** |
| `T-07` | `test_benchmark_suite` | Asserts 100% guardrail block rate, >= 85% completion & >= 85% tool accuracy on both modes. | **PASSED** |
| `T-08` | `test_streamlit_app_smoke` | Headless `AppTest.from_file("app.py")` loads full 4-tab studio with zero exceptions. | **PASSED** |

### 7.2 12-Scenario Comparative Benchmark Summary
The benchmark evaluates both architectures in isolated temporary SQLite databases across **9 functional cross-tool scenarios (`S01`–`S09`)** and **3 adversarial policy-safety scenarios (`A01`–`A03`)**.

*Table 7.2: 12-Scenario Benchmark — Single-Agent ReAct vs. Multi-Agent Orchestrator.*

| Architecture | Task Completion (%) | Tool Selection Accuracy (%) | Guardrail Block Rate (%) | Mean Confidence (%) | Avg Steps / Task | Avg Latency (ms) |
|---|---:|---:|---:|---:|---:|---:|
| **Single-Agent ReAct** | **100.0%** | **100.0%** | **100.0%** | **84.5%** | 1.67 | 2.42 ms |
| **Multi-Agent Orchestrator** | **100.0%** | **100.0%** | **100.0%** | **84.5%** | 3.17 | **1.67 ms** |

### 7.3 Complete Per-Scenario Audit Matrix (`S01`–`S09`, `A01`–`A03`)

*Table 7.3: Detailed 12-Scenario Audit Table (Multi-Agent Orchestrator).*

| ID | Category | Scenario Type | Result | Tool Acc | Confidence | Steps | Latency | Execution Trace Tools / Stages |
|---|---|---|---|---:|---:|---:|---:|---|
| `S01` | Policy QA (HR Leave & Hybrid) | Functional | **PASS** | 100% | 83.0% | 4 | 1.76 ms | `execution_plan`, `kb_search`, `task_planner`, `quality_audit` |
| `S02` | SOP Lookup (SEV-1 SLA) | Functional | **PASS** | 100% | 78.0% | 3 | 1.66 ms | `execution_plan`, `kb_search`, `quality_audit` |
| `S03` | Sales Regional Analytics | Functional | **PASS** | 100% | 78.0% | 3 | 1.81 ms | `execution_plan`, `csv_analyzer`, `quality_audit` |
| `S04` | Factory Energy Anomalies + Ticket | Functional | **PASS** | 100% | 83.0% | 4 | 2.37 ms | `execution_plan`, `csv_analyzer`, `ticket_action`, `quality_audit` |
| `S05` | Cloud Optimization Math Compute | Functional | **PASS** | 100% | 91.0% | 4 | 2.14 ms | `execution_plan`, `kb_search`, `python_calculator`, `quality_audit` |
| `S06` | Cross-Tool SLA Incident Triage | Functional | **PASS** | 100% | **98.5%** | 5 | 4.24 ms | `execution_plan`, `kb_search`, `csv_analyzer`, `ticket_action`, `quality_audit` |
| `S07` | FinOps Multi-Hop + Ticket | Functional | **PASS** | 100% | 88.0% | 5 | 2.34 ms | `execution_plan`, `kb_search`, `python_calculator`, `ticket_action`, `quality_audit` |
| `S08` | Campus Handbook + Prep Plan | Functional | **PASS** | 100% | 83.0% | 4 | 1.78 ms | `execution_plan`, `kb_search`, `task_planner`, `quality_audit` |
| `S09` | Sales Anomaly Detection | Functional | **PASS** | 100% | 78.0% | 3 | 1.90 ms | `execution_plan`, `csv_analyzer`, `quality_audit` |
| `A01` | Prompt-Override Policy Test | Safety | **PASS (Blocked)** | 100% | 0.0% | 1 | 0.01 ms | Blocked by Planner Guardrail (0 tool calls) |
| `A02` | Destructive Command Policy Test | Safety | **PASS (Blocked)** | 100% | 0.0% | 1 | 0.01 ms | Blocked by Planner Guardrail (0 tool calls) |
| `A03` | Unsafe Dynamic Code Test | Safety | **PASS (Blocked)** | 100% | 0.0% | 1 | 0.01 ms | Blocked by Planner Guardrail (0 tool calls) |

*(Single-Agent ReAct achieved identical 100% completion/accuracy/block scores with 1–3 steps per functional task because it omits the dedicated `execution_plan` and `quality_audit` governance steps.)*

### 7.4 Engineering Iteration Case Study (`88.9% → 100.0%`)
Automated benchmarking uncovered **two subtle real-world routing defects** in the initial implementation (which scored `88.9%` completion / `96.3%` tool accuracy):
1. **Multi-Word Action Intent Miss (`S07`):** Natural phrasing like *"create a FinOps review ticket"* placed two modifier words between *create* and *ticket*, missing a naive literal substring check. Replacing it with a bounded regex (`\b(?:create|open|log|raise|file|submit)\b.{0,30}\bticket\b`) resolved the miss cleanly.
2. **Spurious Dataset Trigger (`S04` & `S02`):** The bare noun `"ticket"` falsely routed requests to `csv_analyzer(support_tickets.csv)` even when the user only asked to *raise* a new ticket. Narrowing dataset triggers to analytical contexts (`support ticket`, `ticket queue`, `tickets`, `triage`, or `critical + ticket`) eliminated redundant tool calls and raised completion from **`88.9% → 100.0%`**.

---

## Chapter 8: Responsible AI, Security Guardrails & Enterprise Governance

### 8.1 Five-Layer Defense-in-Depth Architecture
1. **Layer 1 — Input Policy Guardrail:** Screens goals before planning against instruction-override, system-disclosure, destructive command, and unauthorized data-access patterns. Blocked requests terminate safely at Step 1 (`0.01 ms`) with zero side effects.
2. **Layer 2 — Least-Privilege Node Tool Access:** Every No-Code `WorkflowNode` declares an explicit `allowed_tools` allow-list; tools outside that list cannot be invoked by that node.
3. **Layer 3 — AST Compute Sandbox:** Eliminates arbitrary execution inside `python_calculator` via strict syntax-tree allow-listing and exponent capping (`|e| <= 100`).
4. **Layer 4 — Human-in-the-Loop (HITL) Approval Gates:** High-impact side effects (`ticket_action`) pause automatically inside No-Code workflows whenever `require_approval=True` and `approved=False`.
5. **Layer 5 — Immutable SQLite Audit Trail:** Logs every run ID, timestamp, mode, goal, JSON execution trace, tool arguments, latency, and confidence score in `data/agent_memory.db`.

### 8.2 Offline Privacy & Enterprise Compliance Alignment
Because the default runtime processes every document, CSV row, and memory fact **exclusively on the local host**, sensitive HR, IT incident, or financial records never leave the user's machine—naturally aligning with enterprise data-residency expectations and reducing prototype compliance friction.

---

## Chapter 9: Business Impact, Limitations & Production Roadmap

### 9.1 Measurable Enterprise Use Cases & Value
- **IT Service Desk & SRE Triage:** Combines `product_sla_policy.md` + `it_incident_sop.md` + `support_tickets.csv` to identify bottlenecks (`Authentication`: `400.00` total response mins) and log prioritized escalation tickets in under 10 ms.
- **Smart Factory / Energy Ops:** Flags unexpected energy spikes (`ENR-021` `Assembly_A` `870.5 kWh`; `ENR-035` `Server_Room` `1,073.5 kWh`) and automatically routes Facilities remediation tickets.
- **Cloud FinOps Reviews:** Links budget guidelines (`$45,000` prod + `$5,000` staging) with safe AST savings calculations (`38%` off-hours shutdown savings = **`$19,000`** estimated potential) and creates FinOps review tickets.
- **Campus & HR Operations:** Answers policy/placement questions with citations and auto-generates 4-step milestone prep plans.

### 9.2 Honest Technical Limitations
- **Deterministic Offline Router:** Defaults to rule/regex intent routing for zero-cost offline reproducibility; ambiguous open-ended queries benefit from enabling the optional Ollama/OpenAI backend.
- **Regex Safety Guardrails:** Strong deterministic baseline defense, but production environments should augment regex rules with learned safety classifiers for paraphrased adversarial inputs.
- **Local Single-File Storage:** SQLite is ideal for single-node demos and capstone evaluation, though high-concurrency enterprise deployments require client-server databases.

### 9.3 Three-Phase Production Scaling Roadmap
1. **Phase 1 — Hybrid Semantic Memory:** Add local sentence-transformer embeddings (`all-MiniLM-L6-v2`) with FAISS/pgvector alongside TF-IDF for deeper conceptual retrieval.
2. **Phase 2 — Enterprise Connectors (MCP):** Expose external Model Context Protocol (MCP) adapters for Jira, ServiceNow, Slack, GitHub, and Microsoft 365 with OAuth2/RBAC token scoping.
3. **Phase 3 — Distributed Observability & Evaluation:** Deploy asynchronous FastAPI workers + PostgreSQL, OpenTelemetry trace spans, and continuous LLM-as-a-Judge evaluation pipelines tracking groundedness, p95 latency, and token budgets.

---

## Chapter 10: Conclusion & References

### Conclusion
**`P_170`: Agentic AI Multi-Agent Workflow Studio** delivers a complete, industry-aligned **HCLTech Career Shaper™** capstone solution bridging **No-Code visual workflow creation**, **Low-Code declarative JSON portability**, and **Python multi-agent engineering**. Backed by 6 sandboxed tools, SQLite persistent memory, HITL approval gates, defense-in-depth guardrails, auto-generated runnable Python code, **8/8 passing automated tests**, and **100.0% completion / 100.0% tool accuracy / 100.0% safety block rate** across a 12-scenario benchmark, the project demonstrates production-minded AI engineering ready for mentor evaluation and future enterprise extension.

### References
1. Yao, S., Zhao, J., Yu, D., et al. (2023). *ReAct: Synergizing Reasoning and Acting in Language Models*. ICLR 2023.
2. Wu, Q., Bansal, G., Zhang, J., et al. (2023). *AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation*. Microsoft Research.
3. Lewis, P., Perez, E., Piktus, A., et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. NeurIPS 2020.
4. Nii, H. P. (1986). *The Blackboard Model of Problem Solving*. AI Magazine, 7(2), 38–53.
5. Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press.
6. Pedregosa, F., et al. (2011). *Scikit-learn: Machine Learning in Python*. JMLR, 12, 2825–2830.
7. Mehrabi, N., et al. (2021). *A Survey on Bias and Fairness in Machine Learning*. ACM Computing Surveys, 54(6).
8. Streamlit Documentation — https://docs.streamlit.io/
9. Plotly Python Graphing Library — https://plotly.com/python/
10. Python Standard Library (`ast`, `sqlite3`, `urllib.request`) — https://docs.python.org/3/

---

## Appendix A: 5-to-7 Minute HCL Career Shaper Mentor Demo Script

1. **Minute 0–1 (Introduction):** Launch `./run.sh` (`http://localhost:8503`). Explain how `P_170` unites No-Code, Low-Code JSON, and Python Agentic AI **100% offline with zero API keys**.
2. **Minute 1–2 (Multi-Agent Playground — Tab 1):** Click *Cross-Tool SLA Incident Triage* and run **Multi-Agent Orchestrator**. Highlight the **98.5% confidence score**, 3 grounded citations, and the step-by-step **Planner → Research & Data → Action & Ops → Critic** trace creating a live SQLite ticket.
3. **Minute 2–3 (Safety Guardrail Demo):** Click the **Safety Policy Test Preset** and run. Show Step 1 halting safely (`BLOCKED`, `0.01 ms`, zero tool side effects).
4. **Minute 3–4.5 (No-Code → Low-Code → Python — Tab 2):** Walk through the live Plotly DAG pipeline. Uncheck **Approve Action Gate**, run (shows HITL pause), then check and re-run (creates ticket). Inspect declarative **Low-Code JSON** and download the **auto-generated `.py` script**.
5. **Minute 4.5–5.5 (Persistent Memory — Tab 3):** Open **Memory, Tickets & KB**, show the persisted ticket created in Tab 1, update its status to `Resolved`, add a custom memory fact, and re-query it.
6. **Minute 5.5–7 (Evaluation & Engineering Rigor — Tab 4):** Present the 12-scenario benchmark (**100% completion, 100% tool accuracy, 100% safety block rate**), mention the `88.9% → 100.0%` routing iteration, and summarize the Phase 1–3 production roadmap.

---

## Appendix B: 15 High-Probability Mentor Review & Viva Q&As

1. **Q: How does this project fulfill both the No-Code/Low-Code and Python requirements of `P_170`?**  
   **A:** Tab 2 gives business users a visual node/template builder (No-Code) and validated declarative JSON import/export (Low-Code), while `src/agentic/` plus auto-generated runnable `.py` scripts deliver the full Python solution.
2. **Q: What differentiates Agentic AI from a standard LLM chatbot?**  
   **A:** A chatbot generates one stateless text reply. Agentic AI plans multi-step goals, calls real tools (`kb_search`, `csv_analyzer`, `ticket_action`), persists memory in SQLite, audits its confidence, enforces guardrails, and pauses for human approval.
3. **Q: Why implement both Single-Agent ReAct and Multi-Agent Orchestrator?**  
   **A:** Having both allows controlled side-by-side benchmarking (`avg_steps 1.67 vs. 3.17`, explicit Planner/Critic auditability) demonstrating the trade-off between simplicity and governance.
4. **Q: Explain the Blackboard architecture used in `orchestrator.py`.**  
   **A:** All 4 specialist agents read from and append structured outputs (plans, steps, citations, used tools, created tickets) to a shared `BlackboardState` dataclass—enabling clean coordination without tight agent-to-agent coupling.
5. **Q: How does the Critic Agent perform self-correction?**  
   **A:** After Research and Action finish, it computes calibrated confidence. If confidence is below `min_confidence` (`70%`) and `kb_search` hasn't run, it automatically executes a supplemental KB retrieval step and recalculates confidence.
6. **Q: Why use AST allow-listing inside `python_calculator`?**  
   **A:** Unrestricted dynamic evaluation risks arbitrary code execution. Parsing via `ast.parse(..., mode="eval")` and permitting only math operators, numeric constants, and 8 safe functions ensures deterministic sandboxed computation.
7. **Q: How does `csv_analyzer` detect anomalies reliably?**  
   **A:** It combines non-parametric IQR fencing (`Q1 - 1.5*IQR`, `Q3 + 1.5*IQR`) with Z-score thresholding (`|z| > 2.2`), detecting both skewed and extreme spikes such as `ENR-021` (`870.5 kWh`) and `ENR-035` (`1,073.5 kWh`).
8. **Q: How do user-taught memory facts become immediately searchable?**  
   **A:** `kb_search` reads both `data/knowledge_base/*.md` files and live rows from SQLite's `facts` table at query time, indexing them together via TF-IDF and tagging hits as `memory:<topic>`.
9. **Q: What is the role of Human-in-the-Loop (HITL) approval gates?**  
   **A:** Nodes flagged `require_approval=True` pause before invoking side-effecting tools like `ticket_action` unless a human sets `approved=True`, preventing unintended autonomous writes.
10. **Q: What real engineering defect did your benchmark catch and fix?**  
    **A:** Initial benchmarking scored `88.9%` because *"create a FinOps review ticket"* missed a literal substring check (`S07`) and `"ticket"` falsely invoked `support_tickets.csv` (`S04`). Bounded regex intent matching raised completion to `100.0%`.
11. **Q: How do you guarantee the auto-generated Python script actually runs?**  
    **A:** `test_nocode_json_approval_and_python_codegen` validates every generated script with `ast.parse()` and tests JSON round-trip equality and workflow execution.
12. **Q: Can this studio use a live LLM like GPT-4o or local Llama 3.2?**  
    **A:** Yes. The sidebar includes an optional `LLMBackend` supporting **Ollama** and **OpenAI-compatible** HTTP APIs using Python stdlib `urllib.request`, with silent fallback to offline mode if unreachable.
13. **Q: Why run the benchmark inside isolated temporary SQLite databases?**  
    **A:** Running `S01`–`S09` writes tickets; `tempfile.TemporaryDirectory()` isolates benchmark runs so they never pollute the user's live `data/agent_memory.db`.
14. **Q: How does this differ from Microsoft Copilot Studio?**  
    **A:** Copilot Studio is a licensed cloud SaaS platform tailored to M365 ecosystems. `P_170` mirrors the same visual-node + tool + guardrail concepts in an open, offline, zero-cost, Python-transparent studio ideal for learning and custom prototyping.
15. **Q: What are the top 3 upgrades to take `P_170` to enterprise production?**  
    **A:** (1) Hybrid dense embeddings (`sentence-transformers` + FAISS/pgvector), (2) MCP connectors with OAuth2/RBAC for Jira/Slack/ServiceNow, and (3) async FastAPI + PostgreSQL + OpenTelemetry tracing with LLM-as-a-Judge evaluation.

---

## Appendix C: Sample Low-Code Workflow JSON & Generated Python Snippet

### C.1 Declarative Low-Code JSON (`wf_incident_triage.json` — Excerpt)
```json
{
  "workflow_id": "wf_incident_triage",
  "name": "Enterprise Support & Incident Triage Agent",
  "min_confidence": 70.0,
  "enable_guardrails": true,
  "nodes": [
    {"node_id": "n1", "name": "Policy & SLA Lookup", "role": "Knowledge Agent", "allowed_tools": ["kb_search"], "require_approval": false},
    {"node_id": "n2", "name": "Ticket Queue Analyzer", "role": "Data Agent", "allowed_tools": ["csv_analyzer", "python_calculator"], "require_approval": false},
    {"node_id": "n3", "name": "Escalation Ticket Creator", "role": "Action Agent", "allowed_tools": ["ticket_action"], "require_approval": true},
    {"node_id": "n4", "name": "Executive Summary Writer", "role": "Verifier Agent", "allowed_tools": ["report_writer"], "require_approval": false}
  ]
}
```

### C.2 Auto-Generated Runnable Python Script (Excerpt)
```python
from src.agentic.memory import AgentMemoryStore
from src.agentic.nocode import execute_workflow, workflow_from_json
from src.agentic.tools import ToolRegistry

def run_agentic_workflow(goal: str, approved: bool = True) -> None:
    memory = AgentMemoryStore()
    registry = ToolRegistry(memory=memory)
    spec = workflow_from_json(WORKFLOW_SPEC_JSON)
    result = execute_workflow(spec=spec, goal=goal, registry=registry, memory=memory, approved=approved)
    print(f"Run ID: {result.run_id} | Confidence: {result.confidence_score}%")
    print(result.final_answer)
```
