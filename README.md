# P_170: Agentic AI Multi-Agent Workflow Studio

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.38%2B-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.5%2B-F7931E?logo=scikit-learn&logoColor=white)
![SQLite](https://img.shields.io/badge/Memory-SQLite-003B57?logo=sqlite&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20DAG%20%26%20Charts-3F4F75?logo=plotly&logoColor=white)

A complete **No-Code / Low-Code + Python Agentic AI** studio fulfilling **`P_170`**. Runs **100% locally and offline with zero paid API keys required**, while supporting optional **OpenAI-compatible** and **Ollama** HTTP backends.

---

## Core Capabilities

- **Multi-Agent Orchestrator (`src/agentic/orchestrator.py`)** — 4 specialized agents sharing a Blackboard state: **Planner Agent → Research & Data Agent → Action & Ops Agent → Critic & Verifier Agent** (with a 1-step self-correction loop).
- **Single-Agent ReAct Engine (`src/agentic/engine.py`)** — Bounded *Think → Act → Observe → Synthesize* execution loop for direct architectural comparison.
- **No-Code / Low-Code Workflow Builder (`src/agentic/nocode.py`)** — 4 pre-built templates, interactive node editor, Human-in-the-Loop approval gates, live Plotly DAG pipeline diagram, declarative JSON import/export, and **auto-generated runnable Python code**.
- **6 Safe Python Tools (`src/agentic/tools.py`)** — `kb_search` (TF-IDF retrieval over local docs & learned facts), `csv_analyzer` (summary, groupby, IQR/z-score anomaly detection, top-N), `python_calculator` (AST-sandboxed math), `task_planner`, `ticket_action` (persistent SQLite actions), and `report_writer`.
- **Persistent SQLite Memory (`src/agentic/memory.py`)** — Tracks agent run logs, stateful action tickets (`Open` / `In Progress` / `Resolved` / `Escalated`), and user-taught facts immediately searchable by agents.
- **Safety Guardrails & 12-Scenario Benchmark (`src/agentic/evaluator.py`)** — Evaluates functional task completion, tool routing accuracy, safety policy blocking, confidence, steps, and latency across both architectures.

---

## System Architecture

```mermaid
flowchart LR
    U[User Goal / Workflow] --> G[Safety Guardrail Layer]
    G --> P[Planner Agent]
    P --> RD[Research & Data Agent<br/>kb_search · csv_analyzer · python_calculator]
    P --> AO[Action & Ops Agent<br/>task_planner · ticket_action · report_writer]
    RD --> BB[(Shared Blackboard &<br/>SQLite Memory)]
    AO --> BB
    BB --> C[Critic & Verifier Agent<br/>Self-Correction & Confidence]
    C --> UI[4-Tab Streamlit Studio<br/>No-Code · Low-Code JSON · Python Code]
```

---

## Quickstart

```bash
git clone https://github.com/AchintyaRauniyar/p170-agentic-ai-studio.git
cd p170-agentic-ai-studio
pip install -r requirements.txt
./run.sh
```

Defaults to port **`8503`** so it can run side-by-side with `P_204` (`8502`). Pass a custom port as `./run.sh 8504`.

### Run Automated Tests
```bash
pytest -v
```

---

## Directory Layout

```text
p170-agentic-ai-studio/
├── app.py                              # 4-tab Streamlit studio UI
├── run.sh                              # One-command launcher (default port 8503)
├── requirements.txt                    # Dependencies
├── src/agentic/
│   ├── sample_data.py                  # Seeds 5 KB markdown docs & 3 CSV datasets
│   ├── memory.py                       # SQLite runs, action tickets & facts
│   ├── tools.py                        # 6 sandboxed Python tools + guardrails
│   ├── engine.py                       # Single-Agent ReAct + optional HTTP LLM backend
│   ├── orchestrator.py                 # 4-agent Blackboard orchestrator + self-check
│   ├── nocode.py                       # Templates, JSON I/O, HITL gates, Python codegen
│   └── evaluator.py                    # 12-scenario comparative benchmark
├── src/export_report.py                # Pure-Python report exporter (HTML & DOCX)
├── data/                               # Seeded KB docs, CSV datasets & SQLite DB
├── tests/test_agentic.py               # Unit, safety, codegen & UI smoke tests
├── PROJECT_REPORT.md                   # Complete academic report + Viva Q&As
├── P170_Detailed_Project_Report.html   # Print-ready HTML report
└── P170_Detailed_Project_Report.docx   # Editable Word submission report
```

See [PROJECT_REPORT.md](PROJECT_REPORT.md) for the complete academic project report, mathematical formulation, verified benchmark tables, and viva preparation guide.
