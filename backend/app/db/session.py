"""SQLAlchemy engine and session dependency."""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings


def build_engine():
    return create_engine(get_settings().database_url, pool_pre_ping=True)


_engine = None
_factory: sessionmaker[Session] | None = None


def get_engine():
    global _engine, _factory
    if _engine is None:
        _engine = build_engine()
        _factory = sessionmaker(bind=_engine, autoflush=False, expire_on_commit=False)
    return _engine


def get_session() -> Generator[Session, None, None]:
    global _factory
    if _factory is None:
        get_engine()
    assert _factory is not None
    with _factory() as session:
        yield session
