# Backend environment

The backend targets **CPython 3.11**. Runtime and development direct dependencies are exact-pinned in `pyproject.toml`. The optional ML extra is separate so ordinary API development does not install PyTorch or large model libraries.

## Windows PowerShell setup

From the repository root:

```powershell
py -3.11 --version
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e "./backend[dev]"
Copy-Item backend/.env.example backend/.env
```

Update `backend/.env` for local services. Never commit it or copy production credentials into it.

## macOS / Linux setup

```bash
python3.11 --version
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e "./backend[dev]"
cp backend/.env.example backend/.env
```

## Dependency groups

- Runtime: `python -m pip install -e ./backend`
- Development/tests: `python -m pip install -e "./backend[dev]"`
- ML experimentation: `python -m pip install -e "./backend[dev,ml]"`

Install the ML extra only when needed. It is intentionally excluded from the lightweight API environment. For CUDA-specific PyTorch builds, use the official PyTorch install selector so the wheel matches the intended platform.

## Run

From the repository root:

```bash
uvicorn app.main:app --app-dir backend --reload
```

- Health: `http://localhost:8000/health`
- OpenAPI: `http://localhost:8000/api/v1/openapi.json`
- Swagger UI: `http://localhost:8000/api/v1/docs`

The current health route confirms process startup only; dependency readiness will be added with database/queue integrations.

## Quality checks

```bash
ruff check backend
ruff format --check backend
mypy backend/app
pytest backend/tests
```

## Reproducibility

Direct runtime/dev/ML dependencies are exact-pinned in `pyproject.toml`; Python is constrained to 3.11.x. CI installs the same backend dev group on Python 3.11. A complete transitive lock is generated with pip-tools using the pinned Python runtime: run `python -m pip install -e ".[dev]"`, then `pip-compile --resolver=backtracking --generate-hashes --output-file requirements.lock pyproject.toml`. Re-run that command whenever dependency metadata changes, review the diff, and install with `pip-sync requirements.lock`. CI uses the pinned direct dependencies and can add lock-consistency checks once the generated lock is committed. Do not represent a manually written list of direct dependencies as a complete transitive lock.

## Configuration

Pydantic Settings reads `VERITYOPS_*` environment variables and `backend/.env`. Invalid typed values (such as retention outside the allowed range) fail at startup with a validation error. Production startup requires explicit key pepper and application secret. External provider calls are disabled by default. Secrets are supplied through runtime environment or a secret manager, not committed files.
