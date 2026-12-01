
# TaskBoard Frontend

## 1. Overview

The TaskBoard frontend is developed using HTML, CSS and JavaScript.

It provides a user interface that allows users to create tasks, view tasks, mark tasks as completed and delete tasks.

The frontend communicates with the FastAPI backend through HTTP API requests.

## 2. Page Layout

The TaskBoard page contains the following elements:

- **Header:** Displays the TaskBoard application name.
- **Task Input:** Allows users to enter a new task title.
- **Add Button:** Creates a new task.
- **Task List:** Displays all available tasks.
- **Complete Button:** Allows users to mark tasks as completed.
- **Delete Button:** Allows users to delete tasks.

## 3. Task Creation Behaviour

1. The user enters a task title in the input field.
2. The user clicks the Add button.
3. JavaScript checks whether the input is empty.
4. If the input is empty, the task is not submitted.
5. If valid, the frontend sends a POST request to the backend.
6. The newly created task is displayed in the task list.

## 4. Task List Display

- When the page loads, the frontend sends a GET request to retrieve all tasks.
- The backend returns the tasks in JSON format.
- JavaScript displays the task titles in the task list.
- Task titles are displayed as plain text, not HTML.

## 5. Complete Task Behaviour

1. The user clicks the completion control beside a task.
2. The frontend sends a PATCH request to update the task status.
3. The request contains the updated completion status.
4. The task is displayed as completed.

Example request:

{"done": true}


## 6. Delete Task Behaviour

1. The user clicks the Delete button beside a task.
2. The frontend sends a DELETE request to `/tasks/{task_id}`.
3. The backend verifies that the task belongs to the logged-in user.
4. The backend deletes the task from the database.
5. The backend returns HTTP 204 No Content.
6. The frontend removes the task from the displayed list after successful deletion.

If the task is not found, the backend returns HTTP 404.


## 7. Backend API Interactions

Base URL: http://localhost:8000

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /tasks | Retrieve all tasks |
| POST | /tasks | Create a new task |
| PATCH | /tasks/{task_id} | Update task completion |
| DELETE | /tasks/{task_id} | Delete a task (204 No Content on success) |

### Create Task Request

POST /tasks

Request body:

{"title": "Learn Python"}

Example response:

{"id": 1, "title": "Learn Python", "done": false}

## 8. Validation and Safety
- API requests must include the authentication credentials required by the backend.
- Empty task titles should not be submitted.
- Task titles should be displayed as plain text, not HTML.
- API errors should be handled appropriately.
- The frontend should communicate with the backend, not directly with PostgreSQL.

## 9. Technologies Used

- HTML – Page structure
- CSS – Styling and responsive design
- JavaScript – Task functionality and API integration
- FastAPI – Backend API
- PostgreSQL – Database
