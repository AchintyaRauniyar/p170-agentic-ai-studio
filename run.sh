#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if [ ! -d "data/knowledge_base" ] || [ -z "$(ls -A data/knowledge_base 2>/dev/null || true)" ]; then
  echo "Seeding local knowledge base and CSV datasets..."
  python3 -m src.agentic.sample_data
fi

PORT="${1:-8503}"
echo "Launching P_170: Agentic AI Multi-Agent Workflow Studio on http://localhost:${PORT} ..."
exec streamlit run app.py --server.port "${PORT}"
