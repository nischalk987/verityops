"""Alembic revision graph tests."""

from pathlib import Path

from alembic.config import Config
from alembic.script import ScriptDirectory


def test_initial_revision_is_single_head() -> None:
    config = Config(str(Path(__file__).parents[1] / "alembic.ini"))
    scripts = ScriptDirectory.from_config(config)
    assert scripts.get_heads() == ["0001_initial_schema"]
    revision = scripts.get_revision("0001_initial_schema")
    assert revision is not None and revision.down_revision is None
