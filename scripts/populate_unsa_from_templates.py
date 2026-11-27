"""Poblador maestro UNSA: limpia datos viejos de prueba en PostgreSQL y puebla GESTITEL + AudiCode desde docs/pims-unsa/."""

import hashlib
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import psycopg2

for p in ("/app", "/app/packages", str(Path(__file__).resolve().parents[1] / "apps" / "gestitel" / "server"), str(Path(__file__).resolve().parents[1] / "packages")):
    if os.path.isdir(p) and p not in sys.path:
        sys.path.insert(0, p)

from app.config import settings  # noqa: E402
from app.core.pims_engine import PimsTemplateEngine, load_manifest, scan_unfilled_placeholders  # noqa: E402
from app.repository.pims_templates_repo import OrgProfileRepo, PimsTemplateRepo, TemplateInstanceRepo  # noqa: E402

UNSA_PREFIX_TO_SLUG = {
    "01_": "tpl-privacy-policy",
    "02_": "tpl-consent-notice",
    "03_": "tpl-ropa-controller",
    "04_": "tpl-dpa-subprocessors",
    "05_": "tpl-legal-reqs-list",
    "06_": "tpl-context-roles-matrix",
    "07_": "tpl-arco-dsar",
    "08_": "tpl-transfers-disclosures",
    "09_": "tpl-soa-controller",
    "10_": "tpl-objectives-kpis",
    "11_": "tpl-risk-eval-xlsx",
    "12_": "tpl-risk-treat-xlsx",
    "13_": "tpl-eipd-dpia",
    "14_": "tpl-pii-breach",
    "15_": "tpl-audit-program",
}


