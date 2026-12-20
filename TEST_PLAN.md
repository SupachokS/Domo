# Test Plan

## Backend
- Health endpoint returns HTTP 200 and status=ok.
- Task list returns an array.
- Empty task title is rejected with HTTP 422.
- Valid task creation returns HTTP 201.
- Add tests for task status updates and unknown task IDs.

## Frontend
- Verify dashboard renders at desktop and mobile widths.
- Verify task search filters rows.
- Verify New task modal validates empty titles and adds a task.
- Add Playwright E2E coverage after dependencies are installed.

## Security / release gates
- Implement authentication and server-side authorization.
- Replace in-memory data with PostgreSQL repositories and migrations.
- Add tenant/team isolation tests.
- Configure production CORS, secrets, rate limits and observability.
- Run dependency and container vulnerability scans.
