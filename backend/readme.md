# TaskBoard Backend

## 1. Overview

The TaskBoard backend is developed using Python and FastAPI.

It handles communication between the frontend and PostgreSQL database.

## 2. Backend Responsibilities

- Receive HTTP requests from the frontend.
- Validate incoming task data.
- Create new tasks.
- Retrieve all tasks.
- Update task completion status.
- Communicate with PostgreSQL.
- Return JSON responses.
- Handle errors and invalid requests.

## 3. API Endpoints

| Method | Endpoint | Purpose | Success Status |
|---|---|---|---|
| GET | /tasks | Retrieve all tasks | 200 OK |
| POST | /tasks | Create a task | 201 Created |
| PATCH | /tasks/{id} | Update task completion | 200 OK |

## 4. Create Task API

**Request: POST /tasks**

```json
{
  "title": "Buy milk"
}
```

**Response:**

```json
{
  "id": 1,
  "title": "Buy milk",
  "done": false
}
```

## 5. Get All Tasks API

**Request: GET /tasks**

**Response:**

```json
[
  {
    "id": 1,
    "title": "Buy milk",
    "done": false
  }
]
```

## 6. Update Task API

**Request: PATCH /tasks/1**

```json
{
  "done": true
}
```

**Response:**

```json
{
  "id": 1,
  "title": "Buy milk",
  "done": true
}
```

## 7. Database Connection

The backend uses PostgreSQL.

The database connection address comes from the DATABASE_URL environment variable in the .env file.

Real database credentials must never be committed to GitHub.

## 8. Validation

- Task title must not be empty.
- Task title must not exceed 200 characters.
- Invalid requests should return appropriate error responses