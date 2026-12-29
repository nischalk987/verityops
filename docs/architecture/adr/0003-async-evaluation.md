# ADR-0003: Persist traces before asynchronous evaluation

- **Status:** Accepted
- **Date:** 2026-12-29
- **Owners:** VERITYOPS maintainers

## Context

Model inference and external provider calls have variable latency and can fail independently. Blocking ingestion on inference would couple customer application latency and availability to evaluator availability.

## Decision

The ingestion API validates and durably writes the trace and evaluation-job state, then acknowledges acceptance. Evaluation runs asynchronously through Redis/Celery workers. A pending-job dispatcher/reconciler is required so a queue publication failure after database commit does not strand accepted work. Workers are idempotent, use bounded retries, and persist partial/failed evaluator states.

## Alternatives considered

- **Synchronous evaluation in the ingestion request:** rejected due to variable latency and provider failure coupling.
- **Queue-only acceptance before durable trace persistence:** rejected because a queue acknowledgement alone is not the durable system of record.

## Consequences

Users observe pending/processing/completed/partial/failed states. The implementation must address outbox/reconciliation, leases, duplicate delivery, and retry policy.

## Security and privacy impact

Queue messages should carry identifiers or minimal references, not duplicate raw prompts. Worker credentials are least-privilege. Logs must not contain raw customer content by default.

## Validation

Integration tests simulate database, queue, worker, timeout, retry, crash, and duplicate-delivery scenarios.
