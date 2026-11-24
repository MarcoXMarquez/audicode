"""
Comprehensive Test Suite for the Consent Engine (Fase 2C)
Tests:
- verifier.py (literal classification, forbidden words, downgrade to 'Sin evidencia')
- rules.py (deterministic coverage of R-001 through R-018)
- audit_gate.py (AuditVerdict, scoring, observations, history logging)
- gestitel_templates.py (lossless roundtrip for 4 official templates)
- router.py:
    * exact titular query for 'AVISO-EMPLEO-v1.3' -> 'Carlos Eduardo Mendoza Cornejo'
    * fuzzy modification for 'ria Sofía Quispe Mamani' (DNI-72849102) -> status 'N'
    * process determination for PROC-UNSA-01 and PROC-UNSA-02
- llm_provider.py (adapters and deterministic fallback)
"""
import os
import pytest
from datetime import date

from audicode.features.consent_engine.normalize import norm, strip_accents
from audicode.features.consent_engine.verifier import clasificar_cita, contiene_prohibidas, verificar_afirmacion
from audicode.features.consent_engine.gestitel_templates import (
    DOCUMENT_COLS, PROCESS_COLS, ASSET_COLS, CONSENT_COLS,
    parse_template_xlsx, export_template_xlsx
)
from audicode.features.consent_engine.schemas import TitularData, TratamientoData, EvidenciaData, ConsentRecord
from audicode.features.consent_engine.rules import (
    check_r001_finalidad_vacia_o_generica,
    check_r002_expirado_activo,
    check_r003_revocado_sin_justificacion,
    check_r004_evidencia_invalida,
    check_r005_fechas_incoherentes,
    check_r006_aviso_inexistente,
    check_r007_menor_sin_representante,
    check_r008_duplicado_contradictorio,
    check_r009_captura_web_sin_ip_ni_url,
    check_r010_datos_sensibles_sin_consentimiento_expreso,
    check_r011_casilla_premarcada,
    check_r012_consentimiento_agrupado_con_terminos,
    check_r013_revocacion_asimetrica,
    check_r014_aviso_sin_elementos_minimos,
    check_r015_dpa_sin_clausulas_minimas,
    check_r016_sobre_consentimiento,
    check_r017_transicion_sin_historial,
    check_r018_aviso_borrador_u_obsoleto,
    run_all_consent_rules
)
from audicode.features.consent_engine.backends import LocalSQLiteBackend
from audicode.features.consent_engine.audit_gate import execute_audit_gate
from audicode.features.consent_engine.router import route_request
from audicode.features.consent_engine.llm_provider import get_llm_adapter, RulesOnlyAdapter

# -----------------------------------------------------------------------------
# 1. PRUEBAS DE VERIFICADOR Y CITAS LITERALES
# -----------------------------------------------------------------------------

def test_norm():
    raw = "  Texto con   Marcas *Negrita* y `Código` | Columna: Valor  "
    n = norm(raw)
    assert "*" not in n
    assert "`" not in n
    assert "|" not in n
    assert "  " not in n
    assert "negrita" in n

def test_verifier_citas():
    catalog = {
        "DOC-01": "La Universidad Nacional de San Agustín trata datos para el servicio de comedor.",
        "DOC-02": "El titular podrá revocar su consentimiento en cualquier momento sin efectos retroactivos."
    }
    # Literal simple
    c1 = clasificar_cita("Universidad Nacional de San Agustín", "DOC-01", catalog)
    assert c1 == "literal"

    # Literal con elipsis (...)
    c2 = clasificar_cita("La Universidad ... trata datos ... comedor.", "DOC-01", catalog)
    assert c2 == "literal"

    # Cita que pertenece a otro documento
    c3 = clasificar_cita("revocar su consentimiento en cualquier momento", "DOC-01", catalog)
    assert c3 == "literal_en_otro_doc"

    # Documento inexistente en catálogo
    c4 = clasificar_cita("Cualquier texto", "DOC-FANTASMA", catalog)
    assert c4 == "documento_inexistente"

    # No literal (alucinación)
    c5 = clasificar_cita("La entidad certifica pleno cumplimiento legal y técnico", "DOC-01", catalog)
    assert c5 == "no_literal"

