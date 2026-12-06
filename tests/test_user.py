from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_get_existed_user():
    response = client.get("/users/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "Oksana"}

def test_get_second_user():
    response = client.get("/users/2")
    assert response.status_code == 200
    assert response.json()["name"] == "Student"

def test_get_nonexistent_user():
    response = client.get("/users/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

def test_get_all_users():
    response = client.get("/users")
    assert response.status_code == 200
    assert len(response.json()) == 2

def test_invalid_user_id():
    response = client.get("/users/abc")
    assert response.status_code == 422
