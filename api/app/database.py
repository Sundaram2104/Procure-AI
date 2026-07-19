"""
Database engine, session factory, and the declarative Base every ORM model
inherits from.

Every business module (organizations, vendors, rfqs, quotes) will define its
models by importing `Base` from here, and get a request-scoped session via
the `get_db` dependency below. This is the only place a SQLAlchemy engine is
created in the whole app.
"""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import settings

# The engine and session factory are only created if a DATABASE_URL is
# configured. This lets the app boot (e.g. for `uvicorn app.main:app`) even
# before .env is fully filled in, which is useful while first setting up
# Milestone 0 locally.
engine = create_engine(settings.database_url, pool_pre_ping=True) if settings.database_url else None

SessionLocal = (
    sessionmaker(autocommit=False, autoflush=False, bind=engine) if engine is not None else None
)


class Base(DeclarativeBase):
    """Base class for all ORM models in the app."""


def get_db() -> Generator[Session, None, None]:
    """
    FastAPI dependency that yields one database session per request and
    always closes it afterward, even if the request raises an exception.
    """
    if SessionLocal is None:
        raise RuntimeError(
            "DATABASE_URL is not configured. Copy api/.env.example to api/.env "
            "and set it to your Supabase connection string."
        )
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
