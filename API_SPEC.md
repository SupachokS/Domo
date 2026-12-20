# API Specification (initial)

- `GET /health` — health check
- `GET /api/v1/tasks` — list demo tasks
- `POST /api/v1/tasks` — create a demo task
- `PATCH /api/v1/tasks/{task_id}?status=In%20progress` — update task status

These endpoints currently use in-memory data. They are not authenticated and are not production-ready.
