# Backend

FastAPI API and Celery worker code for VERITYOPS. The backend uses a modular-monolith boundary: routes and worker tasks are entrypoints; domain/application services own behaviour; infrastructure adapters own database, queue, model and provider integrations.

## Requirements

- Python 3.11 or newer
- PostgreSQL 15+ (local development)
- Redis 7+ (local development)

## Setup (PowerShell)

From the repository root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e "./backend[dev]"
Copy-Item .env.example .env
```

Edit `.env` with local-only values. Never commit it.

## Run

```powershell
uvicorn app.main:app --app-dir backend --reload
```

Health: `http://localhost:8000/health`  
OpenAPI docs: `http://localhost:8000/api/v1/docs`

## Quality commands

Run from the repository root:

```powershell
ruff check backend
ruff format --check backend
mypy backend/app
pytest backend/tests
```

## Boundaries

- API routes depend on application services, not database/provider implementation details.
- Domain/application code must not import FastAPI or Celery.
- Tenant ownership comes from verified credentials/session context.
- The backend never accepts browser-provided privileged secrets.
- External provider egress is opt-in and controlled by backend configuration.
