# Architecture Risk Register

This register captures current design risks. Likelihood and impact are qualitative planning estimates, not measured risk scores. Revisit during implementation and after incidents or material architecture changes.

| ID | Risk | Likelihood | Impact | Mitigation / evidence required | Owner / status |
|---|---|---|---|---|---|
| R-01 | Cross-tenant data exposure through an unscoped query or object ID | Medium | Critical | Tenant scope in service/repository contracts; negative integration tests for every resource; security review | Backend / Open |
| R-02 | Sensitive prompt/context persisted or sent to external provider without intended permission | Medium | High | Field allowlists, redaction, provider egress opt-in, data-use disclosure, audit configuration | Backend/Security / Open |
| R-03 | Accepted trace is never evaluated after queue outage | Medium | High | Durable job row, dispatcher/reconciliation, queue-age monitoring, recovery tests | Backend / Open |
| R-04 | Duplicate delivery creates duplicate findings | Medium | Medium | Stable idempotency key, unique constraints, idempotent worker state machine | Backend / Open |
| R-05 | Evaluator false positives are treated as definitive failures | High | High | Evidence and limitations in findings, human review, held-out evaluation, calibrated thresholds | ML/Product / Open |
| R-06 | Provider outage/cost/terms changes disrupt evaluation | Medium | Medium | Optional adapters, quotas, timeout, circuit-breaker policy, local/rule fallback | Integration / Open |
| R-07 | Prompt injection in captured text influences evaluator or tools | Medium | High | Treat captured text as data, isolate instructions, avoid tool authority from trace content, adversarial tests | ML/Security / Open |
| R-08 | Retention/deletion does not propagate to backups, logs, exports, or artifacts | Medium | High | Data inventory, retention policy, deletion workflow, backup expiry documentation and tests | Backend / Open |
| R-09 | Model or dataset changes cause silent quality regression | Medium | High | Versioned datasets/models/configs, held-out regression suite, release gates | ML/Testing / Open |
| R-10 | Monolith API and worker contend for CPU/GPU/memory | Medium | Medium | Separate processes and resource budgets; benchmark; scale workers independently | Platform / Open |
| R-11 | Operational targets are asserted without evidence | Medium | Medium | Label targets provisional; load, recovery and availability measurements before SLOs | Platform / Open |
| R-12 | Raw trace content leaks through logs, exception traces, or support tooling | Medium | High | Structured metadata-only logs by default, redaction, restricted access, tests | Backend/Security / Open |

## Assumptions

- Initial integrations are explicit SDK/API integrations with authorised applications.
- The MVP workload is small enough for a modular monolith and managed or single-instance infrastructure.
- PostgreSQL is the durable system of record; Redis is for dispatch/coordination only.
- Local/specialised models and deterministic checks are preferred where practical; external providers remain opt-in.
- No availability, accuracy, security, or compliance claim is made before evidence exists.
