import os
from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app import config  # noqa: F401  (loads .env first)



def normalize_url(url: str) -> str:
    """Neon gives postgresql://...; tell SQLAlchemy to use the psycopg 3 driver."""
    for prefix in ("postgresql://", "postgres://"):
        if url.startswith(prefix):
            return "postgresql+psycopg://" + url[len(prefix):]
    return url


DATABASE_URL = normalize_url(
    os.getenv("DATABASE_URL", "sqlite:///./devinsight_v6.db"))

if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL,
                           connect_args={"check_same_thread": False})

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, record):
        connection.execute("PRAGMA foreign_keys=ON")
else:
    # pre_ping replaces connections that Neon closed while it was idle.
    engine = create_engine(DATABASE_URL, pool_pre_ping=True)


SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
