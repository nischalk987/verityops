"""Health and readiness routes."""

from typing import Annotated

from app.api.dependencies import ReadinessProbe

from fastapi import APIRouter, Depends, HTTPException, Request, status

from app.api.dependencies import get_readiness_checks

router = APIRouter(tags=["health"])


@router.get("/health/live", summary="Process liveness")
def liveness() -> dict[str, str]:
    """Indicate that the API process can serve requests."""
    return {"status": "ok"}


@router.get("/health/ready", summary="Dependency readiness")
async def readiness(
    request: Request,
    checks: Annotated[dict[str, ReadinessProbe], Depends(get_readiness_checks)],
) -> dict[str, object]:
    """Run registered dependency probes; no probes means explicitly not-ready."""
    results: dict[str, bool] = {}
    for name, probe in checks.items():
        try:
            result = probe()
            if hasattr(result, "__await__"):
                result = await result
            results[name] = result is True
        except Exception:
            results[name] = False

    ready = bool(results) and all(results.values())
    payload: dict[str, object] = {
        "status": "ok" if ready else "not_ready",
        "checks": results,
    }
    if not ready:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail={
                "code": "NOT_READY",
                "message": "Required dependencies are not ready.",
            },
        )
    return payload
