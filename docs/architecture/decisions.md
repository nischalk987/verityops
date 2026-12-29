# Deferred Architecture Decisions

These are deliberately unresolved. Select an option only when a concrete requirement, measurement, or implementation prerequisite exists; record the choice in a new ADR.

| Topic | Options to evaluate | Decision trigger / required evidence |
|---|---|---|
| Database access layer | SQLAlchemy, SQLModel, psycopg-based repositories | Prototype migrations, async support, query/test ergonomics |
| API/worker concurrency | Sync vs async FastAPI; Celery pool/execution mode | I/O profile and CPU/GPU-bound evaluator benchmarks |
| Durable queue handoff | Transactional outbox, DB polling dispatcher, queue publication with reconciliation | Failure-injection tests and operational complexity |
| Authentication/session model | Project API keys, human user OIDC/session, RBAC granularity | First dashboard auth and tenant onboarding implementation |
| Tenant enforcement | Application-level scoped repositories; PostgreSQL row-level security as additional defence | Threat model and integration testability |
| Deployment target | Compose/VM, managed container platform, Kubernetes later | Operational capacity, expected workload, budget and recovery needs |
| Model serving | In-process CPU, separate local inference process, GPU service | Latency, memory, throughput, and isolation benchmarks |
| Vector retrieval | pgvector vs external vector store vs no vector store in MVP | Measured retrieval use case and retrieval evaluation |
| Alert delivery | Email/webhook/Slack adapter | User requirement, retry/idempotency and secret model |
| Observability vendor | OpenTelemetry plus selected metrics/log backend | Deployment constraints, retention and cost |
| Availability and recovery objectives | SLO, RPO, RTO values | Load testing, hosting architecture, backup/restore exercises |
| Data deletion across backups | Per-record tombstones, backup expiry, cryptographic erasure where feasible | Legal/product policy and backup implementation |

## Assumptions to verify

- Project API keys can be scoped and rotated without interrupting all tenants.
- PostgreSQL transaction boundaries can support durable trace/job creation.
- Queue reconciliation can recover pending work without duplicate findings.
- Evaluation output schemas can remain provider-independent while preserving provider-specific metadata.
