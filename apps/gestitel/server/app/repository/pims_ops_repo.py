"""Repositorios persistentes (PostgreSQL demo.* + SQLite fallback) para módulos operativos PIMS."""

import json
from typing import Any, Dict, List

from app.database import connection as db_conn
from app.repository.pims_templates_repo import _sqlite_conn


def _ensure_ops_tables() -> None:
    with _sqlite_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS ops_arcop_requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT UNIQUE,
                payload TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS ops_audits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT UNIQUE,
                payload TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS ops_incidents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT UNIQUE,
                payload TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS ops_risk_periods (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                payload TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS ops_risk_evaluations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                payload TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS ops_trainings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                payload TEXT NOT NULL
            );
            """
        )
        conn.commit()


class OpsJsonStore:
    def __init__(self, table_name: str, pg_table: str = ""):
        self.table_name = table_name
        self.pg_table = pg_table
        _ensure_ops_tables()

    def list_all(self, fallback_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        with _sqlite_conn() as conn:
            rows = conn.execute(f"SELECT id, payload FROM {self.table_name} ORDER BY id ASC;").fetchall()
            if not rows and fallback_list:
                for item in fallback_list:
                    self.upsert(item)
                rows = conn.execute(f"SELECT id, payload FROM {self.table_name} ORDER BY id ASC;").fetchall()
            out = []
            for r in rows:
                d = json.loads(r["payload"])
                d.setdefault("id", r["id"])
                out.append(d)
            return out

    def upsert(self, item: Dict[str, Any]) -> Dict[str, Any]:
        with _sqlite_conn() as conn:
            item_copy = dict(item)
            item_id = item_copy.get("id")
            if item_id:
                existing = conn.execute(f"SELECT id FROM {self.table_name} WHERE id = ?;", (item_id,)).fetchone()
                if existing:
                    conn.execute(
                        f"UPDATE {self.table_name} SET payload = ? WHERE id = ?;",
                        (json.dumps(item_copy, ensure_ascii=False), item_id),
                    )
                    conn.commit()
                    return item_copy
            cur = conn.execute(
                f"INSERT INTO {self.table_name} (payload) VALUES (?);",
                (json.dumps(item_copy, ensure_ascii=False),),
            )
            conn.commit()
            item_copy["id"] = cur.lastrowid
            conn.execute(
                f"UPDATE {self.table_name} SET payload = ? WHERE id = ?;",
                (json.dumps(item_copy, ensure_ascii=False), cur.lastrowid),
            )
            conn.commit()
            return item_copy

    def delete(self, item_id: int) -> None:
        with _sqlite_conn() as conn:
            conn.execute(f"DELETE FROM {self.table_name} WHERE id = ?;", (item_id,))
            conn.commit()


arcop_store = OpsJsonStore("ops_arcop_requests", "demo.core_arcorequest")
audits_store = OpsJsonStore("ops_audits", "demo.core_audit")
incidents_store = OpsJsonStore("ops_incidents", "demo.core_incident")
risk_periods_store = OpsJsonStore("ops_risk_periods", "demo.core_riskperiod")
risk_evals_store = OpsJsonStore("ops_risk_evaluations", "demo.core_riskevaluation")
trainings_store = OpsJsonStore("ops_trainings", "demo.core_training")
