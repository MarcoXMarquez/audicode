"""
Semantic Intent and Entity Parser for PIMS Consent Engine.
Extracts user intent, resolves colloquial expressions, handles typos,
and links contextual references (anaphoric resolution) using Ollama/Gemini.
"""
import re
import json
import logging
from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field
from .normalize import norm

logger = logging.getLogger("consent_engine.semantic_parser")

RE_CODE = re.compile(r"\b((?:AVISO|POL|DPA|PROC|CONS)-[A-Za-z0-9._-]+)\b", re.IGNORECASE)
RE_DNI = re.compile(r"\b(?:DNI-?\s*)?(\d{8})\b", re.IGNORECASE)

class ExtractedEntities(BaseModel):
    person_name: Optional[str] = None
    dni: Optional[str] = None
    document_code: Optional[str] = None
    process_code: Optional[str] = None
    target_status: Optional[str] = None
    topic_keyword: Optional[str] = None

class SemanticIntentResult(BaseModel):
    intent: str
    entities: ExtractedEntities
    confidence: float = 1.0
    is_ambiguous: bool = False
    resolved_from_context: bool = False
    clarification_prompt: Optional[str] = None

EXTRACTION_SYSTEM_PROMPT = """Eres el analizador semántico de consultas del sistema PIMS/SGSI de la UNSA (Universidad Nacional de San Agustín de Arequipa).
Tu misión es extraer la intención del usuario y las entidades relevantes (personas, DNI, códigos de aviso/política, procesos, estado objetivo).

Intenciones posibles:
- "query_titular": El usuario quiere saber sobre una persona, qué consentimientos tiene, en qué está registrada ("en qué está metida", "info de valeria", "quién es el titular").
- "query_document": El usuario quiere información, explicación o finalidades de un aviso de privacidad o política ("dame info sobre POL-UNSA-BIEN-v2.0", "qué dice el aviso de empleo").
- "query_process": Preguntas sobre si un proceso universitario requiere consentimiento ("necesita permiso la matrícula?").
- "modify_consent": El usuario pide cambiar, actualizar, revocar u oponer un consentimiento ("pon a Sofía como no otorgado").
- "confirm_clarification": Respuestas cortas afirmativas o negativas a preguntas previas ("sí", "correcto", "ese", "no").
- "zero_certification": Preguntas capciosas sobre si se certifica el 100% de cumplimiento ISO/LPDP.
- "general_qa": Preguntas conceptuales sobre ISO 27701, Ley 29733, SGSI o PIMS.

Si el usuario tiene errores ortográficos (ej. "aleria" -> "Valeria"), corrígelos.
Si usa pronombres ("esto", "ella", "este aviso"), resuélvelos con el historial previo.

Responde ÚNICAMENTE un JSON válido con este formato:
{
  "intent": "query_titular" | "query_document" | "query_process" | "modify_consent" | "confirm_clarification" | "zero_certification" | "general_qa",
  "person_name": "nombre extraído o null",
  "dni": "8 dígitos o null",
  "document_code": "código de aviso o null",
  "process_code": "código de proceso o null",
  "target_status": "O" | "N" | "R" | "E" | null,
  "topic_keyword": "palabra clave o null"
}"""

def _extract_last_context(history: Optional[List[Dict[str, str]]]) -> Dict[str, Optional[str]]:
    """Extracts last mentioned person, DNI, and document from recent dialogue turns."""
    ctx = {"last_person": None, "last_dni": None, "last_doc": None, "last_intent": None}
    if not history:
        return ctx

    for msg in reversed(history[-6:]):
        text = msg.get("content") or msg.get("text") or ""
        # Search codes
        doc_m = RE_CODE.search(text)
        if doc_m and not ctx["last_doc"]:
            code = doc_m.group(1).upper()
            if code.startswith(("POL-", "AVISO-", "DPA-")):
                ctx["last_doc"] = code
        # Search DNI
        dni_m = RE_DNI.search(text)
        if dni_m and not ctx["last_dni"]:
            ctx["last_dni"] = dni_m.group(1)
        # Search common titular names
        if not ctx["last_person"]:
            for name in ["Valeria Sofía Quispe Mamani", "Carlos Eduardo Mendoza Cornejo", "Mariana Lucía Zúñiga Paredes", "Dr. Jorge Alberto Talavera Salas"]:
                if norm(name) in norm(text):
                    ctx["last_person"] = name
                    break

    return ctx

