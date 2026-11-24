import sys
import os
import json
from datetime import datetime

GESTITEL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVER_DIR = os.path.join(GESTITEL_ROOT, "server")
sys.path.insert(0, SERVER_DIR)
from app import main as server

OUT_SQL = os.path.join(GESTITEL_ROOT, "database", "seeders", "02_unsa_seeds.sql")

def sql_str(val):
    if val is None:
        return "NULL"
    if isinstance(val, bool):
        return "TRUE" if val else "FALSE"
    if isinstance(val, (int, float)):
        return str(val)
    if isinstance(val, (dict, list)):
        s = json.dumps(val, ensure_ascii=False)
        return "'" + s.replace("'", "''") + "'::jsonb"
    s = str(val)
    return "'" + s.replace("'", "''") + "'"

lines = []
lines.append("-- ==========================================================")
lines.append("-- UNSA Seed Data for GESTITEL (PostgreSQL demo schema)")
lines.append("-- ==========================================================\n")
lines.append("SET search_path TO demo, public;\n")

# 1. Base users
lines.append("""
-- 1. Base user grupob7 (id=1)
INSERT INTO public.auth_user (id, password, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined)
VALUES (1, 'pbkdf2_sha256$870000$gestitel$unsa2026', true, 'grupob7', 'Grupo', 'B7', 'grupob7@unsa.edu.pe', true, true, NOW())
ON CONFLICT (id) DO NOTHING;

INSERT INTO demo.auth_user (id, password, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined)
VALUES (1, 'pbkdf2_sha256$870000$gestitel$unsa2026', true, 'grupob7', 'Grupo', 'B7', 'grupob7@unsa.edu.pe', true, true, NOW())
ON CONFLICT (id) DO NOTHING;
""")

# 2. Processes
lines.append("-- 2. Processes (demo.core_process)")
for p in server.processes_db:
    p_id = p.get("id")
    p_code = sql_str(p.get("code"))
    p_name = sql_str(p.get("name"))
    p_type = sql_str(p.get("type", "O"))
    p_area = sql_str(p.get("area", "UNSA"))
    p_resp = sql_str(p.get("responsible", "Responsable"))
    p_obj = sql_str(p.get("objective", ""))
    p_status = sql_str(p.get("status", "A"))
    lines.append(f"""INSERT INTO demo.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id)
VALUES ({p_id}, NOW(), NOW(), false, NULL, {p_code}, {p_name}, {p_type}, {p_area}, {p_resp}, {p_obj}, {p_status}, 1)
ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name, objective = EXCLUDED.objective, responsible = EXCLUDED.responsible, area = EXCLUDED.area;""")
lines.append("SELECT setval('demo.core_process_id_seq', (SELECT COALESCE(max(id), 1) FROM demo.core_process));\n")

