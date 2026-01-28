# A2A Protocol – Interoperable Multi-Agent Trend Analysis (Customized)

🚀 My hands-on implementation of the **Agent-to-Agent (A2A) protocol** using **Google ADK** + the **A2A Python SDK**.
This repo turns the workshop quickstart into a clean, runnable Python project (not just a notebook).

## 🧠 What this builds
A 3-agent system communicating over **A2A (JSON-RPC)**:

- **Trending Topics Agent** (:10020) → finds current web/social trends
- **Trend Analyzer Agent** (:10021) → deep analysis with quantitative data
- **Host / Orchestrator Agent** (:10022) → calls the two agents sequentially and returns a combined result

## 📂 Structure
- `agents/` → ADK agents (trending, analyzer, host)
- `server/` → A2A Starlette servers + launcher for all 3 services
- `client/` → client that calls the host agent via A2A
- `notebooks/` → original quickstart notebook (reference)

## ⚙️ Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
```

Create `.env`:
```bash
cp .env.example .env
# fill GOOGLE_CLOUD_PROJECT and location
```

Authenticate (Vertex AI):
```bash
gcloud auth application-default login
```

## ▶️ Run
Start servers:
```bash
python server/run_servers.py
```

In a new terminal, call the host:
```bash
python client/run_client.py
```

## ✨ Why A2A?
A2A makes agents interoperable: each agent runs as a service with an AgentCard (metadata + skills),
and the orchestrator can call remote agents through a standard protocol instead of hard-coded integrations.