def _read_md(unsa_dir: Path, filename: str, fallback: str = "") -> str:
    p = unsa_dir / "md" / filename
    return p.read_text(encoding="utf-8", errors="replace") if p.is_file() else fallback


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def populate_all() -> dict:
    unsa_dir = Path(settings.PIMS_UNSA_DIR)
    templates_root = Path(settings.PIMS_TEMPLATES_ROOT)
    dsn = os.getenv("DATABASE_URL", settings.DATABASE_URL)

    manifest = load_manifest(str(templates_root))
    templates = manifest.get("templates", [])
    PimsTemplateRepo.upsert_many(templates)
    profile = OrgProfileRepo.upsert({
        "tenant_slug": "unsa",
        "org_name": "Universidad Nacional de San Agustín de Arequipa (UNSA)",
        "ruc_or_tax_id": "20163646499",
        "legal_address": "Calle Santa Catalina N.º 117, Cercado, Arequipa, Perú",
        "pims_role_profile": "BOTH",
        "dpo_name": "Oficial de Datos Personales UNSA (Transitorio: OTI / SG)",
        "dpo_title": "Oficial de Datos Personales",
        "dpo_email": "odp@unsa.edu.pe",
        "dpo_formal_status": "PENDIENTE_ROF",
    })

    conn = psycopg2.connect(dsn)
    conn.autocommit = False
    cur = conn.cursor()

    cur.execute("SELECT id FROM demo.auth_user ORDER BY id ASC LIMIT 1;")
    row_user = cur.fetchone()
    uid = row_user[0] if row_user else 1

    # 1. Limpiar datos de prueba viejos respetando FKs
    tables_to_clear = [
        "core_consenthistory", "core_consent", "core_personaldataoperation",
        "core_personaldataimpactassessment", "core_risktreatmentactivity", "core_risktreatment",
        "core_riskevaluationasset", "core_riskevaluation", "core_kpiresult", "core_privacyobjective",
        "core_arcohistory", "core_arcoattachment", "core_arcorequest",
        "core_incidenthistory", "core_incidentaction", "core_incidentattachment", "core_incidentrecipient", "core_incident",
        "core_auditactionplan", "core_auditchecklistitem", "core_auditfinding", "core_audit",
        "core_trainingassignment", "core_training",
        "core_documentversion", "core_document_gap_requirements", "core_document_related_documents",
        "core_templateinstance", "core_document", "core_asset", "core_process",
    ]
    for tbl in tables_to_clear:
        cur.execute(f"DELETE FROM demo.{tbl};")

    # 2. Procesos reales UNSA 2026 (RCU 0103-2026)
    processes = [
        ("E6", "Gestión de Relaciones Institucionales y Convenios Internacionales", "E", "04.03 Cooperación y Relaciones Internacionales", "Jefe de Relaciones Internacionales", "Gestionar convenios de intercambio, becas internacionales y movilidad académica con transferencias transfronterizas.", "V"),
        ("M1", "Admisión, Matrícula, Registro Académico y Grados/Títulos", "M", "06.07 Dirección de Servicios Académicos / 06.03 Admisión", "Director de Servicios Académicos", "Ejecutar admisión (incl. CEPRUNSA menores), matrícula, registro académico y otorgamiento de grados/títulos bajo Ley 30220.", "V"),
        ("M2", "Bienestar Universitario, Comedor Biométrico, Salud y Empleabilidad", "M", "06.04 Dirección de Bienestar Universitario", "Director de Bienestar Universitario", "Brindar comedor universitario (control biométrico), atención médica/psicopedagógica y bolsa de trabajo para egresados.", "V"),
        ("M3", "Investigación, Innovación, Bibliotecas y Repositorio Institucional", "M", "06.12 Vicerrectorado de Investigación", "Vicerrector de Investigación", "Administrar proyectos de investigación, repositorio digital, directorio de investigadores y préstamo bibliotecario.", "V"),
        ("M4", "Proyección Social, Extensión Cultural e INFOUNSA", "M", "06.05 Proyección Social y Extensión Cultural", "Director de Proyección Social", "Ofrecer programas de extensión, capacitación INFOUNSA y difusión cultural mediante portales web.", "V"),
        ("S3", "Gestión del Talento Humano y Escalafón Docente/Administrativo", "S", "05.02.01 Unidad de Recursos Humanos", "Jefe de Recursos Humanos", "Gestionar legajos, remuneraciones, concursos docentes y control laboral bajo obligación legal.", "V"),
        ("S5", "Gestión Documental, Mesa de Partes (FUT), Archivo y TI", "S", "05.01 Secretaría General / 05.03 OTI", "Secretario General / Jefe OTI", "Tramitar expedientes FUT (RCU 0262-2020), custodia documental y operación de infraestructura tecnológica.", "V"),
    ]
    proc_ids = {}
    for code, name, ptype, area, resp, obj, st in processes:
        cur.execute(
            """
            INSERT INTO demo.core_process (created_at, updated_at, is_deleted, code, name, type, area, responsible, objective, status, created_by_id)
            VALUES (NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, %s) RETURNING id;
            """,
            (code, name, ptype, area, resp, obj, st, uid),
        )
        proc_ids[code] = cur.fetchone()[0]

    # 3. Documentos normativos UNSA (desde docs/pims-unsa/md/ + avisos del dataset sintético)
    md_pol = _read_md(unsa_dir, "01_Politica_de_privacidad_PIMS_UNSA.md")
    md_cons = _read_md(unsa_dir, "02_Procedimiento_y_Registro_de_consentimiento_y_aviso_privacidad_UNSA.md")
    md_dpa = _read_md(unsa_dir, "04_Acuerdo_de_encargo_DPA_UNSA.md")
    md_arco = _read_md(unsa_dir, "07_Procedimiento_y_Formulario_derechos_titulares_ARCO_DSAR_UNSA.md")
    md_soa = _read_md(unsa_dir, "09_Declaracion_de_aplicabilidad_PII_Controller_UNSA_Consentimiento.md")

    documents = [
        ("POL-UNSA-2021-v1.0", 2.0, "Política de Privacidad PIMS UNSA (Actualizada 2026)", "POLITICA", "V", "Secretaría General / ODP UNSA", md_pol[:25000], ["5.2", "A.1.3.3"]),
        ("PRO-CONSENT-UNSA-002", 2.0, "Procedimiento y Registro de Consentimiento y Aviso de Privacidad UNSA", "PROCEDIMIENTO", "V", "OTI 05.03 / DSA 06.07", md_cons[:25000], ["A.1.2.4", "A.1.3.3"]),
        ("DPA-UNSA-004", 2.0, "Acuerdo de Encargo (DPA) y Control de Subencargados UNSA", "DPA", "V", "Abastecimiento 05.02 / OTI", md_dpa[:25000], ["A.1.2.7", "Tabla A.2"]),
        ("PRO-ARCO-UNSA-007", 2.0, "Procedimiento y Formulario de Derechos de Titulares ARCO-P UNSA", "PROCEDIMIENTO", "V", "Secretaría General / ODP", md_arco[:25000], ["A.1.3.5"]),
        ("SOA-UNSA-009", 2.0, "Declaración de Aplicabilidad PII Controller UNSA", "SOA", "V", "ODP UNSA / OTI", md_soa[:25000], ["6.1.3"]),
        ("AVISO-MATRICULA-v2.0", 2.0, "Aviso Informativo de Protección de Datos en Matrícula y Admisión", "AVISO", "V", "06.07 Dirección de Servicios Académicos", "Universidad Nacional de San Agustín de Arequipa (RUC 20163646499, Calle Santa Catalina 117). Finalidad: matrícula y registro académico bajo Ley Universitaria N.° 30220. Canal ARCO: odp@unsa.edu.pe.", ["A.1.3.3"]),
        ("POL-UNSA-BIEN-v2.0", 2.0, "Política de Tratamiento Biométrico y Salud — Bienestar Universitario", "POLITICA", "V", "06.04 Dirección de Bienestar Universitario", "Universidad Nacional de San Agustín de Arequipa (RUC 20163646499). Finalidad: comedor universitario (biometría con alternativa de carné) y salud preventiva. Conservación: semestre académico / 15 años historias clínicas. Canal ARCO: odp@unsa.edu.pe.", ["A.1.2.4", "A.1.3.3"]),
        ("AVISO-EMPLEO-v1.3", 1.3, "Aviso de Privacidad de Bolsa de Trabajo y Egresados UNSA", "AVISO", "V", "06.04.01 Desarrollo Estudiantil", "Universidad Nacional de San Agustín de Arequipa (RUC 20163646499). Finalidad: intermediación laboral y envío de CVs a empresas acreditadas. Revocación gratuita en Portal Egresados o odp@unsa.edu.pe.", ["A.1.2.4", "A.1.3.5"]),
        ("POL-BIBLIO-UNSA-v3.1", 3.1, "Política de Privacidad de Bibliotecas y Repositorio Institucional", "POLITICA", "V", "06.12 Vicerrectorado de Investigación", "Universidad Nacional de San Agustín de Arequipa (RUC 20163646499). Finalidad: préstamo bibliotecario e indexación en repositorios académicos (DINA/CONCYTEC). Canal ARCO: odp@unsa.edu.pe.", ["A.1.3.3", "A.1.5.2"]),
        ("POL-UNSA-ADMISION-v1.0", 1.0, "Aviso de Privacidad Admisión y CEPRUNSA (incl. Menores de Edad)", "AVISO", "V", "06.03 Dirección de Admisión", "Universidad Nacional de San Agustín de Arequipa (RUC 20163646499). Finalidad: inscripción y evaluación de postulantes; menores de 18 años requieren autorización expresa de padre o tutor legal. Canal ARCO: odp@unsa.edu.pe.", ["A.1.2.4"]),
        ("POL-UNSA-IMAGEN-v1.0", 1.0, "Política de Uso de Imagen Institucional y Eventos UNSA", "POLITICA", "V", "06.05 Proyección Social", "Universidad Nacional de San Agustín de Arequipa (RUC 20163646499). Finalidad: difusión cultural y académica. Canal ARCO: odp@unsa.edu.pe.", ["A.1.3.3"]),
        ("POL-UNSA-RRHH-v2.0", 2.0, "Política de Protección de Datos Laborales — RRHH UNSA", "POLITICA", "V", "05.02.01 Recursos Humanos", "Universidad Nacional de San Agustín de Arequipa (RUC 20163646499). Finalidad: gestión de planillas, legajos y concursos bajo obligación legal. Canal ARCO: odp@unsa.edu.pe.", ["A.1.2.3"]),
        # Instrumentos históricos con brechas reales para auditoría forense (R-014, R-018)
        ("POL-INFOUNSA-2021-v1.0", 1.0, "Política INFOUNSA Legacy (Sin fecha ni canal ARCO)", "POLITICA", "B", "06.05 INFOUNSA", "Política preliminar INFOUNSA. Recolecta hábitos de consumo y geolocalización. Cambios notificados por correo para oposición (opt-out).", ["A.1.2.2"]),
        ("POL-INFOUNSA-SIN-ARCO-v1.0", 1.0, "Aviso INFOUNSA sin canal ARCO operativo", "AVISO", "B", "06.05 INFOUNSA", "Aviso informativo de extensión INFOUNSA sin buzón ni formulario ARCO-P.", ["A.1.3.5"]),
        ("POL-INFOUNSA-SIN-RESP-v1.0", 1.0, "Aviso INFOUNSA sin identidad de responsable", "AVISO", "B", "06.05 INFOUNSA", "Formulario web de cursos sin identificación de responsable ni RUC.", ["A.1.3.3"]),
        ("POL-UNSA-2021-MARZO-OBSOLETA", 1.0, "Política UNSA Marzo 2021 (D.S. 003-2013-JUS derogado)", "POLITICA", "O", "Administración UNSA 2021", "Política derogada que invocaba D.S. 003-2013-JUS y conservación indefinida.", ["A.1.4.8"]),
    ]
    for code, ver, name, cat, st, resp, md_txt, clauses in documents:
        cur.execute(
            """
            INSERT INTO demo.core_document (created_at, updated_at, is_deleted, code, current_version, name, category, status, responsible, approved_at, pims_role, iso_clauses, content_md, sha256_hash, created_by_id)
            VALUES (NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, NOW(), 'C', %s::jsonb, %s, %s, %s);
            """,
            (code, ver, name, cat, st, resp, json.dumps(clauses), md_txt, _sha256(md_txt), uid),
        )

    # 4. Activos PII UNSA vinculados a los 7 procesos reales
    assets = [
        ("ACT-UNSA-01", "Sistema de Matrícula y Registro Académico (SGA)", "M1", "06.07 DSA / 05.03 OTI", False, False, ""),
        ("ACT-UNSA-02", "Base de Datos Biométrica del Comedor Universitario", "M2", "06.04 DBU", True, False, ""),
        ("ACT-UNSA-03", "Sistema de Salud y Psicopedagogía (Historias Clínicas)", "M2", "06.04.03 Salud", True, False, ""),
        ("ACT-UNSA-04", "Portal Bolsa de Trabajo y Egresados UNSA", "M2", "06.04.01 DBU", True, False, ""),
        ("ACT-UNSA-05", "Repositorio Institucional y Directorio de Investigadores", "M3", "06.12 VRI", False, True, "España / EE.UU."),
        ("ACT-UNSA-06", "Plataforma Web de Extensión INFOUNSA", "M4", "06.05 Extensión", True, True, "EE.UU. (Cloud)"),
        ("ACT-UNSA-07", "Plataforma de Convenios y Movilidad Internacional", "E6", "04.03 Cooperación", False, True, "España / Chile / Alemania"),
        ("ACT-UNSA-08", "Mesa de Partes Virtual (FUT) y Escalafón RRHH", "S5", "05.01 SG / 05.02.01 URH", False, False, ""),
    ]
    asset_ids = {}
    for code, name, pcode, owner, third_p, cross_b, countries in assets:
        cur.execute(
            """
            INSERT INTO demo.core_asset (
                created_at, updated_at, is_deleted, code, name, description, owner, is_data_asset,
                category, classification, weight_confidentiality, weight_integrity, weight_availability,
                data_categories, pii_controls, third_party_transfer, national_transfers,
                cross_border_flow, international_flows, cid_method, process_id, created_by_id
            ) VALUES (NOW(), NOW(), false, %s, %s, %s, %s, true, 'SISTEMA_PII', 'CONFIDENCIAL', 4, 4, 4, '["PII-N","PII-S"]'::jsonb, '["A.1.2.4","A.3.9"]'::jsonb, %s, '[]'::jsonb, %s, %s::jsonb, 'C', %s, %s) RETURNING id;
            """,
            (code, name, f"Activo institucional UNSA asociado al proceso {pcode}", owner, third_p, cross_b, json.dumps([countries] if countries else []), proc_ids[pcode], uid),
        )
        asset_ids[code] = cur.fetchone()[0]

    # 5. Los 22 Consentimientos Sintéticos UNSA desde dataset_sintetico_unsa_consentimientos.json
    ds_path = unsa_dir / "dataset_sintetico_unsa_consentimientos.json"
    ds_raw = json.loads(ds_path.read_text(encoding="utf-8"))
    records = ds_raw if isinstance(ds_raw, list) else ds_raw.get("records", ds_raw.get("consents", []))
    now_dt = datetime.now(timezone.utc)
    for idx, rec in enumerate(records):
        ccode = rec["consent_id"]
        rule = str(rec.get("expected_rule_triggered") or "NONE")
        verdict = rec.get("expected_verdict") or "CONFORME"
        status = str(rec.get("status") or "O")[:1].upper()
        channel = str(rec.get("channel") or "W")[:1].upper()
        granted_at = now_dt - timedelta(days=30 + idx)
        expires_at = now_dt + timedelta(days=365)
        revoked_at = None
        revoked_reason = None
        ip_addr = "190.119.200." + str(10 + idx)
        ev_url = f"https://transparencia.unsa.edu.pe/pims/{rec.get('process_code_unsa_2026', 'M1').lower()}"
        if rule == "R-002":
            expires_at = now_dt - timedelta(days=15)
        elif rule == "R-003":
            status = "R"
            revoked_at = None
            revoked_reason = None
        elif rule == "R-005":
            expires_at = granted_at - timedelta(days=10)
        elif rule == "R-009":
            ip_addr = None
            ev_url = ""
        obs = f"[{verdict}] Regla esperada: {rule} | {rec.get('tupa_ref', '')} | {rec.get('iso27701_2025_control', '')} | {rec.get('ley29733_ref', '')}"
        email = rec["data_subject_name"].lower().split()[0] + f".{idx+1}@unsa.edu.pe"
        cur.execute(
            """
            INSERT INTO demo.core_consent (
                created_at, updated_at, is_deleted, consent_code, data_subject_id, data_subject_name,
                email, phone, purpose, purpose_category, legal_basis, privacy_notice_version,
                capture_method, granted_at, expires_at, revoked_at, revoked_reason,
                evidence_type, ip_address, evidence_url, observations, status, evidence_hash, created_by_id
            ) VALUES (NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 'D', %s, %s, %s, %s, %s, %s) RETURNING id;
            """,
            (
                ccode, rec["data_subject_dni"], rec["data_subject_name"], email, f"959100{100+idx}",
                rec["purpose"], rec["process_code_unsa_2026"], rec["legal_basis"], rec["privacy_notice_version"],
                channel, granted_at, expires_at, revoked_at, revoked_reason,
                ip_addr, ev_url, obs, status, rec.get("evidence_sha256") or "", uid,
            ),
        )
        cid = cur.fetchone()[0]
        if rule != "R-017":
            cur.execute(
                """
                INSERT INTO demo.core_consenthistory (consent_id, status, capture_method, actor, reason, note, changed_at)
                VALUES (%s, %s, %s, 'Dataset Sintético UNSA', %s, %s, NOW());
                """,
                (cid, status, channel, f"Carga oficial desde {rec.get('unit_rof', 'UNSA')}", obs),
            )

    # 6. Objetivos 6.2 + KPIs (desde 10_Objetivos_privacidad)
    objectives = [
        ("OBJ-PIMS-01", "Designar formalmente al Oficial de Datos Personales (ODP) e incorporarlo al ROF UNSA", "Política PIMS Art. 4 / 5.3", "Reformar RCU 0306-2022", "Secretaría General, OTI", "05.01 Secretaría General", "2026-12-31", "Resolución Rectoral y odp@unsa.edu.pe", "Portal Transparencia", 65.0, "EN_PROGRESO", "KPI-PIMS-01", 65, 100, 65.0, 100.0, "AMBAR"),
        ("OBJ-PIMS-02", "Incorporar cláusula informativa Art. 18 y granularidad en el FUT institucional", "Política PIMS Art. 5 / A.1.3.3", "Actualizar RCU 0262-2020 (FUT)", "OTI 05.03, Mesa de Partes", "05.03 OTI", "2026-12-15", "100% trámites FUT con aviso vigente", "Mesa de Partes Virtual", 50.0, "EN_PROGRESO", "KPI-PIMS-02", 11, 22, 50.0, 95.0, "ROJO"),
        ("OBJ-PIMS-03", "Adecuar Comedor Biométrico (M2) con consentimiento Art. 13.5 y alternativa carné", "Política PIMS Art. 6 / A.1.2.4", "Desplegar captura escrita y carné", "Bienestar 06.04, OTI", "06.04 Bienestar Universitario", "2026-11-30", "100% comensales con consentimiento válido", "Portal Bienestar", 80.0, "EN_PROGRESO", "KPI-PIMS-03", 80, 100, 80.0, 100.0, "AMBAR"),
        ("OBJ-PIMS-04", "Eliminar opt-out y regularizar Política INFOUNSA (M4)", "Política PIMS Art. 3 / A.1.2.2", "Publicar versión v2.0 conforme", "Extensión 06.05, OTI", "06.05 Proyección Social", "2026-12-10", "0 cláusulas opt-out y canal ARCO", "Web INFOUNSA", 40.0, "EN_PROGRESO", "KPI-PIMS-04", 40, 100, 40.0, 100.0, "ROJO"),
        ("OBJ-PIMS-05", "Atender el 100% de solicitudes ARCO-P dentro de plazos legales (10/20 días)", "Política PIMS Art. 8 / A.1.3.5", "Operar mesa digital ARCO en GESTITEL", "GESTITEL, ODP", "05.01.03 Archivo Central", "2026-12-31", "100% atendidas <= 10/20 días", "Portal ARCO-P", 90.0, "EN_META", "KPI-PIMS-05", 9, 10, 90.0, 100.0, "VERDE"),
        ("OBJ-PIMS-06", "Regularizar DPAs Tabla A.2 y Transferencias Internacionales (E6/M3)", "Política PIMS Art. 9 / A.1.2.7", "Suscribir adendas DPA", "Abastecimiento 05.02, 04.03", "04.03 Convenios", "2026-12-20", "100% encargados con DPA vigente", "GESTITEL PIMS", 70.0, "EN_PROGRESO", "KPI-PIMS-06", 7, 10, 70.0, 100.0, "AMBAR"),
    ]
    for code, txt, align, plan, res, resp, due, target, chan, pct, st, kcode, num, den, rval, tval, sem in objectives:
        cur.execute(
            """
            INSERT INTO demo.core_privacyobjective (code, objective_text, policy_alignment, action_plan, resources_required, responsible, due_date, measurable_target, comm_channel, progress_pct, status)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) RETURNING id;
            """,
            (code, txt, align, plan, res, resp, due, target, chan, pct, st),
        )
        oid = cur.fetchone()[0]
        cur.execute(
            """
            INSERT INTO demo.core_kpiresult (objective_id, kpi_code, period_label, numerator, denominator, result_value, target_value, traffic_light, trend_analysis, corrective_action_ref)
            VALUES (%s,%s,'2026-Q4',%s,%s,%s,%s,%s,%s,%s);
            """,
            (oid, kcode, num, den, rval, tval, sem, f"Seguimiento {code} alineado a ISO 27701 6.2", "10_Objetivos_privacidad_y_seguimiento_KPIs_UNSA.xlsx"),
        )

    # 7. Riesgos y Tratamientos (desde 11_ y 12_)
    cur.execute("SELECT id FROM demo.core_riskperiod ORDER BY id ASC LIMIT 1;")
    rp = cur.fetchone()
    period_id = rp[0] if rp else 1
    risks = [
        ("RSK-PIMS-01", "06.04 Bienestar", "Tratamiento ilícito biométrico", "Lectores sin consentimiento expreso Art. 13.5", "Comedor M2 sin alternativa carné", 4, 5, "C", "TRT-PIMS-01", "Implementar consentimiento escrito Art. 13.5 y carné alternativo."),
        ("RSK-PIMS-02", "05.01 Secretaría General", "Recolección sin aviso Art. 18", "FUT 2020 sin cláusula informativa", "Trámites S5 con datos médicos y penales sin aviso", 4, 4, "A", "TRT-PIMS-02", "Integrar aviso informativo y casillas separadas en FUT."),
        ("RSK-PIMS-03", "06.05 INFOUNSA", "Consentimiento inválido opt-out", "Política INFOUNSA sin fecha ni ARCO", "Extensión M4 recolecta geolocalización por opt-out", 4, 4, "A", "TRT-PIMS-03", "Publicar Política INFOUNSA v2.0 con opt-in y ARCO."),
        ("RSK-PIMS-04", "04.03 Convenios", "Transferencia internacional sin registro", "Envío de expedientes sin país en #32", "Flujos E6/M3 sin salvaguardas registradas", 3, 4, "A", "TRT-PIMS-04", "Formalizar cláusulas y registro de transferencias #32."),
        ("RSK-PIMS-05", "06.03 Admisión", "Menores sin tutor legal", "CEPRUNSA sin DNI representante", "Infracción R-007 en menores de 18 años", 3, 5, "C", "TRT-PIMS-05", "Exigir DNI y autorización de padre/tutor legal."),
        ("RSK-PIMS-06", "05.01 Secretaría General", "Ausencia de ODP en ROF", "RCU 0306-2022 omite rol ODP", "Exposición ante fiscalización ANPD", 3, 4, "M", "TRT-PIMS-06", "Emitir Resolución Rectoral designando ODP."),
    ]
    for rcode, owner, threat, vuln, desc, prob, imp, sev, tcode, tdesc in risks:
        cur.execute(
            """
            INSERT INTO demo.core_riskevaluation (
                created_at, updated_at, is_deleted, risk_code, risk_owner, threat, vulnerability, description,
                controlled_probability, controlled_impact, controlled_score, controlled_severity,
                residual_probability, residual_impact, residual_score, residual_severity,
                response_strategy, status, created_by_id, period_id
            ) VALUES (NOW(), NOW(), false, %s, %s, %s, %s, %s, %s, %s, %s, %s, 2, 3, 6, 'B', 'M', 'E', %s, %s) RETURNING id;
            """,
            (rcode, owner, threat, vuln, desc, prob, imp, prob * imp, sev, uid, period_id),
        )
        ev_id = cur.fetchone()[0]
        cur.execute(
            "INSERT INTO demo.core_risktreatment (plan_code, description, evaluation_id) VALUES (%s, %s, %s);",
            (tcode, tdesc, ev_id),
        )

    # 8. EIPDs (3) y Operaciones PII / Transferencias (6)
    eipds = [
        ("ACT-UNSA-02", "06.04 DBU", "Control biométrico para evitar suplantación en Comedor Universitario M2.", "Se implementa alternativa de carné universitario para no forzar biometría.", "Compromiso irreversible de plantillas dactilares.", "Cifrado AES-256, consentimiento Art. 13.5, hash SHA-256.", "Aprobada con alternativa no biométrica."),
        ("ACT-UNSA-03", "06.04.03 Salud", "Atención médica anual, psicopedagogía y prevención de hostigamiento.", "Acceso restringido exclusivamente a personal de salud.", "Divulgación de diagnósticos médicos sensibles.", "Secreto médico, segregación lógica y RBAC.", "Aprobada."),
        ("ACT-UNSA-01", "06.03 Admisión", "Inscripción de postulantes menores de edad en CEPRUNSA (M1).", "Verificación obligatoria de tutor legal antes de procesar.", "Recolección de datos de menores sin autorización parental.", "Bloqueo R-007 automático y verificación documental.", "En revisión con control R-007."),
    ]
    eipd_ids = []
    for acode, resp, nec, prop, rsub, mit, conc in eipds:
        cur.execute(
            """
            INSERT INTO demo.core_personaldataimpactassessment (
                created_at, updated_at, is_deleted, assessment_date, responsible,
                necessity_justification, proportionality_justification, data_subject_risks,
                mitigation_measures, residual_risk_acceptable, prior_consultation_required,
                conclusion, next_review_date, asset_id, created_by_id
            ) VALUES (NOW(), NOW(), false, CURRENT_DATE, %s, %s, %s, %s, %s, true, false, %s, CURRENT_DATE + 180, %s, %s) RETURNING id;
            """,
            (resp, nec, prop, rsub, mit, conc, asset_ids[acode], uid),
        )
        eipd_ids.append(cur.fetchone()[0])

    ops = [
        ("RECOLECCION", "Registro biométrico de comensales Comedor M2", "06.04.04 Comedor / Tecnologías Biométricas del Sur", "Control de raciones subvencionadas", "Consentimiento expreso Art. 13.5", "06.04 DBU", False, "Perú", ["Biométricos", "Identidad"], eipd_ids[0]),
        ("TRANSFERENCIA", "Envío de CVs Bolsa de Trabajo M2", "Empleos Globales Perú S.A. / Empresas", "Intermediación laboral", "Consentimiento libre Art. 13", "06.04.01 DBU", False, "Perú", ["Identidad", "Académicos", "CV"], eipd_ids[0]),
        ("DIVULGACION", "Reporte obligatorio de Grados y Títulos M1", "SUNEDU", "Registro Nacional de Grados y Títulos", "Obligación legal Ley 30220", "05.01 Secretaría General", False, "Perú", ["Identidad", "Títulos"], eipd_ids[2]),
        ("TRANSFERENCIA_INTERNACIONAL", "Movilidad académica y becas internacionales E6", "Universidades en convenio (España / Chile)", "Intercambio estudiantil", "Ejecución contractual / Consentimiento", "04.03 Cooperación", True, "España", ["Identidad", "Notas"], eipd_ids[2]),
        ("TRANSFERENCIA_INTERNACIONAL", "Indexación científica en repositorios M3", "CONCYTEC / Repositorios Internacionales", "Visibilidad científica", "Interés público / Consentimiento", "06.12 VRI", True, "EE.UU.", ["Identidad", "Publicaciones"], eipd_ids[1]),
        ("RECOLECCION", "Ficha médica preventiva anual Bienestar M2", "06.04.03 Salud / Centros en convenio", "Salud preventiva estudiantil", "Consentimiento escrito Art. 13.5", "06.04.03 Salud", False, "Perú", ["Salud", "Identidad"], eipd_ids[1]),
    ]
    for otype, desc, recip, purp, lbasis, resp, xborder, country, cats, aid in ops:
        cur.execute(
            """
            INSERT INTO demo.core_personaldataoperation (
                operation_type, occurred_at, description, recipient, purpose, legal_basis,
                responsible, is_cross_border, destination_country, data_categories_involved,
                annulment_reason, created_at, assessment_id, created_by_id
            ) VALUES (%s, NOW(), %s, %s, %s, %s, %s, %s, %s, %s::jsonb, '', NOW(), %s, %s);
            """,
            (otype, desc, recip, purp, lbasis, resp, xborder, country, json.dumps(cats), aid, uid),
        )

    # 9. Brechas PII (3), Solicitudes ARCO-P (3), Auditorías (2) y Capacitaciones (2)
    incidents = [
        ("INC-PIMS-2026-01", "A", "C", "Envío erróneo de padrón socioeconómico en Bienestar (M2)", "Adjunto enviado a destinatario interno equivocado.", 18, "Correo institucional"),
        ("INC-PIMS-2026-02", "M", "R", "Exposición temporal de enlace de CVs en Bolsa de Trabajo (M2)", "Permiso temporal público en carpeta de CVs.", 12, "Portal Egresados"),
        ("INC-PIMS-2026-03", "M", "E", "Formulario INFOUNSA sin HSTS estricto en subdominio legacy (M4)", "Subdominio antiguo sin redirección HTTPS.", 0, "Web INFOUNSA"),
    ]
    for icode, sev, st, title, desc, n_aff, sysname in incidents:
        cur.execute(
            """
            INSERT INTO demo.core_incident (
                created_at, updated_at, is_deleted, incident_code, involves_personal_data,
                incident_date, incident_type, status, severity, title, description,
                reported_by, assigned_to, affected_data_types, num_affected_subjects,
                compromised_system, security_measures_adopted, affected_cid, created_by_id
            ) VALUES (NOW(), NOW(), false, %s, true, CURRENT_DATE, 'BP', %s, %s, %s, %s, 'ODP UNSA', '05.03 OTI', '["Identidad","Socioeconómico"]'::jsonb, %s, %s, '["Cifrado","RBAC"]'::jsonb, '["Confidencialidad"]'::jsonb, %s);
            """,
            (icode, st, sev, title, desc, n_aff, sysname, uid),
        )

    arcos = [
        ("ARCO-UNSA-2026-01", "W", "Valeria Sofía", "Quispe Mamani", "72849102", "O", "Solicitud de cambio a método carné sin biometría en Comedor M2.", "06.04 DBU", "A", 10),
        ("ARCO-UNSA-2026-02", "C", "Carlos Enrique", "Mendoza Apaza", "71234567", "C", "Eliminación de CV del portal Bolsa de Trabajo M2.", "06.04.01 DBU", "P", 10),
        ("ARCO-UNSA-2026-03", "M", "Lucía Fernanda", "Paredes Quispe", "70000101", "A", "Copia de tratamientos y cesiones registradas en INFOUNSA M4.", "06.05 INFOUNSA", "R", 20),
    ]
    for ccode, chan, fn, ln, dni, rtype, desc, resp, st, sla in arcos:
        cur.execute(
            """
            INSERT INTO demo.core_arcorequest (
                created_at, updated_at, is_deleted, case_code, channel,
                applicant_first_names, applicant_last_names, applicant_doc_type, applicant_doc_number,
                applicant_email, has_representative, right_type, description, responsible,
                priority, status, reception_datetime, sla_days, created_by_id
            ) VALUES (NOW(), NOW(), false, %s, %s, %s, %s, 'DNI', %s, %s, false, %s, %s, %s, 'A', %s, NOW(), %s, %s);
            """,
            (ccode, chan, fn, ln, dni, f"{dni}@unsa.edu.pe", rtype, desc, resp, st, sla, uid),
        )

    cur.execute(
        """
        INSERT INTO demo.core_audit (created_at, updated_at, is_deleted, audit_code, audit_type, name, scope, objective, start_date, end_date, lead_auditor, status, progress, created_by_id)
        VALUES
        (NOW(), NOW(), false, 'AUD-PIMS-2026-01', 'I', 'Auditoría Interna de Consentimiento y Avisos Art. 18', 'Procesos M1, M2, M4, E6 y S5', 'Verificar conformidad con Ley 29733 e ISO 27701:2025', CURRENT_DATE - 10, CURRENT_DATE + 5, 'Auditor PIMS UNSA', 'E', 75, %s),
        (NOW(), NOW(), false, 'AUD-PIMS-2026-02', 'I', 'Auditoría de Encargados DPA (Tabla A.2) y ARCO-P', 'Proveedores biométricos y Bolsa de Trabajo', 'Validar cláusulas Tabla A.2 y plazos ARCO', CURRENT_DATE + 15, CURRENT_DATE + 30, 'ODP UNSA', 'P', 10, %s);
        """,
        (uid, uid),
    )

    cur.execute(
        """
        INSERT INTO demo.core_training (created_at, updated_at, is_deleted, training_code, area, title, description, presenter, min_score, start_date, end_date, status, created_by_id)
        VALUES
        (NOW(), NOW(), false, 'CAP-PIMS-2026-01', 'OTI y DSA', 'Taller Ley N.° 29733 y Privacidad desde el Diseño (ISO 27701)', 'Capacitación técnica para equipos de desarrollo y registro académico.', 'ODP UNSA', 14.0, CURRENT_DATE - 5, CURRENT_DATE + 10, 'A', %s),
        (NOW(), NOW(), false, 'CAP-PIMS-2026-02', 'Mesa de Partes y Bienestar', 'Atención de Derechos ARCO-P y Protección de Datos Sensibles', 'Protocolo operativo para recepción FUT y comedor universitario.', 'Secretaría General / ODP', 14.0, CURRENT_DATE + 2, CURRENT_DATE + 20, 'P', %s);
        """,
        (uid, uid),
    )

    conn.commit()
    cur.close()
    conn.close()

    # 10. Poblar las 39 instancias UNSA (15 llenadas en 'R' + 24 borradores en 'B') en PostgreSQL + SQLite
    by_slug = {t["slug"]: t for t in templates}
    matched_slugs = {}
    for fpath in sorted(unsa_dir.iterdir()):
        if not (fpath.is_file() and fpath.suffix.lower() in (".docx", ".xlsx") and not fpath.name.startswith("~$")):
            continue
        for prefix, slug in UNSA_PREFIX_TO_SLUG.items():
            if fpath.name.startswith(prefix) and slug in by_slug:
                matched_slugs[slug] = fpath
                break

    engine = PimsTemplateEngine(instances_root=Path(settings.PIMS_INSTANCES_DIR))
    r_count, b_count = 0, 0
    for t in templates:
        slug = t["slug"]
        code = f"UNSA-27701-{int(t['id']):02d}"
        if slug in matched_slugs:
            fpath = matched_slugs[slug]
            scan = scan_unfilled_placeholders(str(fpath))
            md_content = _read_md(unsa_dir, f"{fpath.stem}.md", "")
            TemplateInstanceRepo.upsert({
                "template_id": t["id"],
                "instance_code": code,
                "status": "R",
                "version": 1.0,
                "pims_role_applied": "CONTROLLER",
                "unresolved_placeholders": scan.get("placeholders", []),
                "completeness_pct": 100.0 if scan.get("count", 0) == 0 else max(60.0, 100.0 - scan.get("count", 0) * 2.0),
                "rendered_md_content": md_content[:45000],
                "office_file_path": str(fpath),
                "office_file_sha256": _sha256(fpath.name),
            })
            r_count += 1
        else:
            res = engine.instantiate(
                template_slug=slug,
                org_profile=profile,
                instance_code=code,
                version="0.1",
                status="B",
                strip_template_notes=False,
                persist_files=True,
            )
            TemplateInstanceRepo.upsert({
                "template_id": t["id"],
                "instance_code": code,
                "status": "B",
                "version": 0.1,
                "pims_role_applied": "CONTROLLER",
                "resolved_variables": res.get("resolved_variables") or {},
                "unresolved_placeholders": res.get("unresolved_placeholders") or [],
                "completeness_pct": float(res.get("completeness_pct") or 0.0),
                "rendered_md_content": res.get("rendered_md_content") or "",
                "office_file_path": res.get("office_file_path") or "",
                "office_file_sha256": res.get("office_file_sha256") or "",
            })
            b_count += 1

    return {
        "processes": len(processes),
        "documents": len(documents),
        "assets": len(assets),
        "consents": len(records),
        "objectives": len(objectives),
        "risks": len(risks),
        "eipds": len(eipds),
        "operations": len(ops),
        "incidents": len(incidents),
        "arcos": len(arcos),
        "instances_R": r_count,
        "instances_B": b_count,
    }


if __name__ == "__main__":
    print("UNSA Master Population Summary:", populate_all())
