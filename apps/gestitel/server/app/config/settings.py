"""Filesystem paths and database configuration for the GESTITEL server."""

import os

SERVER_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MONOREPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(SERVER_DIR)))
BASE_DIR = SERVER_DIR
STATIC_DIR = os.path.join(SERVER_DIR, "public")
MEDIA_DIR = os.path.join(STATIC_DIR, "media")
DOCS_DIR = os.path.join(MEDIA_DIR, "documents")
PIMS_INSTANCES_DIR = os.path.join(DOCS_DIR, "instances")
TEMPLATES_DIR = os.path.join(SERVER_DIR, "resource", "template")
PIMS_TEMPLATES_ROOT = os.getenv(
    "PIMS_TEMPLATES_ROOT",
    os.path.join(MONOREPO_ROOT, "docs", "templates", "iso-27701-2025"),
)
PIMS_UNSA_DIR = os.getenv(
    "PIMS_UNSA_DIR",
    os.path.join(MONOREPO_ROOT, "docs", "pims-unsa"),
)
GESTITEL_FALLBACK_DB = os.getenv(
    "GESTITEL_FALLBACK_DB",
    os.path.join(SERVER_DIR, "data", "gestitel_pims.db"),
)
DUMP_FILE = os.path.join(SERVER_DIR, "resource", "dump", "production_dump.json")
CONSENTS_FILE = os.path.join(SERVER_DIR, "consents.json")
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://gestitel:gestitel_password@localhost:5433/gestitel_db",
)
