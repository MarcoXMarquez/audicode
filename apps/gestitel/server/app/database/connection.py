"""PostgreSQL connection pool, JSON serializers, and PII field normalizers."""

import ipaddress
import logging
from datetime import date, datetime
from typing import Any, Dict, List, Optional

try:
    import psycopg2
    from psycopg2 import pool
    from psycopg2.extras import Json, RealDictCursor
except ImportError:  # pragma: no cover - allows resilient memory mode without psycopg2
    psycopg2 = None
    pool = None
    RealDictCursor = None

    def Json(value: Any) -> Any:  # type: ignore[misc]
        return value

from app.config.settings import DATABASE_URL

logger = logging.getLogger("gestitel.db")
if not logging.getLogger().handlers:
    logging.basicConfig(level=logging.INFO)

connection_pool: Optional[Any] = None
_db_init_attempted: bool = False


def init_db_pool() -> None:
    global connection_pool, _db_init_attempted
    if _db_init_attempted and connection_pool is None:
        return
    _db_init_attempted = True
    if connection_pool is None:
        if psycopg2 is None or pool is None:
            logger.warning("psycopg2 driver not available. Operating in resilient memory mode.")
            connection_pool = None
            return
        try:
            logger.info(f"Connecting to PostgreSQL at {DATABASE_URL}...")
            connection_pool = pool.SimpleConnectionPool(
                minconn=1,
                maxconn=20,
                dsn=DATABASE_URL,
                connect_timeout=1,
                options="-c search_path=demo,public",
            )
            logger.info("PostgreSQL connection pool initialized successfully.")
        except Exception as e:
            logger.warning(f"Could not connect to PostgreSQL ({e}). Operating in resilient memory mode.")
            connection_pool = None


def get_connection():
    global connection_pool
    if connection_pool is None:
        init_db_pool()
    if connection_pool:
        try:
            return connection_pool.getconn()
        except Exception as e:
            logger.error(f"Error getting connection from pool: {e}")
    return None


def release_connection(conn) -> None:
    global connection_pool
    if connection_pool and conn:
        try:
            connection_pool.putconn(conn)
        except Exception as e:
            logger.error(f"Error releasing connection: {e}")


def is_db_available() -> bool:
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
                return True
        except Exception:
            return False
        finally:
            release_connection(conn)
    return False


def json_serial(obj):
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")


def serialize_row(row: Dict[str, Any]) -> Dict[str, Any]:
    if not row:
        return row
    res = {}
    for k, v in row.items():
        if isinstance(v, (datetime, date)):
            res[k] = v.isoformat()
        else:
            res[k] = v
    return res


def execute_query(sql: str, params: tuple = ()) -> List[Dict[str, Any]]:
    conn = get_connection()
    if not conn:
        return []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, params)
            rows = cur.fetchall()
            return [serialize_row(dict(row)) for row in rows]
    except Exception as e:
        logger.error(f"Query error ({sql}): {e}")
        return []
    finally:
        release_connection(conn)


def execute_mutation(sql: str, params: tuple = ()) -> Optional[Dict[str, Any]]:
    conn = get_connection()
    if not conn:
        return None
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, params)
            conn.commit()
            if cur.description:
                row = cur.fetchone()
                return serialize_row(dict(row)) if row else {}
            return {}
    except Exception as e:
        if conn:
            conn.rollback()
        logger.error(f"Mutation error ({sql}): {e}")
        return None
    finally:
        release_connection(conn)


def clean_ip(val: Any) -> Optional[str]:
    if not val:
        return None
    s = str(val).strip()
    try:
        ipaddress.ip_address(s)
        return s
    except Exception:
        return None


def normalize_consent_status(raw_status: Any) -> str:
    if not raw_status:
        return "O"
    s = str(raw_status).strip()
    if s in ["revocado", "Revocado", "R"]:
        return "R"
    elif s in ["expirado", "Expirado", "E", "vencido", "Vencido"]:
        return "E"
    elif s in ["no otorgado", "No otorgado", "No Otorgado", "N", "denegado", "Denegado"]:
        return "N"
    elif s in ["otorgado", "Otorgado", "O", "A", "Vigente", "activo", "Activo", "1"]:
        return "O"
    return s[:1].upper() if s else "O"


def normalize_capture_method(raw_method: Any) -> str:
    if not raw_method:
        return "D"
    s = str(raw_method).strip().upper()
    if s in ["DIGITAL", "1", "D"]:
        return "D"
    elif s in ["WEB", "2", "W"]:
        return "W"
    elif s in ["FÍSICO", "FISICO", "3", "P"]:
        return "P"
    return s[:1] if s else "D"
