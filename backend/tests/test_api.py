
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "SATISFY ASSET FORGE"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"ok": True}


def test_system_status():
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    assert response.json()["api"] == "online"
