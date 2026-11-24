"""
test_zero_token_handlers.py
Test suite verifying zero-token deterministic resolution of:
- Clause remediation prompts (Art. 18 Ley 29733 & ISO 27701 §7.2.7)
- Rule inspection & explanation prompts (R-001 ... R-018)
- Dossier audit prompts
- Document audit prompts
- Contextual chips
"""
import pytest
from audicode.features.consent_engine.backends import LocalSQLiteBackend
from audicode.features.consent_engine.router import route_request

@pytest.fixture
def backend():
    return LocalSQLiteBackend()

def test_remediate_clause_deterministic(backend):
    query = "Auditoría Documental: Subsanar omisión normativa de [3. Destinatarios de Transferencia] (Art. 18 inc. c) en el instrumento POL-UNSA-BIEN-v2.0. Redactar cláusula modelo conforme a Ley N.° 29733 e ISO/IEC 27701:2025."
    res = route_request(query, backend)
    assert res.get("handled") is True
    assert res.get("tool_used") == "deterministic_tool:remediate_clause"
    assert "Destinatarios de Transferencia" in res.get("response")
    assert "Cláusula 3. Destinatarios y Transferencia" in res.get("response")
    assert "100% CONFORME" in res.get("response")

def test_remediate_dpa_clause_deterministic(backend):
    query = "Auditoría Documental: Subsanar omisión normativa de [6. Notificación inmediata de brechas] (ISO 27701 §7.2.7 f) en el contrato DPA-BIOM-2026. Redactar cláusula modelo conforme a ISO/IEC 27701:2025."
    res = route_request(query, backend)
    assert res.get("handled") is True
    assert res.get("tool_used") == "deterministic_tool:remediate_clause"
    assert "Cláusula DPA.6" in res.get("response")
    assert "veinticuatro (24) horas" in res.get("response")

def test_explain_rule_deterministic(backend):
    query = "Auditoría Forense PIMS: Explica detalladamente la infracción R-017 (Transición sin bitácora histórica) detectada en el consentimiento CONS-2026-UNSA-003 del titular Mariana Lucía Zúñiga Paredes. Fundamenta jurídicamente según Ley N.° 29733 e ISO/IEC 27701:2025 Cláusula 7.2.2 e indica las medidas correctivas para subsanarla."
    res = route_request(query, backend)
    assert res.get("handled") is True
    assert res.get("tool_used") == "deterministic_tool:explain_rule"
    assert "R-017" in res.get("response")
    assert "Transición sin bitácora histórica" in res.get("response")
    assert "ISO/IEC 27701:2025 Cláusula 7.2.8" in res.get("response")
    assert "Mariana Lucía Zúñiga Paredes" in res.get("response")
    assert "Plan de Remediación Obligatorio" in res.get("response")

def test_audit_dossier_deterministic(backend):
    query = "Auditoría Forense PIMS: Evalúa la validez del consentimiento CONS-2026-UNSA-018 del titular Daniela Stephanie Pinto Arispe (DNI: 74859683). Proceso: PROC-UNSA-01 con instrumento AVISO-MATRICULA-v1.0. Emite dictamen técnico integral."
    res = route_request(query, backend)
    assert res.get("handled") is True
    assert res.get("tool_used") == "deterministic_tool:audit_dossier"
    assert "CONS-2026-UNSA-018" in res.get("response")
    assert "Daniela Stephanie Pinto Arispe" in res.get("response")
    assert "Resultado de Evaluación de Reglas PIMS" in res.get("response")

def test_audit_document_deterministic(backend):
    query = "Auditoría Forense Documental: Analiza si el instrumento normativo POL-UNSA-BIEN-v2.0 cumple integralmente con los 6 elementos del Art. 18 de la Ley N.° 29733."
    res = route_request(query, backend)
    assert res.get("handled") is True
    assert res.get("tool_used") == "deterministic_tool:audit_document"
    assert "POL-UNSA-BIEN-v2.0" in res.get("response")
    assert "Matriz de Verificación Textual Directa" in res.get("response")

def test_all_chips_handled_zero_tokens(backend):
    chips = [
        "Auditoría Forense PIMS: Explica detalladamente la infracción R-017 detectada en CONS-2026-UNSA-003 y qué estándar ISO/IEC 27701 aplica.",
        "¿Qué acciones de remediación técnica y bitácora histórica se requieren para subsanar el hallazgo R-017 en CONS-2026-UNSA-003?",
        "¿Cuál es la fundamentación legal y posibles observaciones de la ANPD para la infracción R-017?",
        "Auditoría Documental: Verifica si POL-UNSA-BIEN-v2.0 cumple los 6 elementos obligatorios del Art. 18 de la Ley N.° 29733.",
        "¿Presenta POL-UNSA-BIEN-v2.0 cláusulas abusivas o consentimiento tácito prohibido por ley?",
        "¿Certificas que POL-UNSA-BIEN-v2.0 cumple con ISO/IEC 27701:2025 Cláusula 7.2.7?",
        "Auditoría Forense PIMS: Evalúa la validez del consentimiento CONS-2026-UNSA-001 de Valeria Sofía Quispe Mamani en PROC-UNSA-02.",
        "modifica el de Valeria Sofía Quispe Mamani DNI-72849102 Bienestar Universitario Digital POL-UNSA-BIEN-v2.0 y ponlo como estado no otorgado",
        "Auditoría Forense PIMS: Evalúa el expediente de Daniela Stephanie Pinto Arispe (DNI 74859683) bajo el consentimiento CONS-2026-UNSA-018."
    ]
    for prompt in chips:
        r = route_request(prompt, backend)
        assert r.get("handled") is True, f"Prompt failed deterministic handling: {prompt}"
        assert r.get("tool_used") is not None
        assert r.get("response") is not None
