# Architecture

Initial architecture: Next.js frontend -> FastAPI REST API -> planned PostgreSQL persistence.

The current API is intentionally an in-memory demo. PostgreSQL is provisioned by Docker Compose,
but no ORM models or migrations are connected yet.

## Trust boundaries
- Browser input is untrusted.
- Authorization must be enforced by the backend before multi-user data is introduced.
- Secrets belong in local environment variables, never in source control.