def test_verifier_prohibidas_y_degradacion():
    catalog = {"DOC-01": "Texto base institucional sobre comedores."}

    # Frase prohibida: pretende certificar
    af1 = "La entidad certifica el cumplimiento pleno de la norma."
    assert contiene_prohibidas(af1) is True
    res1 = verificar_afirmacion(af1, "Texto base institucional", "DOC-01", catalog)
    assert res1["resultado"] == "Sin evidencia"
    assert res1["es_valida"] is False

    # Cita no literal: debe degradar a Sin evidencia
    af2 = "La entidad trata datos adecuadamente."
    res2 = verificar_afirmacion(af2, "Cita inventada que no existe en el texto", "DOC-01", catalog)
    assert res2["resultado"] == "Sin evidencia"

    # Afirmación correcta con cita literal
    af3 = "Se informa sobre el tratamiento en comedores."
    res3 = verificar_afirmacion(af3, "Texto base institucional sobre comedores", "DOC-01", catalog)
    assert res3["resultado"] == "Conforme"
    assert res3["es_valida"] is True

# -----------------------------------------------------------------------------
# 2. PRUEBAS DE LAS 18 REGLAS DETERMINISTAS
# -----------------------------------------------------------------------------

def test_rule_r001_finalidad():
    # Finalidad vacía o genérica
    f1 = check_r001_finalidad_vacia_o_generica({"purpose": "fines varios"})
    assert f1 is not None and f1.rule_id == "R-001"
    # Finalidad legítima
    f2 = check_r001_finalidad_vacia_o_generica({"purpose": "Acceso al Comedor Universitario y control nutricional 2026-B"})
    assert f2 is None

def test_rule_r002_expirado():
    today = date(2026, 6, 1)
    f = check_r002_expirado_activo({"status": "O", "expires_at": "2026-05-01"}, current_date=today)
    assert f is not None and f.rule_id == "R-002"
    f_ok = check_r002_expirado_activo({"status": "O", "expires_at": "2026-12-31"}, current_date=today)
    assert f_ok is None

def test_rule_r003_revocado():
    f = check_r003_revocado_sin_justificacion({"status": "R", "revoked_at": None, "observations": ""})
    assert f is not None and f.rule_id == "R-003"
    f_ok = check_r003_revocado_sin_justificacion({"status": "R", "revoked_at": "2026-04-01", "observations": "Solicitud de revocación"})
    assert f_ok is None

def test_rule_r004_hash():
    f_bad = check_r004_evidencia_invalida({"status": "O", "evidence_hash": "hash_corto_invalido"})
    assert f_bad is not None and f_bad.rule_id == "R-004"
    valid_hash = "a" * 64
    f_ok = check_r004_evidencia_invalida({"status": "O", "evidence_hash": valid_hash})
    assert f_ok is None

def test_rule_r005_fechas_incoherentes():
    f = check_r005_fechas_incoherentes({"granted_at": "2026-05-01", "expires_at": "2026-04-01"})
    assert f is not None and f.rule_id == "R-005"
    f_ok = check_r005_fechas_incoherentes({"granted_at": "2026-03-01", "expires_at": "2026-12-31"})
    assert f_ok is None

def test_rule_r006_aviso_inexistente():
    f = check_r006_aviso_inexistente({"privacy_notice_version": "AVISO-INEXISTENTE"}, ["POL-UNSA-BIEN-v2.0"])
    assert f is not None and f.rule_id == "R-006"
    f_ok = check_r006_aviso_inexistente({"privacy_notice_version": "POL-UNSA-BIEN-v2.0"}, ["POL-UNSA-BIEN-v2.0"])
    assert f_ok is None

def test_rule_r007_menor():
    f_bad = check_r007_menor_sin_representante({"is_minor": True, "representative_name": "", "representative_dni": ""})
    assert f_bad is not None and f_bad.rule_id == "R-007"
    f_ok = check_r007_menor_sin_representante({"is_minor": True, "representative_name": "Juan Perez Padre", "representative_dni": "12345678"})
    assert f_ok is None

