"""Relational schema contract tests without PostgreSQL."""

from sqlalchemy import UniqueConstraint

from app.db.base import Base
from app.models import ApiKey, AuditEvent, EvaluationRun, Finding, Organization, Project, Trace


def test_all_entities_registered() -> None:
    assert set(Base.metadata.tables) == {
        "organizations",
        "projects",
        "api_keys",
        "traces",
        "evaluation_runs",
        "findings",
        "audit_events",
    }


def test_tenant_rows_have_explicit_scope() -> None:
    for table in ("projects", "api_keys", "traces", "evaluation_runs", "findings", "audit_events"):
        assert "organization_id" in Base.metadata.tables[table].c


def test_unique_scopes_are_tenant_aware() -> None:
    cases = (
        (Project, ("organization_id", "slug")),
        (Trace, ("organization_id", "project_id", "external_id")),
        (ApiKey, ("organization_id", "key_prefix")),
    )
    for model, expected in cases:
        constraints = [
            item for item in model.__table__.constraints if isinstance(item, UniqueConstraint)
        ]
        assert any(tuple(col.name for col in item.columns) == expected for item in constraints)


def test_api_secrets_are_hash_only() -> None:
    assert "secret_hash" in ApiKey.__table__.c and "secret" not in ApiKey.__table__.c


def test_flexible_payload_and_typed_columns() -> None:
    assert "metadata" in Trace.__table__.c and "input_text" in Trace.__table__.c
    assert "evidence" in Finding.__table__.c and "status" in Finding.__table__.c


def test_audit_is_tenant_scoped() -> None:
    assert "organization_id" in AuditEvent.__table__.c and "action" in AuditEvent.__table__.c


def test_model_types_import() -> None:
    assert Organization and EvaluationRun and Finding and Trace
