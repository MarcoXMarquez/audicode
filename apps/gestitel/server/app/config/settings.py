"""Filesystem paths and database configuration for the GESTITEL server."""

import os

SERVER_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE_DIR = SERVER_DIR
STATIC_DIR = os.path.join(SERVER_DIR, "public")
MEDIA_DIR = os.path.join(STATIC_DIR, "media")
DOCS_DIR = os.path.join(MEDIA_DIR, "documents")
TEMPLATES_DIR = os.path.join(SERVER_DIR, "resource", "template")
DUMP_FILE = os.path.join(SERVER_DIR, "resource", "dump", "production_dump.json")
CONSENTS_FILE = os.path.join(SERVER_DIR, "consents.json")
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://gestitel:gestitel_password@localhost:5433/gestitel_db",
)
