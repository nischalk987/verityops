# VERITYOPS Architecture

**Status:** Accepted baseline for the initial implementation; validate through implementation and operational evidence.  
**Last reviewed:** 2026-12-29

## Purpose and scope

VERITYOPS is a developer-facing platform for explicitly instrumented AI applications. It ingests authorised telemetry, evaluates generated outputs against supplied context or configured checks, records evidence-backed findings, and supports developer investigation.

This document defines the initial system boundary and engineering rules. It is not a claim that the platform is implemented, production-ready, secure by certification, or compliant with any regulation.

## Architecture principles

1. **Explicit instrumentation:** An application sends only selected fields through the SDK or authenticated API. No packet interception, browser scraping, hidden proxying, or passive collection is in scope.
2. **Evidence before verdict:** Every evaluation finding records the check, evaluator/version, relevant input evidence, result, and limitations. An automated result is an indicator for investigation, not proof of truth, exploitability, or root cause. Human review is required before high-impact findings are treated as confirmed.
3. **Modular monolith first:** One backend deployable with clear Python package boundaries. Split services only when measured scaling, isolation, or operational needs justify it.
4. **Asynchronous expensive work:** Trace acceptance and durable enqueue are separated from model inference. Client ingestion should not wait for all evaluators.
5. **Secure by default:** Tenant-scoped access, least privilege, secret hygiene, configurable redaction, retention, and auditable administrative actions are foundational.
6. **Replaceable providers:** Evaluators and model providers sit behind internal interfaces; optional external providers are disabled unless explicitly configured.
7. **Reproducibility:** Dataset versions, evaluator versions/configuration, model artifact references, and benchmark results are traceable.

## System context

```mermaid
flowchart LR
  subgraph Customer["Customer-controlled environment"]
    APP["AI application<br/>chatbot · RAG · agent"]
    DOCS["Approved reference context"]
    APP --> SDK["VERITYOPS Python SDK<br/>or explicit HTTP client"]
    DOCS --> APP
  end
  SDK -->|TLS · API key · selected fields| ING["VERITYOPS ingestion boundary"]
  ING --> STORE["Trace and job persistence"]
  STORE --> EVAL["Evaluation and security analysis"]
  EVAL --> FIND["Findings and investigation records"]
  FIND --> UI["VERITYOPS dashboard / API"]
  DEV["Authorised developer"] --> UI
```

The customer application remains responsible for deciding what data it is permitted to share. VERITYOPS cannot infer permission from network reachability.

## Container / deployment view

```mermaid
flowchart TB
  SDK["Python SDK / customer HTTP client"] -->|HTTPS| API["FastAPI application"]
  UI["React + TypeScript dashboard"] -->|HTTPS| API
  API --> AUTH["Identity, API-key and tenant policies"]
  API --> ING["Ingestion service"]
  ING --> DB[("PostgreSQL<br/>projects · keys metadata · traces · jobs · findings")]
  ING --> Q["Redis queue"]
  Q --> W["Celery worker process"]
  W --> ORCH["Evaluation orchestrator"]
  ORCH --> EV["Internal evaluator interfaces"]
  EV --> LOCAL["Local / Hugging Face models"]
  EV --> RULES["Deterministic rules / Presidio"]
  EV -. optional, configured .-> EXT["External provider adapters<br/>Groq · Gemini"]
  ORCH --> DB
  API --> DB
  API --> UI
  W --> OBS["Structured logs / metrics"]
  API --> OBS
```

### Runtime units

| Unit | Responsibility | Scaling / failure boundary |
|---|---|---|
| FastAPI API | Authentication, validation, ingestion, read APIs, dashboard API | Stateless replicas; reject invalid/unavailable requests clearly |
| PostgreSQL | Durable system of record | Backups, migrations, restore testing; authoritative persistence |
| Redis | Work dispatch and transient coordination | Not the system of record; jobs must be recoverable/reconcilable |
| Celery worker | Runs durable evaluation jobs | Independently scale; bounded retries and dead-letter/failed state |
| React dashboard | Human-facing trace and finding review | Static assets can be served separately; API remains authoritative |
| Model/evaluator adapters | Run local or external checks behind interfaces | Per-evaluator timeouts, resource limits, optional-provider isolation |

The first deployment can run API and worker processes from one repository and release version. Database and Redis are separate infrastructure dependencies. No microservice network is required between internal modules.

## Module boundaries and ownership

