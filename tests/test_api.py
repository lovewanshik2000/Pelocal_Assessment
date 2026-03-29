import pytest
import json
from django.test import Client
from django.db import connection

@pytest.fixture
def client():
    return Client()

@pytest.mark.django_db
@pytest.fixture(autouse=True)
def setup_db():
    """Ensure the tasks table exists for tests."""
    with connection.cursor() as cursor:
        cursor.execute("DELETE FROM tasks")
    yield

@pytest.mark.django_db
def test_create_task_api(client):
    payload = {
        "title": "Test Task",
        "description": "This is a test task",
        "due_date": "2026-12-31",
        "status": "Pending"
    }
    response = client.post(
        '/api/tasks/create/',
        data=json.dumps(payload),
        content_type='application/json'
    )
    assert response.status_code == 201
    assert response.json()["message"] == "Task Created Successfully"

@pytest.mark.django_db
def test_get_tasks_api(client):
    # First create a task
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO tasks (title, description, due_date, status) VALUES (%s, %s, %s, %s)",
            ["Fetch Me", "Desc", "2026-01-01", "Pending"]
        )
    
    response = client.get('/api/tasks/')
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert data[0]["title"] == "Fetch Me"

@pytest.mark.django_db
def test_update_task_api(client):
    # Create a task to update
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO tasks (title, description, due_date, status) VALUES (%s, %s, %s, %s)",
            ["Update Me", "Old Desc", "2026-01-01", "Pending"]
        )
        task_id = cursor.lastrowid

    payload = {
        "status": "Completed",
        "description": "New Desc"
    }
    response = client.put(
        f'/api/tasks/{task_id}/update/',
        data=json.dumps(payload),
        content_type='application/json'
    )
    assert response.status_code == 200
    assert response.json()["message"] == "Task Updated Successfully"

    # Verify update
    with connection.cursor() as cursor:
        cursor.execute("SELECT status, description FROM tasks WHERE id = %s", [task_id])
        row = cursor.fetchone()
        assert row[0] == "Completed"
        assert row[1] == "New Desc"

@pytest.mark.django_db
def test_delete_task_api(client):
    # Create a task to delete
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO tasks (title, description, due_date, status) VALUES (%s, %s, %s, %s)",
            ["Delete Me", "Desc", "2026-01-01", "Pending"]
        )
        task_id = cursor.lastrowid

    response = client.delete(f'/api/tasks/{task_id}/delete/')
    assert response.status_code == 200
    assert response.json()["message"] == "Task Deleted Successfully"

    # Verify deletion
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM tasks WHERE id = %s", [task_id])
        assert cursor.fetchone() is None
