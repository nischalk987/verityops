# Repository Conventions

## Top-level ownership

| Path | Ownership |
|---|---|
| `backend/` | FastAPI application, domain/application services, persistence and workers |
| `frontend/` | React dashboard and typed API client |
| `sdk/` | Public Python SDK; may depend on public HTTP contract, never backend internals |
| `ml/` | Dataset, training, evaluator research, model artifacts and inference adapters |
| `tests/` | Cross-module unit, contract, integration and end-to-end tests |
| `docs/` | Architecture, ADRs, API, operations, security and contributor guidance |
| `examples/` | Synthetic demo applications and safe sample data |

## Naming

- Python packages and modules: `snake_case`.
- Python classes and Pydantic schemas: `PascalCase`.
- TypeScript components/types: `PascalCase`; variables/functions: `camelCase`.
- Environment variables: `UPPER_SNAKE_CASE`, prefixed by component when needed.
- Database tables/columns: consistent `snake_case`; use explicit migration names.
- ADRs: `NNNN-short-title.md`.

## Change management

- One issue per focused branch and pull request where practical.
- Branch naming: `feat/issue-N-short-description`, `fix/issue-N-short-description`, `docs/issue-N-short-description`, or `test/issue-N-short-description`.
- Commit messages follow a conventional form: `type(scope): imperative summary`.
- A PR links its issue with `Closes #N`, lists tests actually run, and notes limitations.
- Never report a CLI/CI test as passed unless its command and result were observed.
- Keep main releasable; do not merge knowingly failing checks.
