"""Consent Engine backend adapters package."""

import os
from typing import Optional

from .base import ConsentBackend, DEFAULT_DB_PATH
from .gestitel_backend import GestitelRestBackend
from .sqlite_backend import LocalSQLiteBackend


def get_backend(mode: Optional[str] = None) -> ConsentBackend:
    m = (mode or os.getenv("CONSENT_BACKEND_MODE", "local_sqlite")).lower().strip()
    if m == "gestitel_rest":
        return GestitelRestBackend()
    return LocalSQLiteBackend()


__all__ = [
    "ConsentBackend",
    "DEFAULT_DB_PATH",
    "GestitelRestBackend",
    "LocalSQLiteBackend",
    "get_backend",
]
