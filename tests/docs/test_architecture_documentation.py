"""Unit tests for the architecture documentation validator."""
import importlib.util
from pathlib import Path
import unittest

MODULE = Path(__file__).resolve().parents[2] / "docs" / "architecture" / "validate_architecture_docs.py"
SPEC = importlib.util.spec_from_file_location("validate_architecture_docs", MODULE)
VALIDATOR = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(VALIDATOR)

class ArchitectureDocumentationTests(unittest.TestCase):
    def test_validator_passes_for_complete_architecture_docs(self):
        self.assertEqual(VALIDATOR.main(), 0)

    def test_required_document_set_includes_architecture_and_adr_records(self):
        self.assertIn("docs/architecture/README.md", VALIDATOR.REQUIRED)
        self.assertIn("docs/architecture/adr/0006-tenant-data-protection.md", VALIDATOR.REQUIRED)
        self.assertIn("docs/architecture/standards/engineering-standards.md", VALIDATOR.REQUIRED)

if __name__ == "__main__":
    unittest.main()
