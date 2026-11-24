"""
Consent Engine Package
Autonomous PIMS & AI Audit Agent Engine for UNSA (ISO/IEC 27701:2025 · Ley N.° 29733)
"""
from .schemas import (
    TitularData,
    TratamientoData,
    EvidenciaData,
    HistorialEntry,
    ConsentRecord,
    ProcessRecord,
    AssetRecord,
    DocumentRecord,
    Finding,
    AuditVerdict,
    ProcessDetermination,
)
from .gestitel_templates import (
    DOCUMENT_COLS,
    PROCESS_COLS,
    ASSET_COLS,
    CONSENT_COLS,
    parse_template_xlsx,
    export_template_xlsx,
)
from .normalize import norm, strip_accents
from .verifier import clasificar_cita, contiene_prohibidas, verificar_afirmacion
from .llm_provider import get_llm_adapter, BaseLLMAdapter, OllamaAdapter, GeminiAdapter, RulesOnlyAdapter
from .rules import run_all_consent_rules
from .backends import get_backend, LocalSQLiteBackend, GestitelRestBackend, ConsentBackend
from .audit_gate import execute_audit_gate
from .router import route_request

__all__ = [
    "TitularData",
    "TratamientoData",
    "EvidenciaData",
    "HistorialEntry",
    "ConsentRecord",
    "ProcessRecord",
    "AssetRecord",
    "DocumentRecord",
    "Finding",
    "AuditVerdict",
    "ProcessDetermination",
    "DOCUMENT_COLS",
    "PROCESS_COLS",
    "ASSET_COLS",
    "CONSENT_COLS",
    "parse_template_xlsx",
    "export_template_xlsx",
    "norm",
    "strip_accents",
    "clasificar_cita",
    "contiene_prohibidas",
    "verificar_afirmacion",
    "get_llm_adapter",
    "BaseLLMAdapter",
    "OllamaAdapter",
    "GeminiAdapter",
    "RulesOnlyAdapter",
    "run_all_consent_rules",
    "get_backend",
    "LocalSQLiteBackend",
    "GestitelRestBackend",
    "ConsentBackend",
    "execute_audit_gate",
    "route_request",
]
