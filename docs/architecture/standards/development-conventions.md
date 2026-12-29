# Development conventions

This file is a compact contributor reference. The architecture baseline and ADRs in this directory remain authoritative for system boundaries and trust assumptions.

## Python

- Python 3.11+; virtual environment per checkout.
- Ruff formats and lints; mypy checks application typing; pytest runs backend tests.
- Names: modules/functions/variables `snake_case`, classes `PascalCase`, constants `UPPER_SNAKE_CASE`.
- Imports: standard library, third party, then local packages; no star imports.
- Domain/application layers remain independent of FastAPI, Celery, SQLAlchemy and provider SDKs.
- Raise typed domain/application errors; translate them to stable HTTP responses at the API boundary. Never return raw exception strings or stack traces.
- Use module-scoped structured logging. Never log credentials, tokens, prompts, completions, retrieved documents or PII by default.

## TypeScript

- Strict TypeScript, ESLint flat config, Vite and Vitest.
- Components/types use `PascalCase`; variables/functions use `camelCase`; hooks begin with `use`.
- Do not put service credentials in `VITE_*` variables; browser variables are public.
- Frontend permissions are presentation only; backend services enforce authorisation.

## Database

- Schema changes require Alembic migrations with reversible operations where feasible.
- Migration names describe the change; never edit an already released migration.
- Every tenant-owned repository query requires an explicit tenant scope.
- Use UTC-aware timestamps, stable identifiers, constraints for uniqueness/idempotency, and bounded pagination.

## API and SDK

- Public endpoints live under `/api/v1`; Pydantic schemas define request/response contracts.
- Validate request size and field shape before persistence.
- SDK captures only fields explicitly supplied by its caller; no implicit framework hooks or network interception.
- SDK retries are bounded and limited to safe/idempotent requests; all network calls have timeouts.

## ML and data

- Dataset sources, licences, annotation guidelines, preprocessing and split versions must be documented.
- No private/unauthorised customer data in datasets or fixtures.
- Do not tune on test sets. Report precision/recall/F1, confusion matrix, false positives/negatives and latency.
- Version and record model/evaluator revisions and configuration with results.

## Tests

- Unit tests for deterministic logic; contract tests for API/SDK/evaluator schemas; integration tests for database and queue boundaries.
- Add negative tests for tenant isolation, auth, redaction and secret leakage where relevant.
- Tests must use synthetic fixtures and deterministic fake provider adapters; no paid or live provider dependency in CI.
