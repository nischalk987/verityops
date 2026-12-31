"""Validated application configuration."""

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=("backend/.env", ".env", "../.env"),
        env_prefix="VERITYOPS_",
        env_file_encoding="utf-8",
        extra="ignore",
        validate_default=True,
    )

    app_name: str = "VERITYOPS"
    app_env: Literal["development", "test", "production"] = "development"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    api_v1_prefix: str = "/api/v1"
    database_url: str = (
        "postgresql+psycopg://verityops:verityops@localhost:5432/verityops"
    )
    redis_url: str = "redis://localhost:6379/0"
    enable_external_providers: bool = False
    enable_redaction: bool = True
    trace_retention_days: int = Field(default=30, ge=1, le=3650)
    api_key_pepper: SecretStr | None = None
    secret_key: SecretStr | None = None
    cors_origins: list[str] = Field(default_factory=list)
    cors_allow_credentials: bool = False
    trusted_hosts: list[str] = Field(
        default_factory=lambda: ["localhost", "127.0.0.1", "testserver"]
    )
    max_request_body_bytes: int = Field(default=1_048_576, ge=1_024, le=10_485_760)

    @field_validator("api_v1_prefix")
    @classmethod
    def validate_api_prefix(cls, value: str) -> str:
        if not value.startswith("/") or value.endswith("/"):
            raise ValueError(
                "API prefix must start with '/' and must not end with '/'."
            )
        return value

    @field_validator("cors_origins", "trusted_hosts", mode="before")
    @classmethod
    def parse_csv_settings(cls, value):
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

    @model_validator(mode="after")
    def validate_production_secrets(self) -> "Settings":
        """Require explicitly configured application secrets in production."""
        if self.app_env == "production":
            if (
                not self.api_key_pepper
                or not self.api_key_pepper.get_secret_value().strip()
            ):
                raise ValueError("VERITYOPS_API_KEY_PEPPER must be set in production.")
            if not self.secret_key or not self.secret_key.get_secret_value().strip():
                raise ValueError("VERITYOPS_SECRET_KEY must be set in production.")
            if not self.trusted_hosts or "*" in self.trusted_hosts:
                raise ValueError(
                    "VERITYOPS_TRUSTED_HOSTS must be explicitly restricted in production."
                )
        return self


@lru_cache
def get_settings() -> Settings:
    """Return cached validated settings."""
    return Settings()
