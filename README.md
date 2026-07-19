# ProcureAI

The AI Procurement Copilot. This repo contains two apps:

- `web/` — Next.js frontend (UI only; holds the Supabase auth session)
- `api/` — FastAPI backend (all business logic and the AI module)

See `docs/ARCHITECTURE.md`-level context in the original planning conversation
for the full rationale. Short version: Supabase is used for identity + as the
Postgres/Storage host only. Every business rule lives in FastAPI. Next.js
never queries the database directly.

## Prerequisites

- Node.js 20+
- Python 3.11+
- A Supabase project (free tier is enough)
- An Anthropic API key

## Local setup

### 1. Frontend

```bash
cd web
npm install
cp .env.local.example .env.local   # fill in your Supabase project URL/anon key
npm run dev                         # http://localhost:3000
```

### 2. Backend

```bash
cd api
python -m venv venv
source venv/bin/activate            # venv\Scripts\activate on Windows
pip install -r requirements.txt
cp .env.example .env                 # fill in DATABASE_URL, Supabase JWT secret, Anthropic key
uvicorn app.main:app --reload --port 8000   # http://localhost:8000/health
```

Once both are running, `npm run dev` serves the placeholder home page, and
`http://localhost:8000/health` should return `{"status": "ok", ...}`.

### Running backend tests

```bash
cd api
pytest
```

## Milestone status

This repo currently reflects **Milestone 0: Project Setup** only. See
`BACKLOG.md` for ideas deferred to later milestones rather than built now.

## Deployment (once you're ready, not required for Milestone 0)

- `web/` deploys to Vercel, connected to `main`.
- `api/` deploys to Railway or Render, connected to `main`.
- Database/Auth/Storage stay on Supabase — no separate deploy step, just
  environment configuration matching `.env.example`.
