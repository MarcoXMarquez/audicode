"""Backward-compatible database facade re-exporting engine, ORM models, migrations, and queries."""

from .engine import (  # noqa: F401
    Base,
    DATABASE_URL,
    EncryptedText,
    SessionLocal,
    TimestampMixin,
    _default_database_url,
    _normalize_sqlite_url,
    engine,
    logger,
    set_sqlite_pragma,
    utcnow_naive,
)
from .migrations import init_db  # noqa: F401
from .orm_models import *  # noqa: F401,F403
from .queries import (  # noqa: F401
    archive_session,
    bulk_insert_messages,
    cleanup_old_sessions,
    get_db,
    get_db_session,
    get_detailed_stats,
    get_session_by_id,
    get_session_mode,
    get_session_stats,
    get_upcoming_events,
    set_session_mode,
    update_session_last_accessed,
)
