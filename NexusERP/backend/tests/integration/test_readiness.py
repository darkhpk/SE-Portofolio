from fastapi.testclient import TestClient

from app.api.v1 import health
from app.main import create_app


async def healthy_dependency():
    return True


async def unhealthy_dependency():
    return False


async def failing_dependency():
    raise ConnectionError("Simulated connection failure")


def test_all_dependencies_healthy(monkeypatch):
    monkeypatch.setattr(health, "check_database_connection", healthy_dependency)

    monkeypatch.setattr(health, "check_redis_connection", healthy_dependency)

    with TestClient(create_app()) as client:
        response = client.get("/api/v1/health/ready")

    assert response.status_code == 200
    assert response.json()["status"] == "ready"


def test_database_unavailable(monkeypatch):
    monkeypatch.setattr(health, "check_database_connection", failing_dependency)

    monkeypatch.setattr(health, "check_redis_connection", healthy_dependency)

    with TestClient(create_app()) as client:
        response = client.get("/api/v1/health/ready")

    assert response.status_code == 503

    data = response.json()

    assert data["status"] == "not_ready"

    assert data["dependencies"]["database"]["status"] == "unavailable"


def test_redis_unavailable(monkeypatch):
    monkeypatch.setattr(health, "check_database_connection", healthy_dependency)

    monkeypatch.setattr(health, "check_redis_connection", unhealthy_dependency)

    with TestClient(create_app()) as client:
        response = client.get("/api/v1/health/ready")

    assert response.status_code == 503
    assert response.json()["dependencies"]["redis"]["status"] == "unavailable"


def test_liveness_independent_of_dependencies(monkeypatch):
    monkeypatch.setattr(health, "check_database_connection", failing_dependency)

    monkeypatch.setattr(health, "check_redis_connection", failing_dependency)

    with TestClient(create_app()) as client:
        response = client.get("/api/v1/health")

    assert response.status_code == 200
