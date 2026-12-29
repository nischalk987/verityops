"""Validated application configuration."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_prefix="VERITYOPS_",
        
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "VERITYOPS"
    app_env: str = "development"
    log_level: str = "INFO"
    api_v1_prefix: str = "/api/v1"
    database_url: str = Field(
        default="postgresql+psycopg://verityops:verityops@localhost:5432/verityops"
    )
    redis_url: str = "redis://localhost:6379/0"
    enable_external_providers: bool = False
    enable_redaction: bool = True
    trace_retention_days: int = Field(default=30, ge=1, le=3650)


@lru_cache
def get_settings() -> Settings:
    """Return cached validated settings."""
    return Settings()
