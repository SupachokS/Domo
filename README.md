# ProjectFlow

A dark-themed full-stack project management starter.

## Stack
- Frontend: Next.js App Router, TypeScript, Tailwind CSS
- Backend: FastAPI, Pydantic
- Database: PostgreSQL (Docker Compose)
- Tests: Pytest (API), Playwright-ready frontend setup

## Current scope
This is an initial runnable scaffold. The dashboard uses clearly labeled demo data.
The API exposes health and project/task endpoints backed by in-memory demo data for the first milestone.
PostgreSQL is provisioned in Docker but database persistence and authentication are intentionally
left for the next implementation milestone.

## Requirements
- Node.js 20+
- Python 3.11+
- Docker Desktop (optional for the API-only demo; required for PostgreSQL)

## Run backend
```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8000
```
API docs: http://localhost:8000/docs

## Run frontend
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:3000

## Run PostgreSQL
From the repository root:
```bash
docker compose up -d db
```

## Run backend tests
```bash
cd backend
pytest
```

## Environment
Copy `.env.example` to `.env` and set values locally. Never commit secrets.

## Important limitations
- Demo project/task data is in memory and resets when the backend restarts.
- Authentication, authorization, durable database repositories, file uploads, email and production deployment are not implemented yet.
- Do not use this scaffold as a production system until those items and the security checklist are completed.
