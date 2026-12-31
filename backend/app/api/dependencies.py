"""Common API dependencies."""

from collections.abc import Awaitable, Callable
from typing import Annotated

from fastapi import Depends, Request

from app.core.config import Settings, get_settings

ReadinessProbe = Callable[[], bool | Awaitable[bool]]


def get_request_settings() -> Settings:
    """Dependency seam for runtime settings overrides in tests."""
    return get_settings()


SettingsDep = Annotated[Settings, Depends(get_request_settings)]


def get_readiness_checks(request: Request) -> dict[str, ReadinessProbe]:
    """Return registered dependency checks without coupling to infrastructure."""
    return request.app.state.readiness_checks
