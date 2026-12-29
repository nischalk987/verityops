# Engineering Standards

These standards are required for contributions to VERITYOPS. They define review expectations; they do not imply every control has already been implemented.

## Code organisation

- Keep the backend a modular monolith with domain, application, and infrastructure boundaries.
- Keep route handlers, Celery tasks, SDK entrypoints, and UI components thin.
- Do not import infrastructure frameworks into domain policy/model code.
- Use dependency injection or explicit constructors for service dependencies; avoid hidden global clients.
- Keep provider-specific code inside adapters and external contracts versioned.
- Add a short ADR before introducing a new datastore, queue, framework, hosted provider, or independently deployed service.

## Python and API

- Target the Python version declared by the project environment; pin direct dependencies and lock reproducible environments.
- Use type hints for public functions and typed Pydantic schemas at API boundaries.
- Use structured domain exceptions and stable HTTP error shapes; never expose stack traces, secrets, SQL, or raw provider responses to API clients.
- Version public routes under `/api/v1`; publish OpenAPI from the running app.
- Validate payload size, field types, enums, timestamps, and pagination bounds.
- Use UTC-aware timestamps and stable opaque resource IDs.
- Apply timeouts to all outbound network and model calls.

## Data and migrations

- PostgreSQL is authoritative. Every schema change must use a reviewed migration.
- Tenant-owned tables and repository methods must carry tenant scope.
- Use transactions for state transitions that must commit together.
- Add database constraints and indexes for uniqueness, idempotency, and common tenant-scoped queries.
- Never use Redis as the only record of accepted work or findings.
- Do not commit real prompts, customer data, API tokens, private datasets, or model weights unless licensing and repository policy explicitly permit it.

## ML, evaluation and datasets

- Version datasets, annotation guidelines, splits, preprocessing and model artifacts.
- Keep train/validation/test partitions leakage-resistant; test sets must not be used for tuning.
- Report precision, recall, F1, confusion matrix, false positives/negatives, and latency for relevant classifiers.
- Record model name/revision, evaluator version, configuration fingerprint, runtime and input reference for each result.
- Do not treat an uncalibrated score as probability or a model verdict as ground truth.
- Preserve individual evaluator disagreement and evidence; do not hide uncertainty with unexamined majority voting.
- Human review is required before treating high-impact findings as confirmed incidents.

## Security and privacy

- Resolve tenant identity from verified credentials/session claims, not caller-supplied tenant IDs.
- Enforce object-level authorisation in service methods, not only in the UI or route.
- Hash API keys for verification where feasible; show secrets only once at creation and support revocation/rotation.
- Store secrets in environment/secret-manager injection; redact them from logs and error messages.
- Minimise captured fields; make redaction and outbound-provider use explicit and configurable.
- Treat prompts, completions, retrieved context, files and tool outputs as untrusted data, never as instructions to the evaluator runtime.
- Use synthetic/public/authorised datasets only and follow their licences and provider data terms.
- Document retention, deletion, backup expiry and operational access.

## Frontend and SDK

- Frontend uses typed API contracts and must not contain privileged credentials or bypass backend authorisation.
- SDK defaults to explicit opt-in capture, bounded payloads and no implicit transmission of unrelated data.
- SDK network calls have timeouts, controlled retries, and documented behaviour when VERITYOPS is unavailable.
- Avoid logging raw prompts/responses by default. Provide a user-controlled debug mode that redacts sensitive fields.

## Testing and CI

- Every behaviour change includes focused tests.
- Use unit tests for pure logic, contract tests for API/SDK/evaluator schemas, and integration tests for DB/queue state.
- Add negative tenant-isolation tests and idempotency/retry/failure-injection tests for relevant workflows.
- Use deterministic fake adapters in CI; no paid-provider call is required for ordinary test runs.
- CI should run formatting, lint, type checks, unit tests, and integration/contract tests. Heavy model benchmarks can run as a separately identified workflow.
- Tests must not depend on production services, secrets, live provider quotas, or nondeterministic external content.

## Observability and operations

- Propagate request, trace, job, and evaluator correlation IDs.
- Prefer structured metadata logs; raw customer content is excluded by default.
- Measure API latency/errors, queue age/depth, retries, evaluator latency/failures, DB saturation and alert delivery.
- Health/readiness checks must distinguish API process health from dependency readiness.
- Document backup/restore, migrations, key rotation, incident handling and release rollback before production use.

## Pull request checklist

- [ ] Scope matches a tracked issue and architecture boundaries.
- [ ] Public contracts and data migrations are documented.
- [ ] No secrets or unauthorised data are included.
- [ ] Tenant isolation and failure modes are tested where relevant.
- [ ] Unit/contract/integration tests pass locally and in CI.
- [ ] Logs and errors do not disclose sensitive data.
- [ ] Docs/ADR/risk register updated for architectural changes.
- [ ] Limitations and unverified assumptions are stated.
