"""PostgreSQL repository for GESTITEL documents (demo.core_document)."""

from datetime import datetime
from typing import Any, Dict

from app.database.connection import execute_mutation, execute_query


class DocumentRepo:
    @staticmethod
    def get_all():
        sql = """
        SELECT id, code, current_version, name, category, status, responsible, approved_at
        FROM demo.core_document
        WHERE is_deleted = false
        ORDER BY id ASC;
        """
        return execute_query(sql)

    @staticmethod
    def insert(data: Dict[str, Any]):
        sql = """
        INSERT INTO demo.core_document (
            created_at, updated_at, is_deleted, code, current_version, name,
            category, status, responsible, approved_at, created_by_id
        )
        VALUES (NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, 1)
        RETURNING id, code, current_version, name, category, status, responsible, approved_at;
        """
        try:
            ver = float(data.get("current_version", 1.0))
        except (ValueError, TypeError):
            ver = 1.0

        st = str(data.get("status", "V"))[:1].upper()
        app_at = data.get("approved_at") or (datetime.now().isoformat() if st == "V" else None)

        params = (
            data.get("code", f"DOC-UNSA-{int(datetime.now().timestamp())}"),
            ver,
            data.get("name", "Nuevo Documento"),
            data.get("category", "Política"),
            st,
            data.get("responsible", "Responsable UNSA"),
            app_at,
        )
        return execute_mutation(sql, params)

    @staticmethod
    def upsert_by_code(data: Dict[str, Any]):
        sql = """
        INSERT INTO demo.core_document (
            created_at, updated_at, is_deleted, code, current_version, name,
            category, status, responsible, approved_at, created_by_id
        )
        VALUES (NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, 1)
        ON CONFLICT (code) DO UPDATE SET
            current_version = EXCLUDED.current_version,
            name = EXCLUDED.name,
            category = EXCLUDED.category,
            status = EXCLUDED.status,
            responsible = EXCLUDED.responsible,
            approved_at = COALESCE(EXCLUDED.approved_at, demo.core_document.approved_at),
            updated_at = NOW(),
            is_deleted = false
        RETURNING id, code, current_version, name, category, status, responsible, approved_at;
        """
        try:
            ver = float(data.get("current_version", 1.0))
        except (ValueError, TypeError):
            ver = 1.0

        st = str(data.get("status", "V"))[:1].upper()
        app_at = data.get("approved_at") or (datetime.now().isoformat() if st == "V" else None)

        params = (
            data.get("code", f"DOC-UNSA-{int(datetime.now().timestamp())}"),
            ver,
            data.get("name", "Documento UNSA"),
            data.get("category", "Política"),
            st,
            data.get("responsible", "Responsable UNSA"),
            app_at,
        )
        return execute_mutation(sql, params)

    @staticmethod
    def update(doc_id: int, data: Dict[str, Any]):
        fields = []
        values = []
        for k in ["code", "name", "category", "status", "responsible", "approved_at"]:
            if k in data:
                if k == "status":
                    fields.append(f"{k} = %s")
                    values.append(str(data[k])[:1].upper())
                else:
                    fields.append(f"{k} = %s")
                    values.append(data[k])
        if "current_version" in data:
            try:
                fields.append("current_version = %s")
                values.append(float(data["current_version"]))
            except (ValueError, TypeError):
                pass
        if not fields:
            return None
        fields.append("updated_at = NOW()")
        values.append(doc_id)
        sql = f"UPDATE demo.core_document SET {', '.join(fields)} WHERE id = %s RETURNING *;"
        return execute_mutation(sql, tuple(values))

    @staticmethod
    def delete(doc_id: int):
        sql = "UPDATE demo.core_document SET is_deleted = true, deleted_at = NOW() WHERE id = %s RETURNING id;"
        return execute_mutation(sql, (doc_id,))
