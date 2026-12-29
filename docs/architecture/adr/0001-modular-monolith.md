# ADR-0001: Start with a modular monolith

- **Status:** Accepted
- **Date:** 2026-12-29
- **Owners:** VERITYOPS maintainers

## Context

VERITYOPS begins as a small product engineering effort. It needs clear boundaries across ingestion, evaluation, model adapters, security analysis, findings, and dashboard APIs, without the operational overhead of a distributed system before workload is known.

## Decision

Implement the backend as one deployable Python application with explicit domain, application, and infrastructure packages. Run API and worker entrypoints as separate processes from the same codebase/release. Keep PostgreSQL and Redis as infrastructure dependencies. Do not introduce independently deployed microservices in the MVP.

## Alternatives considered

- **Microservices from day one:** stronger process isolation but adds deployment, networking, observability, and consistency overhead before scale is measured.
- **Unstructured single application:** initially simple but allows accidental coupling and makes later extraction difficult.

## Consequences

Package boundaries and dependency direction are enforced in review and tests. API and worker processes can scale independently. Service extraction remains possible if profiling, availability, security isolation, or team ownership justifies the cost.

## Security and privacy impact

Fewer network boundaries reduce configuration surface, but logical tenant and module boundaries still require enforcement. A modular monolith is not itself a security boundary.

## Validation

Track module coupling, deployment complexity, worker/API resource contention, and production bottlenecks. Reconsider when measured needs justify extraction.