# 3. Assets
lines.append("-- 3. Assets (demo.core_asset)")
for a in server.assets_db:
    a_id = a.get("id")
    a_code = sql_str(a.get("code"))
    a_name = sql_str(a.get("name"))
    a_desc = sql_str(a.get("description", ""))
    a_owner = sql_str(a.get("owner", ""))
    a_cust = sql_str(a.get("custodians", ""))
    a_loc = sql_str(a.get("location", ""))
    a_is_data = sql_str(a.get("is_data_asset", False))
    a_cat = sql_str(a.get("category", "Software"))
    a_class = sql_str(a.get("classification", "Confidencial"))
    a_freq = sql_str(a.get("usage_frequency", "Diario"))
    a_c = sql_str(str(a.get("confidentiality", "2")))
    a_i = sql_str(str(a.get("integrity", "2")))
    a_d = sql_str(str(a.get("availability", "2")))
    a_wc = sql_str(a.get("weight_confidentiality", 1.0))
    a_wi = sql_str(a.get("weight_integrity", 1.0))
    a_wd = sql_str(a.get("weight_availability", 1.0))
    a_val = sql_str(a.get("cid_score", a.get("asset_value", 2.0)))
    a_method = sql_str(a.get("cid_method", "A"))
    a_datacat = sql_str(a.get("data_categories", ["Identificación", "Académico"]))
    a_pii = sql_str(a.get("pii_controls", ["Cifrado", "Control de Acceso"]))
    a_legal = sql_str(a.get("legal_basis", "Obligación Legal (Ley N° 30220)"))
    a_third = sql_str(a.get("third_party_transfer", False))
    a_nat = sql_str(a.get("national_transfers", []))
    a_cross = sql_str(a.get("cross_border_flow", False))
    a_intl = sql_str(a.get("international_flows", []))
    a_proc_id = a.get("process")
    a_proc_id_sql = str(a_proc_id) if a_proc_id else "NULL"
    
    lines.append(f"""INSERT INTO demo.core_asset (id, created_at, updated_at, is_deleted, deleted_at, code, name, description, owner, custodians, location, is_data_asset, category, classification, usage_frequency, confidentiality, integrity, availability, weight_confidentiality, weight_integrity, weight_availability, asset_value, cid_method, data_categories, pii_controls, legal_basis, third_party_transfer, national_transfers, cross_border_flow, international_flows, process_id, created_by_id)
VALUES ({a_id}, NOW(), NOW(), false, NULL, {a_code}, {a_name}, {a_desc}, {a_owner}, {a_cust}, {a_loc}, {a_is_data}, {a_cat}, {a_class}, {a_freq}, {a_c}, {a_i}, {a_d}, {a_wc}, {a_wi}, {a_wd}, {a_val}, {a_method}, {a_datacat}, {a_pii}, {a_legal}, {a_third}, {a_nat}, {a_cross}, {a_intl}, {a_proc_id_sql}, 1)
ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name, asset_value = EXCLUDED.asset_value, confidentiality = EXCLUDED.confidentiality, integrity = EXCLUDED.integrity, availability = EXCLUDED.availability;""")
lines.append("SELECT setval('demo.core_asset_id_seq', (SELECT COALESCE(max(id), 1) FROM demo.core_asset));\n")

# 4. Documents
lines.append("-- 4. Documents (demo.core_document)")
for d in server.documents_db:
    d_id = d.get("id")
    d_code = sql_str(d.get("code"))
    d_name = sql_str(d.get("name"))
    d_cat = sql_str(d.get("category", "Política"))
    d_ver = sql_str(float(d.get("current_version", 1.0)))
    d_status = sql_str(d.get("status", "V"))
    d_resp = sql_str(d.get("responsible", "DPO UNSA"))
    d_file = sql_str(d.get("file", ""))
    lines.append(f"""INSERT INTO demo.core_document (id, created_at, updated_at, is_deleted, deleted_at, code, current_version, name, category, status, responsible, created_by_id)
VALUES ({d_id}, NOW(), NOW(), false, NULL, {d_code}, {d_ver}, {d_name}, {d_cat}, {d_status}, {d_resp}, 1)
ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name, current_version = EXCLUDED.current_version;""")
    
    # Document version
    lines.append(f"""INSERT INTO demo.core_documentversion (id, created_at, updated_at, is_deleted, deleted_at, version, file, change_summary, created_by_id, document_id)
VALUES ({d_id}, NOW(), NOW(), false, NULL, {d_ver}, {d_file}, 'Versión vigente aprobada', 1, {d_id})
ON CONFLICT (id) DO NOTHING;""")

lines.append("SELECT setval('demo.core_document_id_seq', (SELECT COALESCE(max(id), 1) FROM demo.core_document));")
lines.append("SELECT setval('demo.core_documentversion_id_seq', (SELECT COALESCE(max(id), 1) FROM demo.core_documentversion));\n")

