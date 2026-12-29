import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_defaults_are_safe_for_local_development() -> None:
    settings = Settings(_env_file=None)

    assert settings.app_env == "development"
    assert settings.enable_external_providers is False
    assert settings.enable_redaction is True
    assert settings.trace_retention_days == 30


def test_retention_period_must_be_within_bounds() -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, trace_retention_days=0)


def test_production_requires_application_secrets() -> None:
    with pytest.raises(ValidationError, match="VERITYOPS_API_KEY_PEPPER"):
        Settings(_env_file=None, app_env="production")


def test_production_accepts_explicit_secrets() -> None:
    settings = Settings(
        _env_file=None,
        app_env="production",
        api_key_pepper="local-test-pepper",
        secret_key="local-test-secret",
    )

    assert settings.app_env == "production"
