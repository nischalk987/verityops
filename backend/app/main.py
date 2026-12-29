"""FastAPI application factory and health endpoint."""

from fastapi import FastAPI

from app.core.config import get_settings


def create_app() -> FastAPI:
    """Create the API application."""
    settings = get_settings()
    application = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        openapi_url=f"{settings.api_v1_prefix}/openapi.json",
        docs_url=f"{settings.api_v1_prefix}/docs",
        redoc_url=None,
    )

    @application.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        """Return process health without exposing dependency details."""
        return {"status": "ok"}

    return application


app = create_app()