# 5. Consents
lines.append("-- 5. Consents (demo.core_consent)")
consents_sample = [
    {
        "id": 1,
        "consent_code": "CONS-UNSA-0001",
        "data_subject_id": "72345678",
        "data_subject_name": "Jean Carlo Quispe Mamani",
        "email": "jquispemam@unsa.edu.pe",
        "phone": "959123456",
        "purpose": "Tratamiento de plantilla dactilar biométrica para control de raciones en el Comedor Universitario.",
        "purpose_category": "Bienestar Universitario",
        "legal_basis": "Consentimiento Explícito (ISO 27701 7.2.2)",
        "privacy_notice_version": "v2.0",
        "capture_method": "D",
        "status": "O",
        "observations": "Firma electrónica registrada en tablet del Comedor."
    },
    {
        "id": 2,
        "consent_code": "CONS-UNSA-0002",
        "data_subject_id": "73456789",
        "data_subject_name": "Valeria Nicole Ramos Flores",
        "email": "vramosf@unsa.edu.pe",
        "phone": "958765432",
        "purpose": "Compartición de CV, récord académico y datos de contacto con empresas empleadoras aliadas.",
        "purpose_category": "Empleabilidad y Egresados",
        "legal_basis": "Consentimiento Libre (ISO 27701 7.2.2)",
        "privacy_notice_version": "v1.1",
        "capture_method": "W",
        "status": "O",
        "observations": "Aceptado a través de portal web de Bolsa de Trabajo."
    },
    {
        "id": 3,
        "consent_code": "CONS-UNSA-0003",
        "data_subject_id": "71239845",
        "data_subject_name": "Diego Alonso Mendoza Pinto",
        "email": "dmendozap@unsa.edu.pe",
        "phone": "954321987",
        "purpose": "Publicación de tesis de grado e investigación en acceso abierto en el Repositorio Institucional.",
        "purpose_category": "Biblioteca e Investigación",
        "legal_basis": "Consentimiento Informado",
        "privacy_notice_version": "v1.0",
        "capture_method": "P",
        "status": "O",
        "observations": "Autorización firmada físicamente en Biblioteca Central."
    },
    {
        "id": 4,
        "consent_code": "CONS-UNSA-0004",
        "data_subject_id": "29456123",
        "data_subject_name": "Ing. Walter Fernandez Arce",
        "email": "wfernandez@unsa.edu.pe",
        "phone": "959887766",
        "purpose": "Ficha médica y psicológica anual del personal docente para salud ocupacional.",
        "purpose_category": "Salud Ocupacional",
        "legal_basis": "Obligación Legal / Consentimiento Expreso",
        "privacy_notice_version": "v1.2",
        "capture_method": "D",
        "status": "O",
        "observations": "Evaluación médica periódica 2026."
    },
    {
        "id": 5,
        "consent_code": "CONS-UNSA-0005",
        "data_subject_id": "74561230",
        "data_subject_name": "Camila Sofia Torres Vargas",
        "email": "ctorresv@unsa.edu.pe",
        "phone": "951122334",
        "purpose": "Grabación en vídeo de sesiones prácticas virtuales y retransmisión académica.",
        "purpose_category": "Enseñanza Virtual",
        "legal_basis": "Consentimiento Revocable",
        "privacy_notice_version": "v1.0",
        "capture_method": "W",
        "status": "R",
        "observations": "Revocado formalmente a solicitud de la alumna."
    }
]

for c in consents_sample:
    c_id = c["id"]
    c_code = sql_str(c["consent_code"])
    c_subj_id = sql_str(c["data_subject_id"])
    c_subj_name = sql_str(c["data_subject_name"])
    c_email = sql_str(c["email"])
    c_phone = sql_str(c["phone"])
    c_purpose = sql_str(c["purpose"])
    c_cat = sql_str(c["purpose_category"])
    c_legal = sql_str(c["legal_basis"])
    c_notice = sql_str(c["privacy_notice_version"])
    c_method = sql_str(c["capture_method"])
    c_status = sql_str(c["status"])
    c_obs = sql_str(c["observations"])
    lines.append(f"""INSERT INTO demo.core_consent (id, created_at, updated_at, is_deleted, deleted_at, consent_code, data_subject_id, data_subject_name, email, phone, purpose, purpose_category, legal_basis, privacy_notice_version, capture_method, granted_at, status, observations, created_by_id)
VALUES ({c_id}, NOW(), NOW(), false, NULL, {c_code}, {c_subj_id}, {c_subj_name}, {c_email}, {c_phone}, {c_purpose}, {c_cat}, {c_legal}, {c_notice}, {c_method}, NOW(), {c_status}, {c_obs}, 1)
ON CONFLICT (id) DO UPDATE SET status = EXCLUDED.status, observations = EXCLUDED.observations;""")
lines.append("SELECT setval('demo.core_consent_id_seq', (SELECT COALESCE(max(id), 1) FROM demo.core_consent));\n")

