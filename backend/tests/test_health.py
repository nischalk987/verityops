"""Smoke tests for liveness and readiness routes."""

from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def test_health_route() -> None:
    client = TestClient(create_app(Settings(app_env="test")))
    response = client.get("/api/v1/health/live")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
