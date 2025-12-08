# API Documentation — Zippee Assignment

Base URL (local): `http://localhost:8000/`

Schema and interactive docs

- OpenAPI JSON schema: `/openapi/`
- Interactive docs (ReDoc): `/docs/`

Endpoints

User endpoints (under `/user/`)
- `user/register/` — register a user (not documented here)
- `user/login/` — login (not documented here)

Task endpoints (under `/task_manager/`)

- GET `/task_manager/all_task/` — list tasks (paginated)
  - Query params: `page`, `page_size`
  - Example request:

    ```bash
    curl -X GET "http://localhost:8000/task_manager/all_task/"
    ```

  - Example response (200):

    ```json
    {
      "count": 3,
      "next": null,
      "previous": null,
      "results": [
        {
          "id": "e7b9c8a0-...",
          "title": "Initial Task",
          "description": "Initial description",
          "is_completed": false,
          "status": "pending",
          "created_at": "2025-12-08T12:00:00Z",
          "updated_at": "2025-12-08T12:00:00Z"
        }
      ]
    }
    ```

- POST `/task_manager/create_task/` — create a task
  - Body (JSON):

    ```json
    {
      "title": "New Task",
      "description": "Do the thing",
      "is_completed": false,
      "status": "pending"
    }
    ```

  - Example cURL:

    ```bash
    curl -X POST "http://localhost:8000/task_manager/create_task/" \
      -H "Content-Type: application/json" \
      -d '{"title":"New Task","description":"Do the thing","is_completed":false,"status":"pending"}'
    ```

  - Example response (201):

    ```json
    {
      "id": "5a1f6e2a-...",
      "title": "New Task",
      "description": "Do the thing",
      "is_completed": false,
      "status": "pending",
      "created_at": "2025-12-08T12:34:00Z",
      "updated_at": "2025-12-08T12:34:00Z"
    }
    ```

- GET `/task_manager/get_task/<task_id>/` — retrieve a task by id
  - Example:

    ```bash
    curl -X GET "http://localhost:8000/task_manager/get_task/5a1f6e2a-.../"
    ```

  - Example response (200):

    ```json
    {
      "id": "5a1f6e2a-...",
      "title": "New Task",
      "description": "Do the thing",
      "is_completed": false,
      "status": "pending",
      "created_at": "2025-12-08T12:34:00Z",
      "updated_at": "2025-12-08T12:34:00Z"
    }
    ```

- PUT `/task_manager/update_task/<task_id>/` — update a task (partial updates allowed)
  - Body (JSON): any subset of task fields. Example:

    ```json
    { "title": "Updated Title", "status": "in_progress" }
    ```

  - Example cURL:

    ```bash
    curl -X PUT "http://localhost:8000/task_manager/update_task/5a1f6e2a-.../" \
      -H "Content-Type: application/json" \
      -d '{"title":"Updated Title","status":"in_progress"}'
    ```

  - Example response (200):

    ```json
    {
      "updated_data": {
        "id": "5a1f6e2a-...",
        "title": "Updated Title",
        "description": "Do the thing",
        "is_completed": false,
        "status": "in_progress",
        "created_at": "2025-12-08T12:34:00Z",
        "updated_at": "2025-12-08T12:40:00Z"
      }
    }
    ```

- DELETE `/task_manager/delete_task/<task_id>/` — delete a task
  - Example cURL:

    ```bash
    curl -X DELETE "http://localhost:8000/task_manager/delete_task/5a1f6e2a-.../"
    ```

  - Example response (200):

    ```json
    {
      "response": "Task Deleted",
      "deleted_data": { /* task object that was deleted */ }
    }
    ```

Filtering tasks by status

- GET `/task_manager/all_task/?status=pending` — filter tasks (note: `TaskFilterByStatus` view also exists at a different path if used).

Notes

- The project includes an OpenAPI schema at `/openapi/` and interactive ReDoc UI at `/docs/`.
- During local development the task endpoints are configured to allow unauthenticated access for convenience; in production you should secure them with authentication & permissions.
