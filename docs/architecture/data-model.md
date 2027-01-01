# VERITYOPS relational data model

## ER diagram

```mermaid
erDiagram
 ORGANIZATIONS ||--o{ PROJECTS : owns
 ORGANIZATIONS ||--o{ API_KEYS : issues
 ORGANIZATIONS ||--o{ TRACES : scopes
 ORGANIZATIONS ||--o{ EVALUATION_RUNS : scopes
 ORGANIZATIONS ||--o{ FINDINGS : scopes
 ORGANIZATIONS ||--o{ AUDIT_EVENTS : records
 PROJECTS ||--o{ API_KEYS : authenticates
 PROJECTS ||--o{ TRACES : receives
 PROJECTS ||--o{ EVALUATION_RUNS : evaluates
 PROJECTS ||--o{ FINDINGS : groups
 TRACES ||--o{ EVALUATION_RUNS : evaluated_by
 TRACES ||--o{ FINDINGS : produces
 EVALUATION_RUNS o|--o{ FINDINGS : emits
```

## Schema decisions

| Table | Typed fields | JSONB | Constraints/indexes |
|---|---|---|---|
| organizations | name, slug, status, timestamps | none | globally unique slug |
| projects | organization, name, slug, status | settings | tenant+slug unique; tenant+created index |
| api_keys | tenant/project, prefix, secret hash, expiry/revocation | none | tenant+prefix unique; project+revocation index |
| traces | tenant/project, external ID, status, input/output/reference, timestamps | metadata | tenant+project+external ID unique; tenant+project+created and tenant+status+created indexes |
| evaluation_runs | tenant/project/trace, evaluator/version, status, score and lifecycle | result | tenant+trace+created; tenant+status+created indexes |
| findings | tenant/project/trace/evaluation, category, severity, status, title | evidence | tenant+status+created; tenant+project+severity indexes |
| audit_events | tenant, actor, action, resource, timestamp | details | tenant+created; tenant+resource indexes |

UUID keys and timezone-aware timestamps are used. Status values are strings initially to avoid PostgreSQL enum migration friction; application policies validate allowed values. JSONB is reserved for flexible/versioned settings, metadata, evaluator output, evidence and audit details. Fields used for joins, filters, sorting, authorization and lifecycle remain typed columns.

## Tenant safety

Every tenant-owned row stores organization_id. Queries must filter by the organization derived from authenticated credentials, never a client-supplied tenant ID. Services must verify tenant/project/trace relationships before writes. This initial schema uses ordinary FKs and tenant-scoped unique keys; composite tenant-aware FKs and row-level security remain hardening before exposing tenant write APIs. organization_id by itself is not authorization.

API key material is stored only as a one-way secret_hash plus lookup prefix. Expiry/revocation are timestamps. Audit records should not copy raw prompt/response bodies.

## Query patterns

- Projects: organization_id equality, ordered by created_at descending.
- Traces: organization_id and project_id equality, ordered by created_at descending.
- Findings: organization_id and status equality, ordered by created_at descending.

Indexes target these filters and sort order. Verify with EXPLAIN (ANALYZE, BUFFERS) on representative PostgreSQL data before production; this schema review makes no measured query-plan claim.

## Retention

Delete expired traces in bounded transactions; FK cascades remove evaluations and findings. API keys are revoked/expired rather than silently erased. Audit retention is separate and may require pseudonymization/archival. Backup expiry must honour deletion policies too.

## Migration workflow

See [Alembic guide](../../backend/alembic/README.md). Applied migrations are immutable and production deployments are forward-only. The initial migration builds the schema from an empty database; later migrations must upgrade from the previous supported head.
