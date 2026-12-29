PYTHON ?= python
PIP ?= $(PYTHON) -m pip
NPM ?= npm

.PHONY: install-backend backend-lint backend-format-check backend-typecheck backend-test docs-check frontend-install frontend-lint frontend-typecheck frontend-test frontend-build

install-backend:
	$(PIP) install -e "./backend[dev]"

backend-lint:
	ruff check backend

backend-format-check:
	ruff format --check backend

backend-typecheck:
	mypy backend/app

backend-test:
	pytest backend/tests

docs-check:
	$(PYTHON) docs/architecture/validate_architecture_docs.py
	$(PYTHON) -m unittest tests.docs.test_architecture_documentation -v

frontend-install:
	cd frontend && $(NPM) ci

frontend-lint:
	cd frontend && $(NPM) run lint

frontend-typecheck:
	cd frontend && $(NPM) run typecheck

frontend-test:
	cd frontend && $(NPM) test

frontend-build:
	cd frontend && $(NPM) run build
