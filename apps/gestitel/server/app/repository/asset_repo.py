"""PostgreSQL repository for GESTITEL information assets (demo.core_asset)."""

from datetime import datetime
from typing import Any, Dict, Optional

from app.database.connection import Json, execute_mutation, execute_query


class AssetRepo:
    @staticmethod
    def get_all():
        sql = """
        SELECT a.id, a.code, a.name, a.description, a.owner, a.custodians, a.location,
               a.is_data_asset, a.category, a.classification, a.usage_frequency,
               a.confidentiality, a.integrity, a.availability,
               a.weight_confidentiality, a.weight_integrity, a.weight_availability,
               a.asset_value, a.cid_method, a.data_categories, a.pii_controls,
               a.legal_basis, a.third_party_transfer, a.cross_border_flow,
               a.process_id, p.code as process
        FROM demo.core_asset a
        LEFT JOIN demo.core_process p ON a.process_id = p.id
        WHERE a.is_deleted = false
        ORDER BY a.id ASC;
        """
        return execute_query(sql)

    @staticmethod
    def resolve_process_id(process_code: Optional[str]) -> Optional[int]:
        if not process_code:
            return None
        clean_code = str(process_code).strip()
        rows = execute_query("SELECT id FROM demo.core_process WHERE code = %s AND is_deleted = false LIMIT 1;", (clean_code,))
        if rows:
            return rows[0]["id"]
        rows = execute_query("SELECT id FROM demo.core_process WHERE is_deleted = false ORDER BY id ASC LIMIT 1;")
        return rows[0]["id"] if rows else None

    @staticmethod
    def insert(data: Dict[str, Any]):
        sql = """
        INSERT INTO demo.core_asset (
            created_at, updated_at, is_deleted, code, name, description, owner,
            custodians, location, is_data_asset, category, classification, usage_frequency,
            confidentiality, integrity, availability, weight_confidentiality, weight_integrity,
            weight_availability, asset_value, cid_method, data_categories, pii_controls,
            legal_basis, third_party_transfer, cross_border_flow, national_transfers, international_flows,
            process_id, created_by_id
        )
        VALUES (
            NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 1
        )
        RETURNING id, code, name, confidentiality, integrity, availability, asset_value;
        """
        proc_id = data.get("process_id") or AssetRepo.resolve_process_id(data.get("process"))
        is_data = bool(data.get("is_data_asset") in [True, "True", "true", "SI", "si", "1", 1])
        cid_m = str(data.get("cid_method", "P"))[:1].upper() if data.get("cid_method") else "P"
        code = data.get("code") or f"ACT-UNSA-{int(datetime.now().timestamp()) % 100000:05d}"

        params = (
            code,
            data.get("name", "Nuevo Activo"),
            data.get("description", ""),
            data.get("owner", "UNSA"),
            data.get("custodians", "DUIT"),
            data.get("location", "Campus"),
            is_data,
            data.get("category", "Software"),
            data.get("classification", "Confidencial"),
            data.get("usage_frequency", "Diario"),
            str(data.get("confidentiality", 2)),
            str(data.get("integrity", 2)),
            str(data.get("availability", 2)),
            float(data.get("weight_confidentiality") or 1.0),
            float(data.get("weight_integrity") or 1.0),
            float(data.get("weight_availability") or 1.0),
            float(data.get("asset_value") or data.get("cid_score") or 2.0),
            cid_m,
            Json(data.get("data_categories", [])),
            Json(data.get("pii_controls", [])),
            data.get("legal_basis", "Obligación legal"),
            bool(data.get("third_party_transfer", False)),
            bool(data.get("cross_border_flow", False)),
            Json(data.get("national_transfers", [])),
            Json(data.get("international_flows", [])),
            proc_id,
        )
        return execute_mutation(sql, params)

    @staticmethod
    def upsert_by_code(data: Dict[str, Any]):
        code = data.get("code")
        name = data.get("name")
        existing_id = None
        if code:
            rows = execute_query("SELECT id FROM demo.core_asset WHERE code = %s AND is_deleted = false LIMIT 1;", (code,))
            if rows:
                existing_id = rows[0]["id"]
        if not existing_id and name:
            rows = execute_query("SELECT id, code FROM demo.core_asset WHERE name = %s AND is_deleted = false LIMIT 1;", (name,))
            if rows:
                existing_id = rows[0]["id"]
                if not code:
                    code = rows[0]["code"]

        if not code:
            code = f"ACT-UNSA-{int(datetime.now().timestamp()) % 100000:05d}"

        proc_id = data.get("process_id") or AssetRepo.resolve_process_id(data.get("process"))
        is_data = bool(data.get("is_data_asset") in [True, "True", "true", "SI", "si", "1", 1])
        cid_m = str(data.get("cid_method", "P"))[:1].upper() if data.get("cid_method") else "P"

        sql = """
        INSERT INTO demo.core_asset (
            created_at, updated_at, is_deleted, code, name, description, owner,
            custodians, location, is_data_asset, category, classification, usage_frequency,
            confidentiality, integrity, availability, weight_confidentiality, weight_integrity,
            weight_availability, asset_value, cid_method, data_categories, pii_controls,
            legal_basis, third_party_transfer, cross_border_flow, national_transfers, international_flows,
            process_id, created_by_id
        )
        VALUES (
            NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 1
        )
        ON CONFLICT (code) DO UPDATE SET
            name = EXCLUDED.name,
            description = EXCLUDED.description,
            owner = EXCLUDED.owner,
            custodians = EXCLUDED.custodians,
            location = EXCLUDED.location,
            is_data_asset = EXCLUDED.is_data_asset,
            category = EXCLUDED.category,
            classification = EXCLUDED.classification,
            usage_frequency = EXCLUDED.usage_frequency,
            confidentiality = EXCLUDED.confidentiality,
            integrity = EXCLUDED.integrity,
            availability = EXCLUDED.availability,
            weight_confidentiality = EXCLUDED.weight_confidentiality,
            weight_integrity = EXCLUDED.weight_integrity,
            weight_availability = EXCLUDED.weight_availability,
            asset_value = EXCLUDED.asset_value,
            cid_method = EXCLUDED.cid_method,
            process_id = COALESCE(EXCLUDED.process_id, demo.core_asset.process_id),
            updated_at = NOW(),
            is_deleted = false
        RETURNING id, code, name, is_data_asset, asset_value;
        """
        params = (
            code,
            data.get("name", "Activo UNSA"),
            data.get("description", ""),
            data.get("owner", "UNSA"),
            data.get("custodians", "DUIT"),
            data.get("location", "Campus"),
            is_data,
            data.get("category", "Software"),
            data.get("classification", "Confidencial"),
            data.get("usage_frequency", "Diario"),
            str(data.get("confidentiality", 2)),
            str(data.get("integrity", 2)),
            str(data.get("availability", 2)),
            float(data.get("weight_confidentiality") or 1.0),
            float(data.get("weight_integrity") or 1.0),
            float(data.get("weight_availability") or 1.0),
            float(data.get("asset_value") or data.get("cid_score") or 2.0),
            cid_m,
            Json(data.get("data_categories", [])),
            Json(data.get("pii_controls", [])),
            data.get("legal_basis", "Obligación legal"),
            bool(data.get("third_party_transfer", False)),
            bool(data.get("cross_border_flow", False)),
            Json(data.get("national_transfers", [])),
            Json(data.get("international_flows", [])),
            proc_id,
        )
        return execute_mutation(sql, params)

    @staticmethod
    def update(asset_id: int, data: Dict[str, Any]):
        fields = []
        values = []
        allowed = [
            "name", "code", "description", "owner", "custodians", "location",
            "is_data_asset", "category", "classification", "usage_frequency",
            "confidentiality", "integrity", "availability", "weight_confidentiality",
            "weight_integrity", "weight_availability", "asset_value", "cid_method",
            "legal_basis", "third_party_transfer", "cross_border_flow",
        ]
        for k in allowed:
            if k in data:
                fields.append(f"{k} = %s")
                values.append(data[k])
        if "process" in data:
            proc_id = AssetRepo.resolve_process_id(data["process"])
            fields.append("process_id = %s")
            values.append(proc_id)
        elif "process_id" in data:
            fields.append("process_id = %s")
            values.append(data["process_id"])
        if "data_categories" in data:
            fields.append("data_categories = %s")
            values.append(Json(data["data_categories"]))
        if "pii_controls" in data:
            fields.append("pii_controls = %s")
            values.append(Json(data["pii_controls"]))
        if not fields:
            return None
        fields.append("updated_at = NOW()")
        values.append(asset_id)
        sql = f"UPDATE demo.core_asset SET {', '.join(fields)} WHERE id = %s RETURNING *;"
        return execute_mutation(sql, tuple(values))

    @staticmethod
    def delete(asset_id: int):
        sql = "UPDATE demo.core_asset SET is_deleted = true, deleted_at = NOW() WHERE id = %s RETURNING id;"
        return execute_mutation(sql, (asset_id,))
