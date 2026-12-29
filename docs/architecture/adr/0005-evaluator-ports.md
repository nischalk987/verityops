# ADR-0005: Hide evaluator and provider implementations behind ports

- **Status:** Accepted
- **Date:** 2026-12-29
- **Owners:** VERITYOPS maintainers

## Context

VERITYOPS may combine deterministic checks, specialised Hugging Face models, and optional external model providers. Provider APIs, costs, data terms, and model capabilities can change.

## Decision

Define internal typed evaluator and model-provider interfaces. Implement deterministic, local-model, and external-provider adapters behind those interfaces. External provider integrations (including Groq and Gemini) are opt-in, have explicit data-egress configuration, timeouts, quotas, and secret handling. Persist evaluator name/version/configuration with every result.

## Alternatives considered

- **Hard-code one provider into business logic:** rejected due to lock-in and poor testability.
- **Treat multiple model votes as ground truth:** rejected; disagreements and individual evidence are preserved.

## Consequences

Interfaces must remain narrow and return structured results with status, evidence, limitations, and metadata. Provider-specific code stays in infrastructure adapters.

## Security and privacy impact

Only approved fields may be sent to a provider. Secrets are injected at runtime and never returned to the browser or logged. Provider failure cannot erase prior results.

## Validation

Contract tests against fake adapters, failure/timeout tests, and explicit opt-in tests for outbound calls.
