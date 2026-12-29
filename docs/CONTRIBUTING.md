# Contributing to VERITYOPS

## Before starting

1. Read [architecture baseline](architecture/README.md), [ADRs](architecture/adr/README.md), [engineering standards](architecture/standards/engineering-standards.md), and [repository conventions](architecture/standards/repository-conventions.md).
2. Pick an open GitHub issue and keep the change focused.
3. Use a branch name such as `feat/issue-12-short-description` or `docs/issue-12-short-description`.

## Commits and pull requests

Use `type(scope): imperative summary` (for example, `feat(ingestion): validate trace payload`). Link the issue with `Closes #N`. State exactly which commands were run and report failures; do not claim tests passed if they were not run.

## Quality commands

Backend:
```bash
python -m pip install -e "./backend[dev]"
ruff check backend
ruff format --check backend
mypy backend/app
pytest backend/tests
```

Frontend:
```bash
cd frontend
npm ci
npm run lint
npm run typecheck
npm test
npm run build
```

Architecture docs:
```bash
python docs/architecture/validate_architecture_docs.py
python -m unittest tests.docs.test_architecture_documentation -v
```

Do not include secrets, real customer traces, unauthorised prompts, or private datasets in commits or test fixtures. Use synthetic data for examples.
