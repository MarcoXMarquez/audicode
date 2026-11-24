"""PostgreSQL repository for PIMS consents and consent history."""

from datetime import datetime
from typing import Any, Dict

from app.database.connection import (
    clean_ip,
    execute_mutation,
    execute_query,
    normalize_capture_method,
    normalize_consent_status,
)


class ConsentRepo:
    @staticmethod
    def get_all():
        sql = """
        SELECT id, consent_code, data_subject_id, data_subject_name, email, phone,
               purpose, purpose_category, legal_basis, privacy_notice_version,
               capture_method, granted_at, expires_at, evidence_type, evidence_file,
               evidence_file_name, evidence_hash, ip_address, evidence_url, observations,
               status, revoked_at, revoked_reason
        FROM demo.core_consent
        WHERE is_deleted = false
        ORDER BY id DESC;
        """
        return execute_query(sql)

    @staticmethod
    def get_by_id(consent_id: int):
        sql = """
        SELECT id, consent_code, data_subject_id, data_subject_name, email, phone,
               purpose, purpose_category, legal_basis, privacy_notice_version,
               capture_method, granted_at, expires_at, evidence_type, evidence_file,
               evidence_file_name, evidence_hash, ip_address, evidence_url, observations,
               status, revoked_at, revoked_reason
        FROM demo.core_consent
        WHERE id = %s AND is_deleted = false;
        """
        res = execute_query(sql, (consent_id,))
        return res[0] if res else None

    @staticmethod
    def insert(data: Dict[str, Any]):
        st = normalize_consent_status(data.get("status"))
        cap = normalize_capture_method(data.get("capture_method"))
        ip = clean_ip(data.get("ip_address"))

        sql = """
        INSERT INTO demo.core_consent (
            created_at, updated_at, is_deleted, consent_code, data_subject_id,
            data_subject_name, email, phone, purpose, purpose_category, legal_basis,
            privacy_notice_version, capture_method, granted_at, expires_at,
            evidence_type, evidence_file, evidence_file_name, evidence_hash,
            ip_address, evidence_url, observations, status, revoked_at, revoked_reason,
            created_by_id
        )
        VALUES (
            NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
            COALESCE(%s, NOW()), %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 1
        )
        RETURNING id, consent_code, data_subject_id, data_subject_name, email, phone,
                  purpose, purpose_category, legal_basis, privacy_notice_version,
                  capture_method, granted_at, expires_at, status, observations, evidence_hash;
        """
        code = data.get("consent_code") or f"CONS-UNSA-{int(datetime.now().timestamp())}"
        params = (
            code,
            data.get("data_subject_id", "00000000"),
            data.get("data_subject_name", "Usuario UNSA"),
            data.get("email", ""),
            data.get("phone", ""),
            data.get("purpose", "Tratamiento de datos personales"),
            data.get("purpose_category", "Académico"),
            data.get("legal_basis", "Consentimiento"),
            data.get("privacy_notice_version", "v1.0"),
            cap,
            data.get("granted_at"),
            data.get("expires_at"),
            data.get("evidence_type", "1")[:1] if data.get("evidence_type") else "1",
            data.get("evidence_file"),
            data.get("evidence_file_name"),
            data.get("evidence_hash"),
            ip,
            data.get("evidence_url"),
            data.get("observations", ""),
            st,
            data.get("revoked_at"),
            data.get("revoked_reason"),
        )
        res = execute_mutation(sql, params)
        if res and "id" in res:
            ConsentRepo.log_history(res["id"], st, cap, data.get("observations", "Registro de consentimiento"))
        return res

    @staticmethod
    def upsert_by_code(data: Dict[str, Any]):
        st = normalize_consent_status(data.get("status"))
        cap = normalize_capture_method(data.get("capture_method"))
        ip = clean_ip(data.get("ip_address"))
        code = data.get("consent_code") or f"CONS-UNSA-{int(datetime.now().timestamp())}"

        sql = """
        INSERT INTO demo.core_consent (
            created_at, updated_at, is_deleted, consent_code, data_subject_id,
            data_subject_name, email, phone, purpose, purpose_category, legal_basis,
            privacy_notice_version, capture_method, granted_at, expires_at,
            evidence_type, evidence_file, evidence_file_name, evidence_hash,
            ip_address, evidence_url, observations, status, revoked_at, revoked_reason,
            created_by_id
        )
        VALUES (
            NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
            COALESCE(%s, NOW()), %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 1
        )
        ON CONFLICT (consent_code) DO UPDATE SET
            data_subject_id = EXCLUDED.data_subject_id,
            data_subject_name = EXCLUDED.data_subject_name,
            email = EXCLUDED.email,
            phone = EXCLUDED.phone,
            purpose = EXCLUDED.purpose,
            purpose_category = EXCLUDED.purpose_category,
            legal_basis = EXCLUDED.legal_basis,
            privacy_notice_version = EXCLUDED.privacy_notice_version,
            capture_method = EXCLUDED.capture_method,
            granted_at = COALESCE(EXCLUDED.granted_at, demo.core_consent.granted_at),
            expires_at = EXCLUDED.expires_at,
            evidence_type = EXCLUDED.evidence_type,
            evidence_file_name = COALESCE(EXCLUDED.evidence_file_name, demo.core_consent.evidence_file_name),
            evidence_hash = COALESCE(EXCLUDED.evidence_hash, demo.core_consent.evidence_hash),
            ip_address = COALESCE(EXCLUDED.ip_address, demo.core_consent.ip_address),
            evidence_url = COALESCE(EXCLUDED.evidence_url, demo.core_consent.evidence_url),
            observations = EXCLUDED.observations,
            status = EXCLUDED.status,
            revoked_at = EXCLUDED.revoked_at,
            revoked_reason = EXCLUDED.revoked_reason,
            updated_at = NOW(),
            is_deleted = false
        RETURNING id, consent_code, data_subject_id, data_subject_name, email, phone,
                  purpose, purpose_category, legal_basis, privacy_notice_version,
                  capture_method, granted_at, expires_at, status, observations, evidence_hash;
        """
        params = (
            code,
            data.get("data_subject_id", "00000000"),
            data.get("data_subject_name", "Usuario UNSA"),
            data.get("email", ""),
            data.get("phone", ""),
            data.get("purpose", "Tratamiento de datos personales"),
            data.get("purpose_category", "Académico"),
            data.get("legal_basis", "Consentimiento"),
            data.get("privacy_notice_version", "v1.0"),
            cap,
            data.get("granted_at"),
            data.get("expires_at"),
            data.get("evidence_type", "1")[:1] if data.get("evidence_type") else "1",
            data.get("evidence_file"),
            data.get("evidence_file_name"),
            data.get("evidence_hash"),
            ip,
            data.get("evidence_url"),
            data.get("observations", ""),
            st,
            data.get("revoked_at"),
            data.get("revoked_reason"),
        )
        res = execute_mutation(sql, params)
        if res and "id" in res:
            ConsentRepo.log_history(res["id"], st, cap, data.get("observations", "Actualización o importación"))
        return res

    @staticmethod
    def update(consent_id: int, data: Dict[str, Any]):
        fields = []
        values = []
        allowed = [
            "data_subject_id", "data_subject_name", "email", "phone",
            "purpose", "purpose_category", "legal_basis", "privacy_notice_version",
            "capture_method", "status", "observations", "evidence_file_name",
            "evidence_hash", "evidence_url", "revoked_at", "revoked_reason",
        ]
        data_copy = dict(data)
        if "status" in data_copy:
            data_copy["status"] = normalize_consent_status(data_copy["status"])
        if "capture_method" in data_copy:
            data_copy["capture_method"] = normalize_capture_method(data_copy["capture_method"])
        if "ip_address" in data_copy:
            fields.append("ip_address = %s")
            values.append(clean_ip(data_copy["ip_address"]))

        for k in allowed:
            if k in data_copy:
                fields.append(f"{k} = %s")
                values.append(data_copy[k])
        if not fields:
            return None
        fields.append("updated_at = NOW()")
        values.append(consent_id)
        sql = f"UPDATE demo.core_consent SET {', '.join(fields)} WHERE id = %s RETURNING *;"
        res = execute_mutation(sql, tuple(values))
        if res and "id" in res:
            st = res.get("status", "O")
            cap = res.get("capture_method", "D")
            ConsentRepo.log_history(res["id"], st, cap, "Modificación de datos")
        return res

    @staticmethod
    def delete(consent_id: int):
        sql = "UPDATE demo.core_consent SET is_deleted = true, deleted_at = NOW() WHERE id = %s RETURNING id;"
        return execute_mutation(sql, (consent_id,))

    @staticmethod
    def log_history(consent_id: int, status: str, capture_method: str = "D", reason: str = ""):
        sql = """
        INSERT INTO demo.core_consenthistory (status, changed_at, actor, reason, capture_method, note, changed_by_id, consent_id)
        VALUES (%s, NOW(), %s, %s, %s, %s, 1, %s);
        """
        params = (
            status,
            "grupob7",
            reason or "Registro en sistema",
            capture_method,
            reason or "Actualización de consentimiento",
            consent_id,
        )
        execute_mutation(sql, params)
