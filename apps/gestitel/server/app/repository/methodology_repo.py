"""PostgreSQL repositories for evaluation matrices and appraisal ranges."""

from typing import Any, Dict

from app.database.connection import execute_mutation, execute_query


class EvaluationMatrixRepo:
    @staticmethod
    def get_all():
        sql = "SELECT id, name, usage, dimension, description, status FROM demo.core_evaluationmatrix WHERE is_deleted = false ORDER BY id ASC;"
        return execute_query(sql)

    @staticmethod
    def update(matrix_id: int, data: Dict[str, Any]):
        fields = []
        values = []
        for k in ["name", "usage", "dimension", "description", "status"]:
            if k in data:
                fields.append(f"{k} = %s")
                values.append(data[k])
        if not fields:
            return None
        fields.append("updated_at = NOW()")
        values.append(matrix_id)
        sql = f"UPDATE demo.core_evaluationmatrix SET {', '.join(fields)} WHERE id = %s RETURNING id, name, usage, dimension, description, status;"
        return execute_mutation(sql, tuple(values))


class AppraisalRangeRepo:
    @staticmethod
    def get_all():
        sql = "SELECT id, name, min_value, max_value, color_code FROM demo.core_appraisalrange WHERE is_deleted = false ORDER BY min_value DESC;"
        return execute_query(sql)

    @staticmethod
    def update(range_id: int, data: Dict[str, Any]):
        fields = []
        values = []
        for k in ["name", "min_value", "max_value", "color_code"]:
            if k in data:
                fields.append(f"{k} = %s")
                values.append(data[k])
        if not fields:
            return None
        fields.append("updated_at = NOW()")
        values.append(range_id)
        sql = f"UPDATE demo.core_appraisalrange SET {', '.join(fields)} WHERE id = %s RETURNING id, name, min_value, max_value, color_code;"
        return execute_mutation(sql, tuple(values))
