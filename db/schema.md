
# TaskBoard Database Schema

## 1. Database Overview

TaskBoard is a task management application that allows users to create, view, complete, and delete tasks.

The application uses PostgreSQL as its relational database to store task information.

The database is designed to store each task with a unique identifier, a title, and its completion status.

## 2. Table Structure

### Table Name: tasks

The `tasks` table stores all tasks created by users.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| id | SERIAL | PRIMARY KEY | Unique identifier for each task |
| title | VARCHAR(200) | NOT NULL | Stores the task title |
| done | BOOLEAN | DEFAULT FALSE | Indicates whether the task is completed |


## 3. Primary Key and Constraints

### Primary Key
- The `id` column is the primary key of the `tasks` table.
- It uniquely identifies each task.
- It does not allow duplicate or NULL values.

### Constraints
- `PRIMARY KEY`: Ensures each task has a unique identifier.
- `NOT NULL`: Ensures that every task has a title.
- `DEFAULT FALSE`: Sets the task completion status to FALSE when no value is provided.


## 4. SQL Schema

```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    done BOOLEAN NOT NULL DEFAULT FALSE
);
```

## 5. Schema Plan

The TaskBoard database initially contains one table named `tasks`.

- Each task has a unique ID.
- Each task must have a title.
- Every new task is marked as incomplete by default.
- The completion status can be updated when a task is completed.

### Future Enhancements

Additional tables or relationships can be introduced if the application requires features such as user accounts or task ownership.