def test_rule_r008_duplicado():
    c1 = {"consent_code": "C1", "data_subject_id": "70000001", "process": "P1", "status": "O"}
    c2 = {"consent_code": "C2", "data_subject_id": "70000001", "process": "P1", "status": "N"}
    f = check_r008_duplicado_contradictorio(c1, [c2])
    assert f is not None and f.rule_id == "R-008"

def test_rule_r009_web():
    f = check_r009_captura_web_sin_ip_ni_url({"capture_method": "W", "ip_address": "", "evidence_url": ""})
    assert f is not None and f.rule_id == "R-009"
    f_ok = check_r009_captura_web_sin_ip_ni_url({"capture_method": "W", "ip_address": "190.119.180.1", "evidence_url": ""})
    assert f_ok is None

def test_rule_r010_biometria():
    f = check_r010_datos_sensibles_sin_consentimiento_expreso({"purpose": "Tratamiento biométrico", "status": "N"})
    assert f is not None and f.rule_id == "R-010"

def test_rule_r011_casilla():
    f = check_r011_casilla_premarcada({"observations": "Aceptado mediante casilla premarcada"})
    assert f is not None and f.rule_id == "R-011"

def test_rule_r012_agrupado():
    f = check_r012_consentimiento_agrupado_con_terminos({"observations": "Consentimiento agrupado con terminos generales"})
    assert f is not None and f.rule_id == "R-012"

def test_rule_r013_asimetrica():
    f = check_r013_revocacion_asimetrica({"capture_method": "W", "observations": "revocacion presencial obligatoria"})
    assert f is not None and f.rule_id == "R-013"

def test_rule_r014_aviso_minimos():
    f_bad = check_r014_aviso_sin_elementos_minimos("Aviso sin nada relevante", "AV-01")
    assert f_bad is not None and f_bad.rule_id == "R-014"
    buen_aviso = "UNSA responsable de la finalidad para comensales, destinatarios terceros, banco de datos, negativa facultativa y derechos ARCO."
    f_ok = check_r014_aviso_sin_elementos_minimos(buen_aviso, "AV-02")
    assert f_ok is None

def test_rule_r015_dpa_minimos():
    f_bad = check_r015_dpa_sin_clausulas_minimas("Contrato simple", "DPA-01")
    assert f_bad is not None and f_bad.rule_id == "R-015"
    buen_dpa = ("Instrucciones documentadas, deber de confidencialidad, medidas de seguridad, "
                "autorización de subencargado, asistencia derechos ARCO, devolución o borrado, "
                "auditoría y notificación de brechas en 24h.")
    f_ok = check_r015_dpa_sin_clausulas_minimas(buen_dpa, "DPA-02")
    assert f_ok is None

def test_rule_r016_sobre_consentimiento():
    f = check_r016_sobre_consentimiento({"consent_code": "C-MAT"}, {"code": "PROC-UNSA-01", "name": "Matrícula"})
    assert f is not None and f.rule_id == "R-016"

def test_rule_r017_historial():
    f = check_r017_transicion_sin_historial({"consent_code": "C-REV", "status": "R"}, [])
    assert f is not None and f.rule_id == "R-017"

def test_rule_r018_aviso_borrador():
    doc_records = {"POL-BORRADOR": {"status": "B"}}
    f = check_r018_aviso_borrador_u_obsoleto({"privacy_notice_version": "POL-BORRADOR"}, doc_records)
    assert f is not None and f.rule_id == "R-018"

# -----------------------------------------------------------------------------
# 3. PRUEBAS DE PLANTILLAS Y ROUNDTRIP XLSX
# -----------------------------------------------------------------------------