# 6. ARCO-P
lines.append("-- 6. ARCO-P (demo.core_arcorequest)")
for r in server.arcop_db:
    r_id = r.get("id")
    r_code = sql_str(r.get("case_code", f"ARCO-2026-{r_id:04d}"))
    r_chan = sql_str(r.get("channel", "W"))
    r_fn = sql_str(r.get("applicant_first_names", "Luis Guillermo"))
    r_ln = sql_str(r.get("applicant_last_names", "Luque Condori"))
    r_dtype = sql_str(r.get("applicant_doc_type", "DNI"))
    r_dnum = sql_str(r.get("applicant_doc_number", "71459953"))
    r_addr = sql_str(r.get("applicant_address", "Arequipa"))
    r_dist = sql_str(r.get("applicant_district", "Arequipa"))
    r_prov = sql_str(r.get("applicant_province", "Melgar"))
    r_dep = sql_str(r.get("applicant_department", "Arequipa"))
    r_email = sql_str(r.get("applicant_email", "lluquecon@unsa.edu.pe"))
    r_mob = sql_str(r.get("applicant_mobile", "951923002"))
    r_rtype = sql_str(r.get("right_type", "A"))
    r_treat = sql_str(r.get("treatment", "Comedor Universitario"))
    r_desc = sql_str(r.get("description", "Solicitud de acceso"))
    r_resp = sql_str(r.get("responsible", "DPO UNSA"))
    r_prio = sql_str(r.get("priority", "M"))
    r_stat = sql_str(r.get("status", "R"))
    lines.append(f"""INSERT INTO demo.core_arcorequest (id, created_at, updated_at, is_deleted, deleted_at, case_code, channel, applicant_first_names, applicant_last_names, applicant_doc_type, applicant_doc_number, applicant_address, applicant_district, applicant_province, applicant_department, applicant_email, applicant_mobile, right_type, treatment, description, responsible, priority, status, reception_datetime, has_representative, created_by_id)
VALUES ({r_id}, NOW(), NOW(), false, NULL, {r_code}, {r_chan}, {r_fn}, {r_ln}, {r_dtype}, {r_dnum}, {r_addr}, {r_dist}, {r_prov}, {r_dep}, {r_email}, {r_mob}, {r_rtype}, {r_treat}, {r_desc}, {r_resp}, {r_prio}, {r_stat}, NOW(), false, 1)
ON CONFLICT (id) DO UPDATE SET status = EXCLUDED.status;""")
lines.append("SELECT setval('demo.core_arcorequest_id_seq', (SELECT COALESCE(max(id), 1) FROM demo.core_arcorequest));\n")

# 7. Audits
lines.append("-- 7. Audits (demo.core_audit)")
for au in server.audits_db:
    au_id = au.get("id")
    au_code = sql_str(au.get("audit_code", f"AUD-2026-{au_id:03d}"))
    au_type = sql_str(au.get("audit_type", "I"))
    au_name = sql_str(au.get("name", "Auditoría Interna SGSI/PIMS 2026"))
    au_scope = sql_str(au.get("scope", "Comedor, SGA, Biblioteca y Data Center UNSA"))
    au_obj = sql_str(au.get("objective", "Evaluar cumplimiento normativo ISO 27001 e ISO 27701"))
    au_lead = sql_str(au.get("lead_auditor", "DPO / Auditor B7"))
    au_stat = sql_str(au.get("status", "P"))
    au_prog = sql_str(au.get("progress", 25))
    lines.append(f"""INSERT INTO demo.core_audit (id, created_at, updated_at, is_deleted, deleted_at, audit_code, audit_type, name, scope, objective, lead_auditor, status, progress, created_by_id)
VALUES ({au_id}, NOW(), NOW(), false, NULL, {au_code}, {au_type}, {au_name}, {au_scope}, {au_obj}, {au_lead}, {au_stat}, {au_prog}, 1)
ON CONFLICT (id) DO UPDATE SET progress = EXCLUDED.progress, status = EXCLUDED.status;""")
lines.append("SELECT setval('demo.core_audit_id_seq', (SELECT COALESCE(max(id), 1) FROM demo.core_audit));\n")