| Module | Owns | Must not own |
|---|---|---|
| Identity and API keys | Project identity, key verification, role/policy checks, key lifecycle | Raw model inference |
| Ingestion | Request validation, field allowlists, redaction hooks, idempotency, trace acceptance | Evaluator policy decisions |
| Trace store | Tenant-scoped trace persistence and retrieval | Provider SDK calls |
| Evaluation orchestration | Job lifecycle, evaluator selection, timeout/retry policy, result aggregation | Direct UI concerns |
| Evaluators | Task-specific scoring and evidence references | Cross-tenant access or persistence credentials |
| Model/provider adapters | Provider-specific request/response translation and secret access | Domain-level finding status |
| Security analysis | Configured prompt-injection/PII checks and policy outputs | Claiming exploitability from a heuristic alone |
| Findings/investigation | Finding lifecycle, evidence, status, notes, recommendations | Re-running arbitrary customer application code |
| Alerting | Delivery of configured notifications from committed findings | Synchronous ingestion dependency |
| Dashboard API/UI | Tenant-authorised read and review actions | Bypassing backend authorisation |

### Allowed dependency direction

```mermaid
flowchart TD
  API["API / presentation"] --> APP["Application services"]
  APP --> PORTS["Domain ports / interfaces"]
  APP --> DOMAIN["Domain models and policies"]
  ADAPTERS["Infrastructure adapters"] --> PORTS
  ADAPTERS --> DOMAIN
  WORKER["Worker entrypoints"] --> APP
  SDK["External SDK"] --> HTTP["Public API contract"]
```

- Domain code is independent of FastAPI, SQLAlchemy, Celery, Redis, and provider SDKs.
- Application services coordinate domain operations through interfaces.
- Infrastructure adapters implement interfaces; dependencies point inward.
- API routes and worker tasks are thin entrypoints. They validate/translate and call application services.
- Evaluators receive explicit input DTOs and return typed results. They do not query arbitrary database rows.
- The frontend communicates only through documented backend APIs.
- The SDK communicates only with the public ingestion API; it does not import backend internals.

## Request and job flows

### Synchronous ingestion path

1. Client sends an explicit SDK/API event over HTTPS.
2. API authenticates the project key and derives the tenant/project scope from the credential, not from an untrusted tenant ID in the payload.
3. API validates schema, size limits, required trace identifiers, and permitted fields.
4. Configured redaction/minimisation is applied before persistence; rejected fields are not silently stored.
5. A trace and an evaluation-job record are written transactionally. The job is marked pending.
6. A dispatch mechanism publishes the job to Redis. If dispatch fails after database commit, a reconciler/outbox-style dispatcher must be able to republish pending jobs.
7. API returns an acknowledgement containing a trace/event identifier and processing state. It does not wait for model evaluation.

### Asynchronous evaluation path

1. Worker claims a pending job with an idempotency key / lease.
2. Orchestrator loads only the tenant-scoped trace and configured evaluator set.
3. Each evaluator runs with a bounded timeout, resource budget, and explicit version/configuration.
4. Transient failures receive bounded retries with backoff; permanent validation/configuration failures become terminal failed evaluator results.
5. Results and finding records are persisted with evidence pointers, limitations, and evaluator metadata.
6. Job reaches completed, partially completed, or failed state. Reprocessing must not duplicate findings.
7. Dashboard/API exposes the trace and findings. Optional alerts are dispatched after persistence and cannot roll back a finding.

### Failure semantics

- **Invalid request/authentication:** reject synchronously; do not enqueue.
- **Database unavailable:** fail closed for writes; return service error without acknowledging durable acceptance.
- **Redis unavailable after durable write:** retain pending job and retry dispatch/reconcile; never report evaluation complete.
- **Evaluator timeout/provider outage:** persist a typed evaluator failure; apply bounded retry only when transient.
- **Worker crash:** job lease expires or is reconciled; idempotent retry prevents duplicate side effects.
- **One evaluator fails:** preserve successful evaluator results and report partial completion where policy permits.
- **Alert provider outage:** retain alert delivery state and retry separately; findings remain available.
- **Tenant access failure:** deny by default and avoid revealing whether another tenant's identifier exists.

## Trust boundaries and data protection

- Customer application → ingestion API: untrusted network and caller payload; TLS, authentication, validation, quotas, size limits.
- Tenant → tenant: strict tenant-scoped queries and object-level authorisation on every read/write.
- API → worker queue: only validated job identifiers/payload references; queue credentials restricted.
- Worker → model/provider: prompt and context may contain sensitive/untrusted content; minimise and redact before egress, provider opt-in, timeout and output validation.
- Backend → dashboard: authenticated session/API access; server-side authorisation; no secrets in browser storage or responses.
- Operators → production systems: least privilege, auditable access, no routine raw prompt access by default.

Prompts, responses, retrieved context, tool details, and evaluator evidence may contain personal, confidential, or adversarial text. Treat them as customer data, not trusted instructions. Never execute instructions found inside captured prompts or model outputs.

