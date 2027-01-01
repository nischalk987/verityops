"""Tests for API conventions and application lifecycle."""

from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def make_settings(**overrides) -> Settings:
    return Settings(app_env="test", **overrides)


def test_liveness_is_process_health() -> None:
    client = TestClient(create_app(make_settings()))
    response = client.get("/api/v1/health/live")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["x-request-id"]


def test_readiness_is_not_ready_without_dependency_probes() -> None:
    client = TestClient(create_app(make_settings()))
    response = client.get("/api/v1/health/ready")
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "NOT_READY"


def test_readiness_uses_injected_dependency_probes() -> None:
    client = TestClient(
        create_app(
            make_settings(),
            readiness_checks={"database": lambda: True, "redis": lambda: True},
        )
    )
    response = client.get("/api/v1/health/ready")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "checks": {"database": True, "redis": True},
    }


def test_invalid_request_id_is_replaced_and_returned() -> None:
    client = TestClient(create_app(make_settings()))
    response = client.get("/api/v1/health/live", headers={"X-Request-ID": "not-a-uuid"})
    assert response.status_code == 200
    assert response.headers["x-request-id"] != "not-a-uuid"


def test_unhandled_exception_is_sanitized_and_correlated() -> None:
    app = create_app(make_settings())

    @app.get("/api/v1/test-error")
    def fail():
        raise RuntimeError("sensitive internal database detail")

    client = TestClient(app, raise_server_exceptions=False)
    response = client.get("/api/v1/test-error")
    assert response.status_code == 500
    assert "sensitive internal" not in response.text
    assert response.json()["error"]["code"] == "INTERNAL_ERROR"
    assert response.json()["request_id"] == response.headers["x-request-id"]


def test_validation_errors_use_standard_envelope() -> None:
    app = create_app(make_settings())

    @app.get("/api/v1/test-validation")
    def validation(value: int):
        return {"value": value}

    response = TestClient(app).get("/api/v1/test-validation", params={"value": "bad"})
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"


def test_oversized_content_length_is_rejected() -> None:
    client = TestClient(create_app(make_settings(max_request_body_bytes=1024)))
    response = client.post(
        "/api/v1/health/live",
        content="x" * 1025,
        headers={"content-type": "text/plain"},
    )
    assert response.status_code == 413
    assert response.json()["error"]["code"] == "PAYLOAD_TOO_LARGE"


def test_openapi_contains_versioned_metadata_and_routes() -> None:
    client = TestClient(create_app(make_settings()))
    response = client.get("/api/v1/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    assert schema["info"]["title"] == "VERITYOPS"
    assert schema["info"]["version"] == "0.1.0"
    assert "/api/v1/health/live" in schema["paths"]
    assert "/api/v1/health/ready" in schema["paths"]
