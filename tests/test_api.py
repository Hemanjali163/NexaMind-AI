
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


# Test 1: Home endpoint
def test_home():
    response = client.get("/")
    assert response.status_code == 200


# Test 2: Invalid login
def test_invalid_login():
    response = client.post(
        "/login",
        json={
            "username": "nonexistent_test_user",
            "password": "InvalidPassword123!"
        }
    )
    assert response.status_code in (400, 401, 404)


# Test 3: Unauthorized profile access
def test_unauthorized_profile():
    response = client.get("/me")
    assert response.status_code == 401


# Test 4: Unauthorized chat access
def test_unauthorized_chat():
    response = client.post(
        "/chat",
        json={"question": "What is the leave policy?"}
    )
    assert response.status_code == 401


# Test 5: Unauthorized admin dashboard
def test_unauthorized_admin():
    response = client.get("/admin/dashboard")
    assert response.status_code == 401


# Test 6: Unauthorized document upload
def test_unauthorized_upload():
    response = client.post(
        "/admin/upload",
        files={
            "file": (
                "test.txt",
                b"Sample test document",
                "text/plain"
            )
        }
    )
    assert response.status_code == 401