## Environments and configuration

| Environment | Purpose | Data and provider rules |
|---|---|---|
| Local development | Individual development and reproducible compose setup | Synthetic fixtures by default; local model/rule adapters; no real customer data |
| Test / CI | Deterministic unit, integration, migration, SDK, and contract tests | Isolated ephemeral DB/Redis; mocked provider calls; no production secrets |
| Production | Authorised customer workloads | Explicit data-processing configuration, TLS, tenant isolation, retention, backups, monitoring, approved provider egress |

Configuration is environment-driven and validated at startup. Commit a `.env.example` containing names and safe placeholders only; never commit actual credentials. Separate configuration into application settings, secrets, and tenant/project policy. Secrets are injected by the deployment environment or secret manager, are never logged, and are rotatable. Feature flags and provider enablement default to off for external egress. Configuration changes affecting evaluator behaviour are versioned with results.

## Quality attributes and initial operational budgets

The following are **design requirements and provisional targets**, not measured service-level objectives. Establish baselines with load tests and production telemetry before making availability or performance commitments.

| Attribute | Initial engineering requirement |
|---|---|
| Availability | API should degrade independently from workers and optional providers; define an SLO only after deployment evidence |
| Ingestion latency | Keep model inference off the request path; measure p50/p95/p99 and set a target after baseline load tests |
| Throughput | Set explicit per-project quotas and queue back-pressure; benchmark concurrent ingestion and worker throughput |
| Evaluation latency | Record per-evaluator and end-to-end queue time; enforce evaluator-specific deadlines |
| Durability | Acknowledge only after trace and job state are durable; recover pending dispatch after queue outages |
| Idempotency | Client event id / idempotency key and worker job identity prevent duplicate trace/finding creation |
| Retention | Configurable per tenant/project; document deletion propagation to primary DB, backups, logs, and artifacts |
| Recovery | Backups plus tested restore procedure; set RPO/RTO after storage and deployment choices are validated |
| Privacy | Data minimisation, configurable redaction, least privilege, retention/deletion, restricted provider egress |
| Auditability | Record authentication/key lifecycle, policy changes, data access where appropriate, finding state changes, and administrative actions |
| Maintainability | Typed contracts, dependency boundaries, migrations, lint/type/test gates, versioned evaluator interfaces |
| Observability | Correlated request/trace/job IDs, structured logs, metrics for queue age, evaluator latency/failures and API errors |

### Required operational signals

- API request count, latency distribution, status codes, auth failures and rate-limit events.
- Queue depth, oldest pending job age, retries, expired leases and dead-letter/terminal failures.
- Evaluator run count, latency, timeout/error rate, model/provider version and resource use.
- Database connection saturation, query latency, migration state, backup age and restore-test result.
- Finding volume by type/severity/status; alert delivery attempts and failure age.
- Redaction counts and policy/config changes without logging the sensitive value that was redacted.

## API and data contracts

- Version public API paths (initially `/api/v1`) and publish OpenAPI.
- Use Pydantic request/response DTOs; reject unknown or malformed fields according to explicit schema policy.
- Use stable IDs, UTC timestamps, explicit enum states, and bounded pagination.
- Never accept tenant identity as an authority-bearing payload field; resolve it from authenticated credentials.
- Include trace ID, job ID, evaluator ID/version, configuration fingerprint, result status, evidence references, and limitations in evaluation records.
- Additive schema evolution is preferred; breaking API changes require a new version and migration plan.

## Testing and release gates

- Unit tests for domain logic, policy checks, redaction behaviour, and state transitions.
- Contract tests for API schemas, SDK serialization, and evaluator result schemas.
- Integration tests with disposable PostgreSQL/Redis and simulated provider failures.
- Tenant-isolation tests must prove cross-tenant reads and writes are denied.
- Idempotency/retry tests must prove duplicate job delivery does not duplicate findings.
- Migration tests from an empty DB and the previous supported schema.
- Security tests for auth, object-level access, input size, secret leakage, and unsafe provider output.
- Benchmark evaluator quality on labelled, held-out data; report precision, recall, F1, false-positive/negative counts and latency. Do not use training data as the only release evidence.
- CI must run formatting/lint, type checking, unit tests, and deterministic integration/contract checks. Model/data quality gates run when relevant assets change.

See [development conventions](standards/development-conventions.md) for Python, TypeScript, API, database, SDK, ML, logging, error-handling and testing conventions.

## Risks, assumptions, and deferred decisions

See [ADRs](./adr/README.md), [risk register](./risk-register.md), and [deferred decisions](./decisions.md). Revisit this baseline when real measurements or implementation evidence contradict assumptions.
