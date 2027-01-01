# Alembic migration workflow

Run from repository root with backend development dependencies installed:

- Upgrade an empty/current database: `alembic -c backend/alembic.ini upgrade head`
- Inspect current revision: `alembic -c backend/alembic.ini current`
- Preview SQL: `alembic -c backend/alembic.ini upgrade head --sql`
- Generate a revision: `alembic -c backend/alembic.ini revision --autogenerate -m "describe change"`

Review generated SQL, constraints, data backfills and lock impact. The URL is loaded from validated VERITYOPS_DATABASE_URL; the ini URL is a local fallback. Never commit credentials or edit applied migrations. Deployed environments are forward-only; use corrective migrations rather than production downgrades. Downgrades are for disposable test databases only.
