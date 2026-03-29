# To-Do API Documentation

This API provides RESTful endpoints for managing a To-Do list. All endpoints use raw SQL for database operations and return JSON responses.

## Base URL
`/api/tasks/`

## Endpoints

### 1. Retrieve All Tasks
- **URL**: `/api/tasks/`
- **Method**: `GET`
- **Description**: Fetches a list of all tasks in descending order of their creation.
- **Success Response**: `200 OK`
  ```json
  [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, Eggs, Bread",
      "due_date": "2026-04-01",
      "status": "Pending",
      "created_at": "2026-03-29T15:00:00Z"
    }
  ]
  ```

### 2. Create a Task
- **URL**: `/api/tasks/create/`
- **Method**: `POST`
- **Description**: Creates a new task.
- **Request Body**:
  ```json
  {
    "title": "Task title (Required)",
    "description": "Optional description",
    "due_date": "YYYY-MM-DD",
    "status": "Pending/Completed"
  }
  ```
- **Success Response**: `201 Created`
  ```json
  {
    "message": "Task Created Successfully"
  }
  ```

### 3. Update a Task
- **URL**: `/api/tasks/<int:task_id>/update/`
- **Method**: `PUT` or `PATCH`
- **Description**: Updates an existing task's details or status.
- **Request Body**: (Any field can be included)
  ```json
  {
    "status": "Completed"
  }
  ```
- **Success Response**: `200 OK`
  ```json
  {
    "message": "Task Updated Successfully"
  }
  ```

### 4. Delete a Task
- **URL**: `/api/tasks/<int:task_id>/delete/`
- **Method**: `DELETE`
- **Description**: Permanently removes a task.
- **Success Response**: `200 OK`
  ```json
  {
    "message": "Task Deleted Successfully"
  }
  ```

## Authentication & Security
- **CSRF Protection**: All POST, PUT, and DELETE requests require a CSRF token in the `X-CSRFToken` header.
