
# TaskBoard Database Schema

## 1. Database Overview

TaskBoard uses PostgreSQL as its relational database.

The backend uses SQLAlchemy ORM to interact with the database.

## 2. Table: tasks

| Column | Data Type | Constraints |
|---|---|---|
| id | INTEGER | Primary Key, Auto-generated |
| owner_id | VARCHAR(255) | NOT NULL, Indexed |
| title | VARCHAR(200) | NOT NULL |
| description | TEXT | NULL allowed |
| done | BOOLEAN | NOT NULL, SQLAlchemy default FALSE |
| created_at | TIMESTAMP WITH TIME ZONE | NOT NULL |
| updated_at | TIMESTAMP WITH TIME ZONE | NOT NULL |

## 3. SQL Schema

```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    owner_id VARCHAR(255) NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    done BOOLEAN NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL
);

CREATE INDEX ix_tasks_owner_id ON tasks(owner_id);
```

## 4. Primary Key

- `id` uniquely identifies each task.
- It is the primary key and is automatically generated.

## 5. Constraints

- `owner_id` identifies the user who owns the task.
- `title` is mandatory and limited to 200 characters.
- `description` is optional.
- `done` cannot be NULL.
- `created_at` and `updated_at` cannot be NULL.

## 6. Default Values and Timestamps

- `done` defaults to FALSE through SQLAlchemy.
- `created_at` is initialized with the current UTC timestamp.
- `updated_at` is initialized with the current UTC timestamp.
- SQLAlchemy refreshes `updated_at` when a task is updated.

## 7. User Ownership

- The backend uses Clerk authentication to identify the logged-in user.
- Each task is associated with its owner through `owner_id`.
- The backend filters task operations using the authenticated user's ID.

## 8. Database Indexes

- The primary key index supports task lookup by `id`.
- The `owner_id` index supports user-specific task queries.

## 9. ORM Integration

The backend defines the `Task` model using SQLAlchemy ORM.

The database table name is `tasks`.

The backend uses `Base.metadata.create_all()` to create missing tables during application startup.
