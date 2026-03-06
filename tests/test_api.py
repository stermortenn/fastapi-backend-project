import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_create_project():
    response = client.post("/projects/", json={"name": "Test Project"})
    assert response.status_code == 200
    assert response.json()["name"] == "Test Project"


def test_get_projects():
    response = client.get("/projects/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_task():
    project = client.post("/projects/", json={"name": "Task Project"})
    project_id = project.json()["id"]

    response = client.post("/tasks/", json={
        "title": "Test Task",
        "project_id": project_id
    })

    assert response.status_code == 200
    assert response.json()["title"] == "Test Task"