def test_templates_roundtrip(tmp_path):
    # Generar y parsear cada una de las 4 plantillas
    # 1. Documents (7 cols)
    doc_rows = [{"code": "DOC-TEST", "current_version": "v1.0", "name": "Doc Test", "category": "POLITICA", "status": "A", "responsible": "Resp", "approved_at": "2026-01-01"}]
    doc_file = str(tmp_path / "test_doc.xlsx")
    export_template_xlsx("document", doc_rows, doc_file)
    parsed_docs = parse_template_xlsx(doc_file, "document")
    assert len(parsed_docs) == 1
    assert parsed_docs[0]["code"] == "DOC-TEST"
    assert set(parsed_docs[0].keys()) == set(DOCUMENT_COLS)

    # 2. Process (7 cols)
    proc_rows = [{"code": "PROC-TEST", "name": "Proc Test", "type": "Apoyo", "area": "OTIC", "responsible": "Jefe", "objective": "Obj", "status": "A"}]
    proc_file = str(tmp_path / "test_proc.xlsx")
    export_template_xlsx("process", proc_rows, proc_file)
    parsed_procs = parse_template_xlsx(proc_file, "process")
    assert len(parsed_procs) == 1
    assert parsed_procs[0]["code"] == "PROC-TEST"
    assert set(parsed_procs[0].keys()) == set(PROCESS_COLS)

    # 3. Asset (22 cols)
    asset_rows = [{"process": "PROC-TEST", "name": "Server Test", "is_data_asset": True, "category": "HARDWARE"}]
    asset_file = str(tmp_path / "test_asset.xlsx")
    export_template_xlsx("asset", asset_rows, asset_file)
    parsed_assets = parse_template_xlsx(asset_file, "asset")
    assert len(parsed_assets) == 1
    assert parsed_assets[0]["process"] == "PROC-TEST"
    assert set(parsed_assets[0].keys()) == set(ASSET_COLS)

    # 4. Consent (19 cols)
    consent_rows = [{"consent_code": "CONS-TEST", "data_subject_id": "71829384", "data_subject_name": "Test User", "purpose": "Fin de prueba", "privacy_notice_version": "DOC-TEST", "status": "O", "evidence_hash": "b"*64}]
    consent_file = str(tmp_path / "test_consent.xlsx")
    export_template_xlsx("consent", consent_rows, consent_file)
    parsed_consents = parse_template_xlsx(consent_file, "consent")
    assert len(parsed_consents) == 1
    assert parsed_consents[0]["consent_code"] == "CONS-TEST"
    assert set(parsed_consents[0].keys()) == set(CONSENT_COLS)

# -----------------------------------------------------------------------------
# 4. PRUEBAS DE BACKEND SQLITE, AUDIT GATE Y ROUTER
# -----------------------------------------------------------------------------

@pytest.fixture
def test_backend(tmp_path):
    db_file = str(tmp_path / "test_app.db")
    b = LocalSQLiteBackend(db_path=db_file)
    # Seed minimal baseline
    b.upsert_document({"code": "POL-UNSA-BIEN-v2.0", "current_version": "v2.0", "name": "Politica Bienestar", "category": "POLITICA", "status": "A", "responsible": "Bienestar", "content_md": "Contenido de bienestar comensales."})
    b.upsert_document({"code": "AVISO-EMPLEO-v1.3", "current_version": "v1.3", "name": "Aviso Empleo", "category": "AVISO", "status": "A", "responsible": "Empleabilidad", "content_md": "Contenido de empleo y postulaciones."})
    b.upsert_process({"code": "PROC-UNSA-01", "name": "Matricula", "type": "Misional", "area": "Academica", "responsible": "Director", "objective": "Matricula", "status": "A", "requires_consent": False})
    b.upsert_process({"code": "PROC-UNSA-02", "name": "Comedor Biometrico", "type": "Apoyo", "area": "Bienestar", "responsible": "Director", "objective": "Comedor", "status": "A", "requires_consent": True})

    # Consents
    b.upsert_consent({
        "consent_code": "CONS-2026-UNSA-001",
        "data_subject_id": "72849102",
        "data_subject_name": "Valeria Sofía Quispe Mamani",
        "email": "vquispe@unsa.edu.pe",
        "phone": "958123456",
        "purpose": "Tratamiento de datos personales y biométricos para el acceso al Comedor Universitario y control nutricional 2026-B.",
        "purpose_category": "PROC-UNSA-02",
        "legal_basis": "Consentimiento libre, previo, expreso e informado",
        "privacy_notice_version": "POL-UNSA-BIEN-v2.0",
        "capture_method": "D",
        "granted_at": "2026-03-01",
        "expires_at": "2026-12-31",
        "evidence_type": "DIGITAL",
        "ip_address": "190.119.180.12",
        "observations": "Comedor regular.",
        "status": "O",
        "evidence_hash": "a"*64
    })
    b.upsert_consent({
        "consent_code": "CONS-2026-UNSA-002",
        "data_subject_id": "45192834",
        "data_subject_name": "Carlos Eduardo Mendoza Cornejo",
        "email": "cmendozac@unsa.edu.pe",
        "purpose": "Bolsa de Trabajo e intermediación laboral.",
        "privacy_notice_version": "AVISO-EMPLEO-v1.3",
        "capture_method": "W",
        "granted_at": "2026-03-02",
        "expires_at": "2027-03-02",
        "ip_address": "200.48.74.55",
        "evidence_url": "https://unsa.edu.pe/evidencia",
        "status": "O",
        "evidence_hash": "b"*64
    })
    return b

