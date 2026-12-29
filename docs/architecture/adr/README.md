# Architecture Decision Records

ADRs record decisions that shape the architecture. Statuses: **Accepted** means the initial direction is selected but remains revisitable with evidence; **Proposed** means unresolved; **Superseded** means replaced by a later ADR.

## Index

- [ADR-0001: Modular monolith first](./0001-modular-monolith.md)
- [ADR-0002: Explicit SDK/API instrumentation](./0002-explicit-instrumentation.md)
- [ADR-0003: Durable asynchronous evaluation](./0003-async-evaluation.md)
- [ADR-0004: PostgreSQL as system of record](./0004-postgresql-system-of-record.md)
- [ADR-0005: Evaluator/provider ports and adapters](./0005-evaluator-ports.md)
- [ADR-0006: Tenant isolation and data minimisation](./0006-tenant-data-protection.md)

## Creating or changing an ADR

1. Copy the template in [template.md](./template.md).
2. State context, decision, alternatives, consequences, security/privacy impact, and validation plan.
3. Use a new sequential number; do not silently rewrite an accepted decision.
4. Link the ADR from this index and relevant implementation documentation.
