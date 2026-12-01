from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import create_app

client = TestClient(create_app())


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()

    assert data["message"] == "Welcome to NexusERP"
    assert data["version"] == settings.app_version


def test_health_endpoint():
    response = client.get("/api/v1/health")  #

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["application"] == settings.app_name
    assert data["version"] == settings.app_version
    assert data["environment"] == settings.app_env
    assert "timestamp" in data


def test_unknown_endpoint():
    response = client.get("/api/v1/unknown")

    assert response.status_code == 404
