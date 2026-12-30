"""SQLite-backed persistent memory for agent runs, action tickets, and learned facts."""

from __future__ import annotations

import datetime as dt
import json
import sqlite3
import uuid
from pathlib import Path
from typing import Any

from .sample_data import DEFAULT_DB_PATH


class AgentMemoryStore:
    """Persistent SQLite storage backing Agentic AI memory and stateful tool actions."""

    def __init__(self, db_path: str | Path = DEFAULT_DB_PATH) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS runs (
                    run_id TEXT PRIMARY KEY,
                    timestamp TEXT NOT NULL,
                    mode TEXT NOT NULL,
                    goal TEXT NOT NULL,
                    final_answer TEXT NOT NULL,
                    confidence REAL NOT NULL,
                    steps_count INTEGER NOT NULL,
                    latency_ms REAL NOT NULL,
                    trace_json TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS action_tickets (
                    ticket_id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    category TEXT NOT NULL,
                    priority TEXT NOT NULL,
                    owner TEXT NOT NULL,
                    status TEXT NOT NULL,
                    notes TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS facts (
                    fact_id TEXT PRIMARY KEY,
                    topic TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                """
            )

    def save_run(
        self,
        run_id: str,
        mode: str,
        goal: str,
        final_answer: str,
        confidence: float,
        steps_count: int,
        latency_ms: float,
        trace: list[dict[str, Any]],
    ) -> None:
        now = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._connect() as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO runs
                (run_id, timestamp, mode, goal, final_answer, confidence, steps_count, latency_ms, trace_json)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    run_id,
                    now,
                    mode,
                    goal,
                    final_answer,
                    float(confidence),
                    int(steps_count),
                    float(latency_ms),
                    json.dumps(trace),
                ),
            )

    def list_runs(self, limit: int = 25) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM runs ORDER BY timestamp DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [dict(r) for r in rows]

    def create_ticket(
        self,
        title: str,
        category: str = "Operations",
        priority: str = "Medium",
        owner: str = "Ops Team",
        notes: str = "",
        status: str = "Open",
    ) -> dict[str, Any]:
        ticket_id = f"ACT-{uuid.uuid4().hex[:6].upper()}"
        now = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO action_tickets
                (ticket_id, title, category, priority, owner, status, notes, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (ticket_id, title.strip(), category.strip(), priority.strip(), owner.strip(), status, notes.strip(), now),
            )
        return {
            "ticket_id": ticket_id,
            "title": title.strip(),
            "category": category.strip(),
            "priority": priority.strip(),
            "owner": owner.strip(),
            "status": status,
            "notes": notes.strip(),
            "created_at": now,
        }

    def list_tickets(self, limit: int = 100) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM action_tickets ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [dict(r) for r in rows]

    def update_ticket_status(self, ticket_id: str, new_status: str) -> bool:
        if new_status not in {"Open", "In Progress", "Resolved", "Escalated"}:
            raise ValueError(f"Invalid ticket status: {new_status}")
        with self._connect() as conn:
            cur = conn.execute(
                "UPDATE action_tickets SET status = ? WHERE ticket_id = ?",
                (new_status, ticket_id),
            )
        return cur.rowcount > 0

    def add_fact(self, topic: str, content: str) -> dict[str, Any]:
        fact_id = f"MEM-{uuid.uuid4().hex[:6].upper()}"
        now = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO facts (fact_id, topic, content, created_at) VALUES (?, ?, ?, ?)",
                (fact_id, topic.strip(), content.strip(), now),
            )
        return {"fact_id": fact_id, "topic": topic.strip(), "content": content.strip(), "created_at": now}

    def list_facts(self, limit: int = 50) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM facts ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [dict(r) for r in rows]

    def clear_all(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                "DELETE FROM runs; DELETE FROM action_tickets; DELETE FROM facts;"
            )
