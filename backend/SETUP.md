# TaskBoard Backend (FastAPI + Clerk + PostgreSQL)

This starter API authenticates users with Clerk session JWTs and stores each task with its Clerk user ID.

## Important security rule

The backend derives the owner from the verified JWT `sub` claim. It never accepts an owner/user ID from the request body. Every list, update, and delete query is scoped to the authenticated user.

## Setup

1. Copy `.env.example` to `.env`.
2. Set `DATABASE_URL` to the PostgreSQL database supplied by the team.
3. In Clerk, configure the instance issuer and JWKS URL, then set `CLERK_ISSUER` and `CLERK_JWKS_URL`.
4. Install dependencies and run:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://localhost:8000/docs.

## API

All `/tasks` endpoints require `Authorization: Bearer <Clerk session JWT>`.

- `GET /tasks` — list only the signed-in user's tasks. Optional `?include_completed=false`.
- `POST /tasks` — create a task. Body: `{"title":"Learn FastAPI","description":"Build the API"}`.
- `PATCH /tasks/{id}` — update supplied fields, e.g. `{"done":true}`.
- `DELETE /tasks/{id}` — delete a task owned by the signed-in user.
- `GET /health` — basic health check.

## Frontend integration contract

After Clerk signs a user in, the frontend obtains a fresh session token and sends it with every API request:

```javascript
const token = await getClerkSessionToken(); // Use the frontend's Clerk SDK
const response = await fetch("http://localhost:8000/tasks", {
  headers: { Authorization: `Bearer ${token}` }
});
```

For POST/PATCH, also send `Content-Type: application/json` and the JSON body.

Do not send a `user_id` in the task body. The API gets the user identity from the verified Clerk token.

## Database integration

The team should agree on the PostgreSQL database name, credentials, and Docker Compose service name before wiring this into the shared Compose file. Do not commit `.env` or real credentials.

The starter creates tables automatically at application startup for local development. Before production, replace this with Alembic migrations and review deployment/security settings.
