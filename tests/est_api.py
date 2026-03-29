import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_get_tasks(client):
    response = client.get("/api/tasks/")
    assert response.status_code == 200


@pytest.mark.django_db
def test_create_task(client):
    data = {
        "title": "Test",
        "description": "Testing",
        "due_date": "2025-03-25",
        "status": "Pending"
    }

    response = client.post(
        "/api/tasks/add/",
        data,
        content_type="application/json"
    )

    assert response.status_code == 200
    
    
