# ADR-0002: Integrate through explicit SDK or HTTP instrumentation

- **Status:** Accepted
- **Date:** 2026-12-29
- **Owners:** VERITYOPS maintainers

## Context

Trace content can include confidential prompts, outputs, retrieved documents, tool inputs, and personal information. Hidden collection would violate the project's consent and data-minimisation principles.

## Decision

Only instrumented applications may send selected fields through the VERITYOPS SDK or authenticated HTTP API. The customer application owner controls which fields are shared and configures redaction. No silent interception, traffic sniffing, or automatic collection from third-party applications is in scope.

## Alternatives considered

- **Transparent proxy or network interception:** rejected for the initial product because it expands trust and consent risks and can capture unrelated traffic.
- **Explicit SDK/API:** selected because the application can choose the exact trace fields and integration point.

## Consequences

Integrations require code changes and explicit configuration. The SDK must be clear about captured fields, redaction, buffering, and failure behaviour.

## Security and privacy impact

The ingestion boundary validates and minimises data. Customer data is treated as untrusted input. Provider egress is separately configured and disabled by default.

## Validation

SDK tests verify field allowlists, redaction, bounded payloads, authentication handling, and documented failure modes.
