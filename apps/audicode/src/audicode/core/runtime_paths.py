"""Helpers for resolving runtime paths in source and frozen builds."""

import os
import sys
from pathlib import Path


def get_app_root() -> str:
    """Return the app root directory.

    In normal source runs, this is the repository root. In a frozen Windows
    build, it is the bundle content root (PyInstaller's internal directory)
    so bundled runtime folders like `web/`, `scripts/`, and `resource/` stay
    together with the executable payload.
    """
    if getattr(sys, "frozen", False):
        return getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(sys.executable)))
    return str(Path(__file__).resolve().parents[3])


def get_default_data_dir() -> str:
    """Return the default path to the runtime data directory.

    In normal source runs, this is a 'temp' subdirectory under the app root
    (ignored by Git so runtime state stays outside version control).
    In frozen builds, it is a persistent user directory (~/.audicode/data)
    to prevent SQLite databases and other persistent files from being
    written to the ephemeral, temporary extraction bundle directory.
    """
    if getattr(sys, "frozen", False):
        return os.path.join(os.path.expanduser("~"), ".audicode", "data")
    return os.path.join(get_app_root(), "temp")