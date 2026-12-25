"""Test cases for the FastAPI task management application."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_task() -> None:
    """Verify that a new task can be created successfully."""
    response = client.post(
        "/tasks",
        json={"title": "Learn Python typing"},
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learn Python typing"
    assert response.json()["completed"] is False


def test_create_task_with_empty_title() -> None:
    """Verify that creating a task with an empty title is rejected."""
    response = client.post(
        "/tasks",
        json={"title": ""},
    )

    assert response.status_code == 422


def test_get_tasks() -> None:
    """Verify that the API returns a list of tasks."""
    response = client.get("/tasks")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 2
