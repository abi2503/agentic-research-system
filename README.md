# Agentic Research System (ARS)

A production-grade, resume-ready multi-agent research & decision system.

## Quickstart
```bash
cp .env.example .env
pip install -e .
python -m ars.cli --q "Compare LangGraph vs AutoGen"
```

## Architecture (v1)
Planner → Researcher → Writer → Report

## Roadmap
- v2: Critic loop + verification
- v3: MCP tools + memory + retries