# 8. Incidents
lines.append("-- 8. Incidents (demo.core_incident)")
for inc in server.incidents_db:
    inc_id = inc.get("id")
    inc_code = sql_str(inc.get("incident_code", f"INC-2026-{inc_id:03d}"))
    inc_title = sql_str(inc.get("title", "Alerta de Seguridad"))
    inc_desc = sql_str(inc.get("description", "Descripción del incidente"))
    inc_rep = sql_str(inc.get("reported_by", "Operador SOC UNSA"))
    inc_ass = sql_str(inc.get("assigned_to", "Equipo de Respuesta B7"))
    inc_type = sql_str(inc.get("incident_type", "OT"))
    inc_stat = sql_str(inc.get("status", "C"))
    inc_sev = sql_str(inc.get("severity", "L"))
    inc_imp = sql_str(inc.get("impact", "L"))
    inc_inv = sql_str(inc.get("involves_personal_data", False))
    inc_dt = sql_str(inc.get("affected_data_types", []))
    inc_sec = sql_str(inc.get("security_measures_adopted", []))
    inc_cid = sql_str(inc.get("affected_cid", []))
    lines.append(f"""INSERT INTO demo.core_incident (id, created_at, updated_at, is_deleted, deleted_at, incident_code, title, description, reported_by, assigned_to, incident_type, status, severity, impact, involves_personal_data, affected_data_types, security_measures_adopted, affected_cid, incident_date, created_by_id)
VALUES ({inc_id}, NOW(), NOW(), false, NULL, {inc_code}, {inc_title}, {inc_desc}, {inc_rep}, {inc_ass}, {inc_type}, {inc_stat}, {inc_sev}, {inc_imp}, {inc_inv}, {inc_dt}, {inc_sec}, {inc_cid}, CURRENT_DATE, 1)
ON CONFLICT (id) DO UPDATE SET status = EXCLUDED.status, severity = EXCLUDED.severity;""")
lines.append("SELECT setval('demo.core_incident_id_seq', (SELECT COALESCE(max(id), 1) FROM demo.core_incident));\n")

# 9. Trainings
lines.append("-- 9. Trainings (demo.core_training)")
for tr in server.trainings_db:
    tr_id = tr.get("id")
    tr_code = sql_str(f"CAP-UNSA-{tr_id:03d}")
    tr_title = sql_str(tr.get("title"))
    tr_desc = sql_str(tr.get("description", ""))
    tr_pres = sql_str(tr.get("instructor", "DPO UNSA"))
    tr_area = sql_str("DUIT / Seguridad de la Información")
    tr_dur = sql_str(f"{tr.get('duration_hours', 4)} horas")
    tr_stat = sql_str("C" if tr.get("status") == "Completada" else "A")
    lines.append(f"""INSERT INTO demo.core_training (id, created_at, updated_at, is_deleted, deleted_at, training_code, area, title, description, presenter, min_score, status, duration, created_by_id)
VALUES ({tr_id}, NOW(), NOW(), false, NULL, {tr_code}, {tr_area}, {tr_title}, {tr_desc}, {tr_pres}, 14.0, {tr_stat}, {tr_dur}, 1)
ON CONFLICT (id) DO NOTHING;""")
lines.append("SELECT setval('demo.core_training_id_seq', (SELECT COALESCE(max(id), 1) FROM demo.core_training));\n")

# 10. Risk Period
lines.append("""-- 10. Risk Period (demo.core_riskperiod)
INSERT INTO demo.core_riskperiod (id, created_at, updated_at, is_deleted, deleted_at, name, start_date, end_date, status, is_active, description, snapshot_risk_ranges, created_by_id)
VALUES (1, NOW(), NOW(), false, NULL, 'Periodo Anual 2026 - UNSA', '2026-01-01', '2026-12-31', 'A', true, 'Evaluación y tratamiento integral de riesgos SGSI/PIMS 2026', '[]'::jsonb, 1)
ON CONFLICT (id) DO NOTHING;
SELECT setval('demo.core_riskperiod_id_seq', (SELECT COALESCE(max(id), 1) FROM demo.core_riskperiod));
""")

with open(OUT_SQL, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Generated {OUT_SQL} successfully ({len(lines)} lines).")
