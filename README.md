# To-Do Project (Django + Raw SQL + REST API)

A modern To-Do list application built with Django, using raw SQL for database operations (no ORM) and a fully integrated REST API with client-side rendering.

## Features
- **Raw SQL Database Layer**: All CRUD operations are performed using manually written SQL queries in `tasks/db.py`.
- **RESTful API**: Full CRUD support via JSON-based endpoints.
- **Modern UI**: Polished, responsive interface using client-side JavaScript (`fetch`) and Google Fonts.
- **Automated Testing**: Comprehensive test suite using `pytest`.

## Requirements
- Python 3.8+
- Django 4.2+
- pytest & pytest-django

## Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone https://github.com/lovewanshik2000/Pelocal_Assessment.git
   cd Pelocal_Assessment/todo_project
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv env
   source env/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install django pytest pytest-django
   ```

4. **Initialize the database**:
   (The `db.sqlite3` file is included in the project for assessment purposes. If you need to recreate it, ensure the `tasks` table exists.)

5. **Run the development server**:
   ```bash
   python manage.py runserver
   ```
   Access the application at `http://127.0.0.1:8000/`.

## Running Tests
To run the automated test suite:
```bash
export DJANGO_SETTINGS_MODULE=todo_project.settings
pytest tests/test_api.py
```

## API Usage

### Endpoints
- `GET /api/tasks/`: Retrieve all tasks.
- `POST /api/tasks/create/`: Create a new task.
- `PUT /api/tasks/<id>/update/`: Update an existing task.
- `DELETE /api/tasks/<id>/delete/`: Delete a task.

Detailed API documentation can be found in `docs/api_documentation.md`.

## Project Structure
- `tasks/db.py`: Centralized raw SQL query functions.
- `tasks/views.py`: API and template views.
- `templates/`: HTML templates with JavaScript-based API integration.
- `tests/`: Pytest suite for API verification.
