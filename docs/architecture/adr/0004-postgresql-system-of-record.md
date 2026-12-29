# ADR-0004: Use PostgreSQL as the durable system of record

- **Status:** Accepted
- **Date:** 2026-12-29
- **Owners:** VERITYOPS maintainers

## Context

Projects, credentials metadata, traces, evaluation jobs, findings, and audit events need transactional consistency, queryability, tenant-scoped access, and migrations. Optional semantic retrieval may later benefit from vectors.

## Decision

Use PostgreSQL as the authoritative store for application and evaluation state. Use migrations for schema evolution. pgvector may be enabled for specific embedding-backed use cases, but embeddings are not required for the first trace/evaluation workflow. Redis is a queue/cache dependency, never the source of truth.

## Alternatives considered

- **Document database:** possible, but relational integrity and transactional workflows are central to initial entities.
- **Redis as primary storage:** rejected because queue/cache availability and durability semantics are unsuitable as the authoritative record.

## Consequences

Define indexes and tenant scoping deliberately; use migrations and tested backup/restore. Avoid introducing vector search until a concrete use case and evaluation protocol exist.

## Security and privacy impact

Tenant ownership must be represented and enforced for every tenant-owned record. Database credentials are separated by environment and privilege.

## Validation

Migration, tenant isolation, transaction rollback, backup, and restore tests.
