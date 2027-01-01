"""FastAPI application factory and API conventions."""

import logging
import time
from contextlib import asynccontextmanager
from uuid import UUID, uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.middleware.trustedhost import TrustedHostMiddleware

from app.api.v1.router import api_router
from app.core.config import Settings, get_settings
from app.core.request_context import request_id_context

logger = logging.getLogger("verityops.api")


def create_app(
    settings: Settings | None = None,
    *,
    readiness_checks: dict[str, object] | None = None,
) -> FastAPI:
    """Create an isolated application, allowing dependency checks to be injected."""
    runtime_settings = settings or get_settings()

    @asynccontextmanager
    async def lifespan(application: FastAPI):
        application.state.started_at = time.time()
        logger.info("VERITYOPS API starting")
        yield
        logger.info("VERITYOPS API shutting down")

    application = FastAPI(
        title=runtime_settings.app_name,
        description="AI reliability, evaluation, observability and security API.",
        version="0.1.0",
        openapi_url=f"{runtime_settings.api_v1_prefix}/openapi.json",
        docs_url=f"{runtime_settings.api_v1_prefix}/docs",
        redoc_url=None,
        lifespan=lifespan,
        contact={"name": "VERITYOPS engineering"},
        license_info={"name": "Proprietary"},
    )
    application.state.settings = runtime_settings
    application.state.readiness_checks = readiness_checks or {}

    application.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=runtime_settings.trusted_hosts,
    )
    application.add_middleware(
        CORSMiddleware,
        allow_origins=runtime_settings.cors_origins,
        allow_credentials=runtime_settings.cors_allow_credentials,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
        allow_headers=["Authorization", "Content-Type", "X-Request-ID"],
        expose_headers=["X-Request-ID"],
    )

    @application.middleware("http")
    async def request_context(request: Request, call_next):
        supplied_id = request.headers.get("X-Request-ID", "")
        try:
            request_id = str(UUID(supplied_id)) if supplied_id else str(uuid4())
        except ValueError:
            request_id = str(uuid4())

        token = request_id_context.set(request_id)
        request.state.request_id = request_id
        try:
            content_length = int(request.headers.get("content-length", "0") or 0)
            if content_length > runtime_settings.max_request_body_bytes:
                response = JSONResponse(
                    status_code=413,
                    content={
                        "error": {
                            "code": "PAYLOAD_TOO_LARGE",
                            "message": "Request body exceeds the configured size limit.",
                        },
                        "request_id": request_id,
                    },
                )
            else:
                response = await call_next(request)
            response.headers["X-Request-ID"] = request_id
            return response
        finally:
            request_id_context.reset(token)

    def error_response(
        request: Request,
        *,
        status_code: int,
        code: str,
        message: str,
        details: dict[str, object] | None = None,
    ) -> JSONResponse:
        request_id = getattr(request.state, "request_id", "-")
        return JSONResponse(
            status_code=status_code,
            content={
                "error": {"code": code, "message": message, "details": details},
                "request_id": request_id,
            },
            headers={"X-Request-ID": request_id},
        )

    @application.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        detail: dict[str, object] = exc.detail if isinstance(exc.detail, dict) else {}
        return error_response(
            request,
            status_code=exc.status_code,
            code=str(detail.get("code", "HTTP_ERROR")),
            message=str(detail.get("message", "Request could not be completed.")),
        )

    @application.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        issues = [
            {
                "location": list(error.get("loc", ())),
                "message": error.get("msg", "Invalid value"),
            }
            for error in exc.errors()
        ]
        return error_response(
            request,
            status_code=422,
            code="VALIDATION_ERROR",
            message="Request validation failed.",
            details={"issues": issues},
        )

    @application.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception):
        request_id = getattr(request.state, "request_id", "-")
        logger.exception("Unhandled API exception request_id=%s", request_id)
        return error_response(
            request,
            status_code=500,
            code="INTERNAL_ERROR",
            message="An unexpected error occurred.",
        )

    application.include_router(api_router, prefix=runtime_settings.api_v1_prefix)

    return application


app = create_app()