def test_audit_gate_execution(test_backend):
    valid_consent = test_backend.get_consent_by_code("CONS-2026-UNSA-001")
    verdict, audited = execute_audit_gate(valid_consent, test_backend, persist_history=True)
    assert verdict.status == "CONFORME"
    assert verdict.score == 100.0
    assert "[AUDIT:CONFORME:0F]" in audited["observations"]

    # Con anomalía
    bad_consent = dict(valid_consent)
    bad_consent["consent_code"] = "CONS-BAD"
    bad_consent["evidence_hash"] = "hash_invalido"
    verdict_bad, _ = execute_audit_gate(bad_consent, test_backend, persist_history=False)
    assert verdict_bad.status == "BLOQUEADO"
    assert any(f.rule_id == "R-004" for f in verdict_bad.findings)

def test_router_exact_titular_query(test_backend):
    # Consulta exacta por titular de AVISO-EMPLEO-v1.3 -> debe retornar Carlos Eduardo Mendoza Cornejo
    query = "si le pregunto por AVISO-EMPLEO-v1.3 quien es el titular?"
    res = route_request(query, test_backend)
    assert res is not None
    assert res["handled"] is True
    assert res["action"] == "query_titular"
    assert res["titular_name"] == "Carlos Eduardo Mendoza Cornejo"
    assert "Carlos Eduardo Mendoza Cornejo" in res["response"]

def test_router_fuzzy_modification(test_backend):
    # Consulta de modificación difusa:
    # 'modifica el ria Sofía Quispe Mamani DNI-72849102 ... ponlo como estado no otorgado'
    msg = (
        "modifica el ria Sofía Quispe Mamani DNI-72849102 Tratamiento de datos personales y biométricos "
        "para el acceso al Comedor Universitario y control nutricional 2026-B. Bienestar Universitario "
        "Digital POL-UNSA-BIEN-v2.0 y ponlo como estado no otorgado"
    )
    res = route_request(msg, test_backend, actor="auditor_test")
    assert res is not None
    assert res["handled"] is True
    assert res["action"] == "consent_update"
    assert res["consent_code"] == "CONS-2026-UNSA-001"
    assert res["status"] == "N"

    # Verificar que en la base de datos se actualizó a 'N'
    updated = test_backend.get_consent_by_code("CONS-2026-UNSA-001")
    assert updated["status"] == "N"

    # Verificar que se registró en la bitácora de historial
    history = test_backend.get_consent_history("CONS-2026-UNSA-001")
    assert len(history) > 0
    assert any("status_change:N" in h["action"] for h in history)

def test_router_process_determination(test_backend):
    q1 = "requiere consentimiento el proceso PROC-UNSA-01?"
    res1 = route_request(q1, test_backend)
    assert res1 is not None
    assert res1["requires_consent"] is False
    assert "NO" in res1["response"]

    q2 = "requiere consentimiento el proceso PROC-UNSA-02?"
    res2 = route_request(q2, test_backend)
    assert res2 is not None
    assert res2["requires_consent"] is True
    assert "SÍ" in res2["response"]

def test_llm_adapters():
    adapter = get_llm_adapter(provider="rules_only")
    assert isinstance(adapter, RulesOnlyAdapter)
    res = adapter.generate_json("test")
    assert res["status"] == "deterministic_fallback"
