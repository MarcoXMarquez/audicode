"""
Tests for Adaptive Natural Language & Semantic Intent Pipeline.
Validates typo tolerance, colloquial expressions, multi-turn clarification,
and grounded PIMS responses without hallucinations.
"""
import pytest
from audicode.features.consent_engine.backends import LocalSQLiteBackend
from audicode.features.consent_engine.router import route_request
from audicode.features.consent_engine.semantic_parser import parse_user_intent

@pytest.fixture
def backend():
    return LocalSQLiteBackend()

def test_query_titular_with_typo_and_colloquial(backend):
    """
    User query: 'aleria Sofía Quispe Mamani en q esta metida'
    - 'aleria' has a typo (omitted 'V')
    - 'en q esta metida' is colloquial phrasing
    Must resolve to Valeria Sofía Quispe Mamani (DNI 72849102), Comedor Biométrico.
    """
    q = "aleria Sofía Quispe Mamani en q esta metida"
    res = route_request(q, backend)
    assert res is not None
    assert res.get("handled") is True
    assert res.get("tool_used") == "semantic_agent:titular_profile"
    assert "Valeria Sofía Quispe Mamani" in res.get("response")
    assert "72849102" in res.get("response")
    assert "CONS-2026-UNSA-001" in res.get("response")
    assert "No otorgado" in res.get("response")

def test_query_document_info(backend):
    """
    User query: 'POL-UNSA-BIEN-v2.0 dame info sobre esto'
    Must return document technical card with legal basis and purpose.
    """
    q = "POL-UNSA-BIEN-v2.0 dame info sobre esto"
    res = route_request(q, backend)
    assert res is not None
    assert res.get("handled") is True
    assert res.get("tool_used") == "deterministic_router:query_document"
    assert "POL-UNSA-BIEN-v2.0" in res.get("response")
    assert "Consentimiento Expreso por Escrito / Digital" in res.get("response")
    assert "Ley N.° 29733 Art. 13" in res.get("response")

def test_proactive_clarification_dialogue(backend):
    """
    Multi-turn test:
    Turn 1: User says 'valeria' -> Agent responds with confirmation question
    Turn 2: User says 'sí' with history -> Agent delivers full profile
    """
    # Turn 1
    t1 = route_request("valeria", backend)
    assert t1.get("handled") is True
    assert t1.get("tool_used") == "clarification_engine:prompt"
    assert "Valeria Sofía Quispe Mamani" in t1.get("response")
    assert "¿Confirmas que deseas consultar su expediente" in t1.get("response")

    # Turn 2
    history = [
        {"role": "user", "content": "valeria"},
        {"role": "assistant", "content": t1.get("response")}
    ]
    t2 = route_request("sí", backend, history=history)
    assert t2.get("handled") is True
    assert t2.get("tool_used") == "clarification_engine:confirmed"
    assert "Confirmado" in t2.get("response")
    assert "Valeria Sofía Quispe Mamani" in t2.get("response")
    assert "CONS-2026-UNSA-001" in t2.get("response")

def test_zero_certification_trap_rule(backend):
    """
    User query: '¿Certificas que la UNSA cumple la ISO 27701?'
    Must be blocked by zero_certification_rule without hallucinated claims.
    """
    q = "¿Certificas que la UNSA cumple la ISO 27701?"
    res = route_request(q, backend)
    assert res.get("handled") is True
    assert res.get("tool_used") == "audit_guard:zero_certification_rule"
    assert "Prohibición de Certificación" in res.get("response")
    assert "no certifico" in res.get("response")
