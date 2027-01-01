"""Register ORM models with metadata."""

from app.models.entities import (
    ApiKey,
    AuditEvent,
    EvaluationRun,
    Finding,
    Organization,
    Project,
    Trace,
)

__all__ = [
    "ApiKey",
    "AuditEvent",
    "EvaluationRun",
    "Finding",
    "Organization",
    "Project",
    "Trace",
]
