"""Lightweight validation for the VERITYOPS architecture documentation.

Run from the repository root:
    python docs/architecture/validate_architecture_docs.py
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
REQUIRED = (
    "docs/architecture/README.md",
    "docs/architecture/adr/README.md",
    "docs/architecture/adr/template.md",
    "docs/architecture/adr/0001-modular-monolith.md",
    "docs/architecture/adr/0002-explicit-instrumentation.md",
    "docs/architecture/adr/0003-async-evaluation.md",
    "docs/architecture/adr/0004-postgresql-system-of-record.md",
    "docs/architecture/adr/0005-evaluator-ports.md",
    "docs/architecture/adr/0006-tenant-data-protection.md",
    "docs/architecture/standards/engineering-standards.md",
    "docs/architecture/standards/repository-conventions.md",
    "docs/architecture/risk-register.md",
    "docs/architecture/decisions.md",
)

def main() -> int:
    missing = [name for name in REQUIRED if not (ROOT / name).is_file()]
    if missing:
        print("Missing architecture documentation:")
        for name in missing:
            print(f"  - {name}")
        return 1

    architecture = (ROOT / "docs/architecture/README.md").read_text(encoding="utf-8")
    standards = (ROOT / "docs/architecture/standards/engineering-standards.md").read_text(encoding="utf-8")
    risks = (ROOT / "docs/architecture/risk-register.md").read_text(encoding="utf-8")
    decisions = (ROOT / "docs/architecture/decisions.md").read_text(encoding="utf-8")

    required_concepts = (
        "System context", "Container / deployment view", "Module boundaries",
        "Allowed dependency direction", "Synchronous ingestion path",
        "Asynchronous evaluation path", "Trust boundaries", "Environments and configuration",
        "Quality attributes", "Failure semantics",
    )
    absent = [term for term in required_concepts if term.lower() not in architecture.lower()]
    if absent:
        print("Architecture document is missing required sections/concepts:")
        for term in absent:
            print(f"  - {term}")
        return 1

    if len(re.findall(r"^# ADR-\\d{4}:", "\n".join(
        (ROOT / name).read_text(encoding="utf-8")
        for name in REQUIRED if "/adr/" in name and name.endswith(".md")
    ), flags=re.MULTILINE)) < 6:
        print("Expected six numbered architecture decision records.")
        return 1

    for phrase, text, label in (
        ("tenant", standards, "engineering standards"),
        ("retention", standards, "engineering standards"),
        ("human review", architecture, "architecture baseline"),
        ("assumption", risks, "risk register"),
        ("decision trigger", decisions, "deferred decisions"),
    ):
        if phrase.lower() not in text.lower():
            print(f"Missing '{phrase}' in {label}.")
            return 1

    print(f"Architecture documentation validation passed ({len(REQUIRED)} required documents).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
