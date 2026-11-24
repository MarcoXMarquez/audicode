"""PostgreSQL repository for GESTITEL processes (demo.core_process)."""

from typing import Any, Dict

from app.database.connection import execute_mutation, execute_query


class ProcessRepo:
    @staticmethod
    def get_all():
        sql = "SELECT id, code, name, type, area, responsible, objective, status FROM demo.core_process WHERE is_deleted = false ORDER BY id ASC;"
        return execute_query(sql)

    @staticmethod
    def insert(data: Dict[str, Any]):
        sql = """
        INSERT INTO demo.core_process (created_at, updated_at, is_deleted, code, name, type, area, responsible, objective, status, created_by_id)
        VALUES (NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, 1)
        RETURNING id, code, name, type, area, responsible, objective, status;
        """
        st = str(data.get("status", "A"))[:1].upper()
        ptype = str(data.get("type", "O"))[:1].upper()
        params = (
            data.get("code", "PROC-UNSA-NEW"),
            data.get("name", "Nuevo Proceso"),
            ptype,
            data.get("area", "Área UNSA"),
            data.get("responsible", "Responsable"),
            data.get("objective", "Objetivo"),
            st,
        )
        return execute_mutation(sql, params)

    @staticmethod
    def upsert_by_code(data: Dict[str, Any]):
        sql = """
        INSERT INTO demo.core_process (created_at, updated_at, is_deleted, code, name, type, area, responsible, objective, status, created_by_id)
        VALUES (NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, 1)
        ON CONFLICT (code) DO UPDATE SET
            name = EXCLUDED.name,
            type = EXCLUDED.type,
            area = EXCLUDED.area,
            responsible = EXCLUDED.responsible,
            objective = EXCLUDED.objective,
            status = EXCLUDED.status,
            updated_at = NOW(),
            is_deleted = false
        RETURNING id, code, name, type, area, responsible, objective, status;
        """
        st = str(data.get("status", "A"))[:1].upper()
        ptype = str(data.get("type", "O"))[:1].upper()
        params = (
            data.get("code", "PROC-UNSA-01"),
            data.get("name", "Proceso UNSA"),
            ptype,
            data.get("area", "Área UNSA"),
            data.get("responsible", "Responsable"),
            data.get("objective", "Objetivo del proceso"),
            st,
        )
        return execute_mutation(sql, params)

    @staticmethod
    def update(process_id: int, data: Dict[str, Any]):
        fields = []
        values = []
        for k in ["name", "code", "type", "area", "responsible", "objective", "status"]:
            if k in data:
                val = data[k]
                if k in ["type", "status"] and val:
                    val = str(val)[:1].upper()
                fields.append(f"{k} = %s")
                values.append(val)
        if not fields:
            return None
        fields.append("updated_at = NOW()")
        values.append(process_id)
        sql = f"UPDATE demo.core_process SET {', '.join(fields)} WHERE id = %s RETURNING id, code, name, type, area, responsible, objective, status;"
        return execute_mutation(sql, tuple(values))

    @staticmethod
    def delete(process_id: int):
        sql = "UPDATE demo.core_process SET is_deleted = true, deleted_at = NOW() WHERE id = %s RETURNING id;"
        return execute_mutation(sql, (process_id,))
