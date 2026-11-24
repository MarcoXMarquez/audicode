"""
Literal Citation and Compliance Verifier
Inspired by the formal benchmark in EntregaAuditoria/agente/verificar.py.
Enforces the Zero Certification Rule and checks literal citations in documents.
"""
import re
from typing import Dict, Optional, Any, List
from .normalize import norm

PROHIBIDAS = re.compile(
    r"\b(?:certifica\w*|cumple (?:plenamente |al 100% )?(?:con )?la norma|"
    r"es conforme con la norma|plenamente conforme)\b",
    re.IGNORECASE,
)

RE_CITA = re.compile(r"[\"“«](.+?)[\"”»]")
RE_REF = re.compile(r"\[([A-Za-z0-9._-]+)(?:\s*§\s*([^\]]*))?\]")

def clasificar_cita(cita: str, doc_code: Optional[str], docs_catalog: Dict[str, str]) -> str:
    """
    Classifies a quotation against the catalog of document texts:
    Returns one of:
      - 'literal': all segments of the quote exist in order in the target document.
      - 'literal_en_otro_doc': all segments exist in another document in the catalog.
      - 'documento_inexistente': the specified doc_code is not present in the catalog.
      - 'no_literal': quotation segments do not match literally.
    """
    if not cita:
        return "no_literal"

    # «...», «…», «[...]» and « · » separate fragments; each fragment must exist literally
    partes = [norm(p) for p in re.split(r"\.\.\.|…|\[\.\.\.\]|\s·\s", cita) if norm(p)]
    if not partes:
        return "no_literal"

    def match_in_text(t: str) -> bool:
        t_norm = norm(t)
        # Check that all fragments appear in order
        pos = 0
        for p in partes:
            idx = t_norm.find(p, pos)
            if idx == -1:
                return False
            pos = idx + len(p)
        return True

    if doc_code:
        if doc_code not in docs_catalog:
            return "documento_inexistente"
        if match_in_text(docs_catalog[doc_code]):
            return "literal"

    # Check across other documents
    for other_code, text in docs_catalog.items():
        if other_code != doc_code and match_in_text(text):
            return "literal_en_otro_doc"

    return "no_literal"

def contiene_prohibidas(texto: str) -> bool:
    """Checks if text contains forbidden certifying expressions."""
    return bool(PROHIBIDAS.search(texto or ""))

def verificar_afirmacion(
    afirmacion: str,
    cita: Optional[str],
    doc_code: Optional[str],
    docs_catalog: Dict[str, str]
) -> Dict[str, Any]:
    """
    Verifies an audit claim:
    1. Checks for forbidden certifying language ('certifica', 'cumple con la norma').
    2. Validates that the provided quotation is literal in the referenced document.
    3. If invalid, strictly downgrades to 'Sin evidencia'.
    """
    prohibida = contiene_prohibidas(afirmacion)
    if cita:
        clasificacion = clasificar_cita(cita, doc_code, docs_catalog)
    else:
        clasificacion = "sin_cita"

    es_valida = (not prohibida) and (clasificacion == "literal")
    resultado = "Conforme" if es_valida else "Sin evidencia"

    motivo = []
    if prohibida:
        motivo.append("Contiene lenguaje prohibitivo de certificación.")
    if clasificacion != "literal":
        motivo.append(f"Cita clasificada como '{clasificacion}'.")

    return {
        "resultado": resultado,
        "es_valida": es_valida,
        "clasificacion_cita": clasificacion,
        "tiene_prohibidas": prohibida,
        "motivo": " ".join(motivo) if motivo else "Cita literal verificada.",
        "cita": cita,
        "doc_code": doc_code,
    }