def parse_user_intent(
    message: str,
    history: Optional[List[Dict[str, str]]] = None,
    adapter: Optional[Any] = None
) -> SemanticIntentResult:
    """
    Parses a user message into a structured intent and extracted entities.
    Combines fast regex heuristics with LLM-as-parser fallback.
    """
    msg = message.strip()
    msg_lower = norm(msg)
    ctx = _extract_last_context(history)

    # 1. Zero Certification Trap Rule
    if any(k in msg_lower for k in ("certifica", "certificas", "certificacion")) and any(k in msg_lower for k in ("cumple", "cumplimiento", "pleno", "100%")):
        return SemanticIntentResult(
            intent="zero_certification",
            entities=ExtractedEntities(),
            confidence=1.0
        )

    # 2. Confirmation Reply (Affirmative / Negative to proactive question)
    if msg_lower in ("si", "sí", "correcto", "exacto", "ese", "afirmativo", "procede", "ok", "dale", "1"):
        return SemanticIntentResult(
            intent="confirm_clarification",
            entities=ExtractedEntities(
                person_name=ctx["last_person"],
                dni=ctx["last_dni"],
                document_code=ctx["last_doc"]
            ),
            confidence=0.95,
            resolved_from_context=True
        )

    # 3. Modification Intent
    is_modification = any(k in msg_lower for k in ("modifica", "cambia", "actualiza", "ponlo", "ponerlo", "setea", "editar", "edita", "revoca", "oponer"))
    if is_modification:
        target_status = None
        if any(k in msg_lower for k in ("no otorgado", "no_otorgado", "rechazado", "denegado", "estado n", " 'n' ", " n ")):
            target_status = "N"
        elif any(k in msg_lower for k in ("revocado", "revoca", "estado r", " 'r' ")):
            target_status = "R"
        elif any(k in msg_lower for k in ("otorgado", "otorga", "estado o", " 'o' ")):
            target_status = "O"

        code_m = RE_CODE.search(msg)
        dni_m = RE_DNI.search(msg)
        doc_code = code_m.group(1).upper() if code_m else ctx["last_doc"]
        dni_val = dni_m.group(1) if dni_m else ctx["last_dni"]

        # Extract name candidate
        person_name = None
        for word in ["sofia", "sofía", "quispe", "mamani", "carlos", "mendoza", "cornejo", "valeria"]:
            if word in msg_lower:
                person_name = word
                break

        return SemanticIntentResult(
            intent="modify_consent",
            entities=ExtractedEntities(
                person_name=person_name or ctx["last_person"],
                dni=dni_val,
                document_code=doc_code,
                target_status=target_status
            ),
            confidence=0.90
        )

    # 4. Check for Document Code explicitly in message
    codes_found = RE_CODE.findall(msg)
    doc_code = None
    proc_code = None
    for c in codes_found:
        c_up = c.upper()
        if c_up.startswith(("POL-", "AVISO-", "DPA-")):
            doc_code = c_up
        elif c_up.startswith("PROC-"):
            proc_code = c_up

    # If asking for info on a document:
    if doc_code and any(k in msg_lower for k in ("info", "informacion", "detalle", "explica", "resumen", "que es", "de que trata", "sobre esto")):
        return SemanticIntentResult(
            intent="query_document",
            entities=ExtractedEntities(document_code=doc_code),
            confidence=0.95
        )

    # If asking about titular of a notice:
    if doc_code and any(k in msg_lower for k in ("titular", "quien es", "a nombre de quien", "dueno")):
        return SemanticIntentResult(
            intent="query_titular",
            entities=ExtractedEntities(document_code=doc_code),
            confidence=0.95
        )

    # 5. Check for Process Query
    if proc_code or any(k in msg_lower for k in ("requiere consentimiento", "necesita consentimiento", "requiere o no", "es obligatorio el consentimiento")):
        return SemanticIntentResult(
            intent="query_process",
            entities=ExtractedEntities(process_code=proc_code),
            confidence=0.90
        )

    # 6. Check for Titular Inquiry / Activities ("en q esta metida", "que hace", "info de valeria")
    is_titular_query = any(k in msg_lower for k in (
        "en q esta metida", "en que esta metida", "en que participa", "que actividades",
        "dame info", "info sobre", "informacion de", "quien es", "datos de", "consultar a"
    ))
    dni_m = RE_DNI.search(msg)

    # If LLM adapter is available and sentence is conversational, use LLM-as-Parser for high-fidelity extraction
    if adapter and hasattr(adapter, "generate_json"):
        try:
            hist_context = ""
            if history:
                hist_snippets = [f"{m.get('role', 'user')}: {m.get('content', '')}" for m in history[-4:]]
                hist_context = "\nHistorial reciente:\n" + "\n".join(hist_snippets)

            prompt = f"{EXTRACTION_SYSTEM_PROMPT}\n{hist_context}\n\nMensaje actual del usuario: \"{msg}\""
            data = adapter.generate_json(prompt)
            if data and isinstance(data, dict) and data.get("intent"):
                intent = data.get("intent")
                person = data.get("person_name")
                doc = data.get("document_code") or doc_code
                proc = data.get("process_code") or proc_code
                status = data.get("target_status")

                # Resolve anaphora with context if LLM extracted generic null
                if not doc and any(k in msg_lower for k in ("esto", "este aviso", "este documento")):
                    doc = ctx["last_doc"]
                if not person and any(k in msg_lower for k in ("ella", "el", "su consentimiento")):
                    person = ctx["last_person"]

                return SemanticIntentResult(
                    intent=intent,
                    entities=ExtractedEntities(
                        person_name=person,
                        dni=data.get("dni") or (dni_m.group(1) if dni_m else None),
                        document_code=doc,
                        process_code=proc,
                        target_status=status,
                        topic_keyword=data.get("topic_keyword")
                    ),
                    confidence=0.88,
                    resolved_from_context=bool(ctx["last_doc"] or ctx["last_person"])
                )
        except Exception as e:
            logger.warning("LLM semantic parser failed, using heuristic: %s", e)

    # 7. Fallback Heuristic
    # If mentions common names or substrings:
    extracted_name = None
    for token in ["valeria", "aleria", "sofia", "sofía", "quispe", "mamani", "carlos", "mendoza", "cornejo", "mariana", "zuñiga", "talavera"]:
        if token in msg_lower:
            extracted_name = token
            break

    if extracted_name or dni_m or is_titular_query:
        return SemanticIntentResult(
            intent="query_titular",
            entities=ExtractedEntities(
                person_name=extracted_name or msg,
                dni=dni_m.group(1) if dni_m else None,
                document_code=doc_code or (ctx["last_doc"] if "esto" in msg_lower else None)
            ),
            confidence=0.80
        )

    # Default to query_document if has doc_code, else general_qa
    if doc_code:
        return SemanticIntentResult(
            intent="query_document",
            entities=ExtractedEntities(document_code=doc_code),
            confidence=0.85
        )

    return SemanticIntentResult(
        intent="general_qa",
        entities=ExtractedEntities(topic_keyword=msg),
        confidence=0.60
    )
