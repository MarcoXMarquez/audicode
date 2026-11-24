"""Shared fixtures. Env vars are set before ``app`` is ever imported."""
import atexit
import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SRC_ROOT = ROOT / "src"
for _p in (str(SRC_ROOT), str(ROOT)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

# Isolate all pytest runtime writes (SQLite DB, settings, synthetic exports)
# from the working tree so tests pass on clean checkouts and leave git clean.
_TEST_ROOT = Path(tempfile.mkdtemp(prefix="audicode_pytest_"))
_TEST_DATA_DIR = _TEST_ROOT / "data"
_TEST_SYNTH_DIR = _TEST_ROOT / "synthetic_unsa"
_TEST_DATA_DIR.mkdir(parents=True, exist_ok=True)
_TEST_SYNTH_DIR.mkdir(parents=True, exist_ok=True)
atexit.register(shutil.rmtree, _TEST_ROOT, True)

os.environ["AUTH_ENABLED"] = "false"
os.environ.setdefault("AUDICODE_DATA_DIR", str(_TEST_DATA_DIR))
os.environ.setdefault("ODYSSEUS_DATA_DIR", str(_TEST_DATA_DIR))
os.environ.setdefault("CONSENT_SQLITE_PATH", str(_TEST_DATA_DIR / "app.db"))
os.environ.setdefault("AUDICODE_SYNTHETIC_OUT_DIR", str(_TEST_SYNTH_DIR))


@pytest.fixture(scope="session", autouse=True)
def ensure_unsa_seed_db():
    """Seed the isolated test SQLite DB once if empty (clean CI checkout)."""
    from audicode.features.consent_engine.backends import LocalSQLiteBackend
    from scripts.seeders.generar_dataset_unsa import run_generation

    backend = LocalSQLiteBackend()
    if not backend.get_all_consents():
        run_generation()


@pytest.fixture(scope="session")
def repo_root() -> Path:
    return ROOT


@pytest.fixture(scope="session")
def client():
    """TestClient on the real app, with the data dir isolated in a tmp dir."""
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    os.environ["AUTH_ENABLED"] = "false"
    from fastapi.testclient import TestClient

    import audicode.app as app_module

    with TestClient(app_module.app) as c:
        yield c
