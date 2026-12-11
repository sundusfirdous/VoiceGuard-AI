
from fastapi.testclient import TestClient
from app.main import app

# Create a test client
client = TestClient(app)


def test_home_endpoint():

    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Welcome to VoiceGuard AI"
    assert data["status"] == "Running"


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"


def test_invalid_endpoint():

    response = client.get("/invalid")

    assert response.status_code == 404

