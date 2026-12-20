from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_list_tasks_returns_list():
    response = client.get("/api/v1/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_task_validates_title():
    response = client.post("/api/v1/tasks", json={"title": ""})
    assert response.status_code == 422

def test_create_task_success():
    response = client.post("/api/v1/tasks", json={"title": "Write API tests"})
    assert response.status_code == 201
    assert response.json()["title"] == "Write API tests"
