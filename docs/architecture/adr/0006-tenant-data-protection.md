# ADR-0006: Enforce tenant isolation and minimise customer data

- **Status:** Accepted
- **Date:** 2026-12-29
- **Owners:** VERITYOPS maintainers

## Context

The platform can store customer prompts, responses, retrieved context, evaluation evidence, and personal or confidential information. Cross-tenant access or unnecessary retention would be high-impact failures.

## Decision

Resolve tenant scope from authenticated project credentials/session claims, never from user-supplied tenant identifiers alone. Apply object-level authorisation to every access path. Store only configured fields, support redaction before persistence/provider egress, define configurable retention and deletion, and audit privileged access and policy changes. Synthetic/public/authorised data is used during development.

## Alternatives considered

- **Trust tenant_id supplied by caller:** rejected as an insecure direct-object-reference pattern.
- **Store all payload fields for debugging:** rejected because it conflicts with data minimisation.

## Consequences

Tenant scope must be part of repository/service APIs and test fixtures. Retention/deletion semantics must include primary data and documented backup/log limitations.

## Security and privacy impact

This decision defines required controls, not a claim that they are already implemented or independently verified. A threat model and adversarial tests remain required.

## Validation

Cross-tenant read/write denial tests, key revocation tests, redaction checks, deletion/retention tests, and security review.
