"""Repositorios duales (PostgreSQL demo.* + SQLite persistente fallback) para plantillas ISO 27701:2025."""

import json
import os
import sqlite3
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from app.config import settings
from app.database import connection as db_conn


def _sqlite_conn() -> sqlite3.Connection:
    os.makedirs(os.path.dirname(settings.GESTITEL_FALLBACK_DB), exist_ok=True)
    conn = sqlite3.connect(settings.GESTITEL_FALLBACK_DB)
    conn.row_factory = sqlite3.Row
    _ensure_sqlite_schema(conn)
    return conn


def _ensure_sqlite_schema(conn: sqlite3.Connection) -> None:
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS core_organizationprofile (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tenant_slug TEXT UNIQUE NOT NULL,
            org_name TEXT NOT NULL,
            ruc_or_tax_id TEXT,
            legal_address TEXT,
            logo_path TEXT,
            pims_role_profile TEXT NOT NULL DEFAULT 'CONTROLLER',
            dpo_name TEXT,
            dpo_title TEXT,
            dpo_email TEXT,
            dpo_formal_status TEXT NOT NULL DEFAULT 'PENDIENTE_ROF',
            top_management_title TEXT,
            top_management_name TEXT,
            supervisory_authority TEXT,
            default_channels TEXT DEFAULT '[]',
            legal_framework_refs TEXT DEFAULT '[]',
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS core_pimstemplate (
            id INTEGER PRIMARY KEY,
            template_code TEXT UNIQUE NOT NULL,
            slug TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            folder_group TEXT,
            file_format TEXT NOT NULL,
            pims_role TEXT NOT NULL DEFAULT 'A',
            tier TEXT NOT NULL DEFAULT 'T2',
            is_mandatory_iso INTEGER NOT NULL DEFAULT 0,
            gestitel_module TEXT,
            iso_clauses TEXT DEFAULT '[]',
            annex_a_controls TEXT DEFAULT '[]',
            law_29733_refs TEXT DEFAULT '[]',
            source_office_path TEXT NOT NULL,
            source_md_path TEXT NOT NULL,
            placeholder_schema TEXT DEFAULT '[]',
            audit_rubric_schema TEXT DEFAULT '{}',
            master_sha256 TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS core_templateinstance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            template_id INTEGER,
            document_id INTEGER,
            org_profile_id INTEGER,
            instance_code TEXT UNIQUE NOT NULL,
            version REAL NOT NULL DEFAULT 1.0,
            status TEXT NOT NULL DEFAULT 'B',
            pims_role_applied TEXT NOT NULL DEFAULT 'CONTROLLER',
            resolved_variables TEXT DEFAULT '{}',
            unresolved_placeholders TEXT DEFAULT '[]',
            completeness_pct REAL NOT NULL DEFAULT 0.0,
            rendered_md_content TEXT,
            office_file_path TEXT,
            office_file_sha256 TEXT,
            last_audit_score REAL,
            last_audit_verdict TEXT,
            last_audited_at TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS core_documentversion (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER NOT NULL,
            version_number TEXT NOT NULL,
            change_summary TEXT,
            created_by TEXT DEFAULT 'Equipo PIMS UNSA',
            file TEXT,
            sha256_hash TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS core_privacyobjective (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            objective_text TEXT NOT NULL,
            policy_alignment TEXT,
            action_plan TEXT,
            resources_required TEXT,
            responsible TEXT,
            due_date TEXT,
            measurable_target TEXT,
            comm_channel TEXT,
            progress_pct REAL DEFAULT 0.0,
            status TEXT DEFAULT 'En curso'
        );
        CREATE TABLE IF NOT EXISTS core_kpiresult (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            objective_id INTEGER,
            kpi_code TEXT NOT NULL,
            period_label TEXT NOT NULL,
            numerator REAL,
            denominator REAL,
            result_value REAL,
            target_value REAL,
            traffic_light TEXT DEFAULT 'Alerta',
            trend_analysis TEXT,
            corrective_action_ref TEXT
        );
        CREATE TABLE IF NOT EXISTS core_pimschange (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            change_code TEXT UNIQUE NOT NULL,
            change_type TEXT DEFAULT 'PLANIFICADO_6_3',
            process_id INTEGER,
            description_pii_impact TEXT,
            requires_eipd INTEGER DEFAULT 0,
            requires_risk_eval INTEGER DEFAULT 0,
            requires_ropa_soa_update INTEGER DEFAULT 0,
            mitigation_actions TEXT,
            approved_by TEXT,
            implemented_at TEXT,
            status TEXT DEFAULT 'Abierto'
        );
        """
    )
    conn.commit()


def _parse_json_fields(row: Dict[str, Any], keys: List[str]) -> Dict[str, Any]:
    out = dict(row)
    for k in keys:
        if k in out and isinstance(out[k], str):
            try:
                out[k] = json.loads(out[k])
            except Exception:
                pass
    return out


class OrgProfileRepo:
    @staticmethod
    def get(tenant_slug: str = "unsa") -> Optional[Dict[str, Any]]:
        if db_conn.is_db_available():
            rows = db_conn.execute_query(
                "SELECT * FROM demo.core_organizationprofile WHERE tenant_slug = %s LIMIT 1;",
                (tenant_slug,),
            )
            if rows:
                return rows[0]
        with _sqlite_conn() as conn:
            row = conn.execute(
                "SELECT * FROM core_organizationprofile WHERE tenant_slug = ? LIMIT 1;",
                (tenant_slug,),
            ).fetchone()
            return _parse_json_fields(dict(row), ["default_channels", "legal_framework_refs"]) if row else None

    @staticmethod
    def upsert(data: Dict[str, Any]) -> Dict[str, Any]:
        slug = data.get("tenant_slug") or "unsa"
        payload = {
            "tenant_slug": slug,
            "org_name": data.get("org_name") or "Universidad Nacional de San Agustín de Arequipa (UNSA)",
            "ruc_or_tax_id": data.get("ruc_or_tax_id") or "20163646499",
            "legal_address": data.get("legal_address") or "Calle Santa Catalina N.º 117, Cercado de Arequipa, Perú",
            "logo_path": data.get("logo_path") or "Escudo Institucional de la Universidad Nacional de San Agustín de Arequipa (UNSA)",
            "pims_role_profile": (data.get("pims_role_profile") or "CONTROLLER").upper(),
            "dpo_name": data.get("dpo_name") or "[Pendiente de designación formal por Resolución Rectoral]",
            "dpo_title": data.get("dpo_title") or "Oficial de Datos Personales (ODP)",
            "dpo_email": data.get("dpo_email") or "odp@unsa.edu.pe",
            "dpo_formal_status": data.get("dpo_formal_status") or "PENDIENTE_ROF",
            "top_management_title": data.get("top_management_title") or "Rector de la UNSA (01.03 Rectorado)",
            "top_management_name": data.get("top_management_name") or "Dr. Richar Paredes Orue",
            "supervisory_authority": data.get("supervisory_authority") or "Autoridad Nacional de Protección de Datos Personales (ANPDP)",
            "default_channels": json.dumps(data.get("default_channels") or ["Web", "Digital", "Presencial FUT"], ensure_ascii=False),
            "legal_framework_refs": json.dumps(data.get("legal_framework_refs") or ["Ley 29733", "D.S. 016-2024-JUS", "Ley 30220"], ensure_ascii=False),
        }
        if db_conn.is_db_available():
            db_conn.execute_mutation(
                """
                INSERT INTO demo.core_organizationprofile (
                    tenant_slug, org_name, ruc_or_tax_id, legal_address, logo_path,
                    pims_role_profile, dpo_name, dpo_title, dpo_email, dpo_formal_status,
                    top_management_title, top_management_name, supervisory_authority,
                    default_channels, legal_framework_refs, updated_at
                ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s::jsonb,%s::jsonb,NOW())
                ON CONFLICT (tenant_slug) DO UPDATE SET
                    org_name = EXCLUDED.org_name,
                    ruc_or_tax_id = EXCLUDED.ruc_or_tax_id,
                    legal_address = EXCLUDED.legal_address,
                    logo_path = EXCLUDED.logo_path,
                    pims_role_profile = EXCLUDED.pims_role_profile,
                    dpo_name = EXCLUDED.dpo_name,
                    dpo_title = EXCLUDED.dpo_title,
                    dpo_email = EXCLUDED.dpo_email,
                    dpo_formal_status = EXCLUDED.dpo_formal_status,
                    top_management_title = EXCLUDED.top_management_title,
                    top_management_name = EXCLUDED.top_management_name,
                    supervisory_authority = EXCLUDED.supervisory_authority,
                    updated_at = NOW();
                """,
                tuple(payload.values()),
            )
        with _sqlite_conn() as conn:
            conn.execute(
                """
                INSERT INTO core_organizationprofile (
                    tenant_slug, org_name, ruc_or_tax_id, legal_address, logo_path,
                    pims_role_profile, dpo_name, dpo_title, dpo_email, dpo_formal_status,
                    top_management_title, top_management_name, supervisory_authority,
                    default_channels, legal_framework_refs, updated_at
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,CURRENT_TIMESTAMP)
                ON CONFLICT(tenant_slug) DO UPDATE SET
                    org_name = excluded.org_name,
                    ruc_or_tax_id = excluded.ruc_or_tax_id,
                    legal_address = excluded.legal_address,
                    logo_path = excluded.logo_path,
                    pims_role_profile = excluded.pims_role_profile,
                    dpo_name = excluded.dpo_name,
                    dpo_title = excluded.dpo_title,
                    dpo_email = excluded.dpo_email,
                    dpo_formal_status = excluded.dpo_formal_status,
                    top_management_title = excluded.top_management_title,
                    top_management_name = excluded.top_management_name,
                    supervisory_authority = excluded.supervisory_authority,
                    updated_at = CURRENT_TIMESTAMP;
                """,
                tuple(payload.values()),
            )
            conn.commit()
        return OrgProfileRepo.get(slug) or payload


class PimsTemplateRepo:
    @staticmethod
    def upsert_many(templates: List[Dict[str, Any]]) -> int:
        with _sqlite_conn() as conn:
            for t in templates:
                conn.execute(
                    """
                    INSERT INTO core_pimstemplate (
                        id, template_code, slug, title, folder_group, file_format,
                        pims_role, tier, is_mandatory_iso, gestitel_module,
                        iso_clauses, annex_a_controls, law_29733_refs,
                        source_office_path, source_md_path, placeholder_schema,
                        audit_rubric_schema, master_sha256
                    ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                    ON CONFLICT(template_code) DO UPDATE SET
                        slug=excluded.slug, title=excluded.title, folder_group=excluded.folder_group,
                        file_format=excluded.file_format, pims_role=excluded.pims_role,
                        tier=excluded.tier, is_mandatory_iso=excluded.is_mandatory_iso,
                        gestitel_module=excluded.gestitel_module, iso_clauses=excluded.iso_clauses,
                        annex_a_controls=excluded.annex_a_controls, law_29733_refs=excluded.law_29733_refs,
                        source_office_path=excluded.source_office_path, source_md_path=excluded.source_md_path,
                        placeholder_schema=excluded.placeholder_schema, audit_rubric_schema=excluded.audit_rubric_schema,
                        master_sha256=excluded.master_sha256;
                    """,
                    (
                        t["id"], t["template_code"], t["slug"], t["title"], t.get("folder_group"),
                        t["file_format"], t["pims_role"], t["tier"], int(bool(t.get("is_mandatory_iso"))),
                        t.get("gestitel_module"),
                        json.dumps(t.get("iso_clauses") or [], ensure_ascii=False),
                        json.dumps(t.get("annex_a_controls") or [], ensure_ascii=False),
                        json.dumps(t.get("law_29733_refs") or [], ensure_ascii=False),
                        t["source_office_path"], t["source_md_path"],
                        json.dumps(t.get("placeholder_schema") or [], ensure_ascii=False),
                        json.dumps({"rubric_id": t.get("rubric_id")}, ensure_ascii=False),
                        t["master_sha256"],
                    ),
                )
            conn.commit()
        if db_conn.is_db_available():
            for t in templates:
                db_conn.execute_mutation(
                    """
                    INSERT INTO demo.core_pimstemplate (
                        id, template_code, slug, title, folder_group, file_format,
                        pims_role, tier, is_mandatory_iso, gestitel_module,
                        iso_clauses, annex_a_controls, law_29733_refs,
                        source_office_path, source_md_path, placeholder_schema,
                        audit_rubric_schema, master_sha256
                    ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s::jsonb,%s::jsonb,%s::jsonb,%s,%s,%s::jsonb,%s::jsonb,%s)
                    ON CONFLICT (template_code) DO UPDATE SET
                        master_sha256 = EXCLUDED.master_sha256,
                        title = EXCLUDED.title;
                    """,
                    (
                        t["id"], t["template_code"], t["slug"], t["title"], t.get("folder_group"),
                        t["file_format"], t["pims_role"], t["tier"], bool(t.get("is_mandatory_iso")),
                        t.get("gestitel_module"),
                        json.dumps(t.get("iso_clauses") or []),
                        json.dumps(t.get("annex_a_controls") or []),
                        json.dumps(t.get("law_29733_refs") or []),
                        t["source_office_path"], t["source_md_path"],
                        json.dumps(t.get("placeholder_schema") or []),
                        json.dumps({"rubric_id": t.get("rubric_id")}),
                        t["master_sha256"],
                    ),
                )
        return len(templates)

    @staticmethod
    def list_all() -> List[Dict[str, Any]]:
        if db_conn.is_db_available():
            rows = db_conn.execute_query("SELECT * FROM demo.core_pimstemplate ORDER BY id ASC;")
            if rows:
                return rows
        with _sqlite_conn() as conn:
            rows = conn.execute("SELECT * FROM core_pimstemplate ORDER BY id ASC;").fetchall()
            return [
                _parse_json_fields(dict(r), ["iso_clauses", "annex_a_controls", "law_29733_refs", "placeholder_schema", "audit_rubric_schema"])
                for r in rows
            ]


class TemplateInstanceRepo:
    @staticmethod
    def upsert(inst: Dict[str, Any]) -> Dict[str, Any]:
        code = inst["instance_code"]
        now_iso = datetime.now(timezone.utc).isoformat()
        resolved_json = json.dumps(inst.get("resolved_variables") or {}, ensure_ascii=False)
        unresolved_json = json.dumps(inst.get("unresolved_placeholders") or [], ensure_ascii=False)
        status_val = str(inst.get("status") or "B")[:1].upper()
        version_val = float(inst.get("version") or 1.0)
        role_val = inst.get("pims_role_applied") or "CONTROLLER"
        pct_val = float(inst.get("completeness_pct") or 0.0)
        md_val = inst.get("rendered_md_content") or ""
        path_val = inst.get("office_file_path") or ""
        sha_val = inst.get("office_file_sha256") or ""

        if db_conn.is_db_available():
            db_conn.execute_mutation(
                """
                INSERT INTO demo.core_templateinstance (
                    template_id, document_id, org_profile_id, instance_code, version,
                    status, pims_role_applied, resolved_variables, unresolved_placeholders,
                    completeness_pct, rendered_md_content, office_file_path, office_file_sha256,
                    last_audit_score, last_audit_verdict, last_audited_at, created_at, updated_at
                ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s::jsonb,%s::jsonb,%s,%s,%s,%s,%s,%s,%s,NOW(),NOW())
                ON CONFLICT (instance_code) DO UPDATE SET
                    template_id = EXCLUDED.template_id,
                    document_id = COALESCE(EXCLUDED.document_id, demo.core_templateinstance.document_id),
                    version = EXCLUDED.version,
                    status = EXCLUDED.status,
                    pims_role_applied = EXCLUDED.pims_role_applied,
                    resolved_variables = EXCLUDED.resolved_variables,
                    unresolved_placeholders = EXCLUDED.unresolved_placeholders,
                    completeness_pct = EXCLUDED.completeness_pct,
                    rendered_md_content = EXCLUDED.rendered_md_content,
                    office_file_path = EXCLUDED.office_file_path,
                    office_file_sha256 = EXCLUDED.office_file_sha256,
                    last_audit_score = COALESCE(EXCLUDED.last_audit_score, demo.core_templateinstance.last_audit_score),
                    last_audit_verdict = COALESCE(EXCLUDED.last_audit_verdict, demo.core_templateinstance.last_audit_verdict),
                    last_audited_at = COALESCE(EXCLUDED.last_audited_at, demo.core_templateinstance.last_audited_at),
                    updated_at = NOW();
                """,
                (
                    inst.get("template_id"),
                    inst.get("document_id"),
                    inst.get("org_profile_id") or 1,
                    code,
                    version_val,
                    status_val,
                    role_val,
                    resolved_json,
                    unresolved_json,
                    pct_val,
                    md_val,
                    path_val,
                    sha_val,
                    inst.get("last_audit_score"),
                    inst.get("last_audit_verdict"),
                    inst.get("last_audited_at"),
                ),
            )

        with _sqlite_conn() as conn:
            conn.execute(
                """
                INSERT INTO core_templateinstance (
                    template_id, document_id, org_profile_id, instance_code, version,
                    status, pims_role_applied, resolved_variables, unresolved_placeholders,
                    completeness_pct, rendered_md_content, office_file_path, office_file_sha256,
                    last_audit_score, last_audit_verdict, last_audited_at, updated_at
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                ON CONFLICT(instance_code) DO UPDATE SET
                    template_id=excluded.template_id,
                    document_id=COALESCE(excluded.document_id, core_templateinstance.document_id),
                    version=excluded.version,
                    status=excluded.status,
                    pims_role_applied=excluded.pims_role_applied,
                    resolved_variables=excluded.resolved_variables,
                    unresolved_placeholders=excluded.unresolved_placeholders,
                    completeness_pct=excluded.completeness_pct,
                    rendered_md_content=excluded.rendered_md_content,
                    office_file_path=excluded.office_file_path,
                    office_file_sha256=excluded.office_file_sha256,
                    last_audit_score=COALESCE(excluded.last_audit_score, core_templateinstance.last_audit_score),
                    last_audit_verdict=COALESCE(excluded.last_audit_verdict, core_templateinstance.last_audit_verdict),
                    last_audited_at=COALESCE(excluded.last_audited_at, core_templateinstance.last_audited_at),
                    updated_at=excluded.updated_at;
                """,
                (
                    inst.get("template_id"),
                    inst.get("document_id"),
                    inst.get("org_profile_id") or 1,
                    code,
                    version_val,
                    status_val,
                    role_val,
                    resolved_json,
                    unresolved_json,
                    pct_val,
                    md_val,
                    path_val,
                    sha_val,
                    inst.get("last_audit_score"),
                    inst.get("last_audit_verdict"),
                    inst.get("last_audited_at"),
                    now_iso,
                ),
            )
            conn.commit()
        return TemplateInstanceRepo.get_by_code(code) or inst

    @staticmethod
    def list_all() -> List[Dict[str, Any]]:
        if db_conn.is_db_available():
            rows = db_conn.execute_query("SELECT * FROM demo.core_templateinstance ORDER BY id ASC;")
            if rows:
                return rows
        with _sqlite_conn() as conn:
            rows = conn.execute("SELECT * FROM core_templateinstance ORDER BY id ASC;").fetchall()
            return [_parse_json_fields(dict(r), ["resolved_variables", "unresolved_placeholders"]) for r in rows]

    @staticmethod
    def get_by_id(instance_id: int) -> Optional[Dict[str, Any]]:
        if db_conn.is_db_available():
            rows = db_conn.execute_query("SELECT * FROM demo.core_templateinstance WHERE id = %s LIMIT 1;", (instance_id,))
            if rows:
                return rows[0]
        with _sqlite_conn() as conn:
            row = conn.execute("SELECT * FROM core_templateinstance WHERE id = ? LIMIT 1;", (instance_id,)).fetchone()
            return _parse_json_fields(dict(row), ["resolved_variables", "unresolved_placeholders"]) if row else None

    @staticmethod
    def get_by_code(code: str) -> Optional[Dict[str, Any]]:
        if db_conn.is_db_available():
            rows = db_conn.execute_query("SELECT * FROM demo.core_templateinstance WHERE instance_code = %s LIMIT 1;", (code,))
            if rows:
                return rows[0]
        with _sqlite_conn() as conn:
            row = conn.execute("SELECT * FROM core_templateinstance WHERE instance_code = ? LIMIT 1;", (code,)).fetchone()
            return _parse_json_fields(dict(row), ["resolved_variables", "unresolved_placeholders"]) if row else None


class DocumentVersionRepo:
    @staticmethod
    def list_by_doc(doc_id: int) -> List[Dict[str, Any]]:
        if db_conn.is_db_available():
            rows = db_conn.execute_query(
                """
                SELECT id, document_id, version_number::text AS version_number,
                       change_summary, created_at, 'Equipo PIMS UNSA' AS created_by, file_path AS file
                FROM demo.core_documentversion
                WHERE document_id = %s
                ORDER BY id DESC;
                """,
                (doc_id,),
            )
            if rows:
                return rows
        with _sqlite_conn() as conn:
            rows = conn.execute(
                "SELECT * FROM core_documentversion WHERE document_id = ? ORDER BY id DESC;",
                (doc_id,),
            ).fetchall()
            return [dict(r) for r in rows]

    @staticmethod
    def create_version(doc_id: int, version_number: str, change_summary: str, created_by: str, file_path: str, sha256_hash: str = "") -> Dict[str, Any]:
        if db_conn.is_db_available():
            db_conn.execute_mutation(
                """
                INSERT INTO demo.core_documentversion (
                    document_id, version_number, change_summary, file_path, created_at
                ) VALUES (%s, %s, %s, %s, NOW());
                """,
                (doc_id, str(version_number), change_summary, file_path),
            )
        with _sqlite_conn() as conn:
            cur = conn.execute(
                """
                INSERT INTO core_documentversion (
                    document_id, version_number, change_summary, created_by, file, sha256_hash
                ) VALUES (?,?,?,?,?,?);
                """,
                (doc_id, str(version_number), change_summary, created_by, file_path, sha256_hash),
            )
            conn.commit()
            row = conn.execute("SELECT * FROM core_documentversion WHERE id = ?;", (cur.lastrowid,)).fetchone()
            return dict(row) if row else {}


class PrivacyObjectiveRepo:
    @staticmethod
    def list_all() -> List[Dict[str, Any]]:
        with _sqlite_conn() as conn:
            return [dict(r) for r in conn.execute("SELECT * FROM core_privacyobjective ORDER BY id ASC;").fetchall()]

    @staticmethod
    def upsert(data: Dict[str, Any]) -> Dict[str, Any]:
        with _sqlite_conn() as conn:
            conn.execute(
                """
                INSERT INTO core_privacyobjective (code, objective_text, policy_alignment, action_plan, responsible, measurable_target, progress_pct, status)
                VALUES (?,?,?,?,?,?,?,?)
                ON CONFLICT(code) DO UPDATE SET
                    objective_text=excluded.objective_text,
                    progress_pct=excluded.progress_pct,
                    status=excluded.status;
                """,
                (
                    data["code"], data["objective_text"], data.get("policy_alignment", "5.2 Política PIMS"),
                    data.get("action_plan", ""), data.get("responsible", "ODP / OTI"),
                    data.get("measurable_target", "100%"), float(data.get("progress_pct") or 0.0),
                    data.get("status", "En curso"),
                ),
            )
            conn.commit()
        return data


class KpiResultRepo:
    @staticmethod
    def list_all() -> List[Dict[str, Any]]:
        with _sqlite_conn() as conn:
            return [dict(r) for r in conn.execute("SELECT * FROM core_kpiresult ORDER BY id ASC;").fetchall()]
