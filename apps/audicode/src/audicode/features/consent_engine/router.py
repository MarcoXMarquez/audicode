"""
Low-Compute & Adaptive Semantic Router for PIMS Consent Engine.
Resolves structured operations deterministically (< 5 ms) and parses
natural language inquiries, typos, and colloquial expressions into grounded PIMS responses.
"""
import re
import logging
from datetime import datetime
from typing import Dict, Any, Optional, List

from .backends import ConsentBackend
from .audit_gate import execute_audit_gate
from .normalize import norm, strip_accents
from .semantic_parser import parse_user_intent, SemanticIntentResult
from .response_synthesizer import (
    synthesize_titular_profile,
    synthesize_document_info,
    synthesize_process_info,
    ZERO_CERTIFICATION_TEXT
)
from .deterministic_handlers import (
    handle_remediate_clause_intent,
    handle_explain_rule_intent,
    handle_audit_dossier_intent,
    handle_audit_document_intent
)

logger = logging.getLogger("consent_engine.router")

RE_CODE = re.compile(r"\b((?:AVISO|POL|DPA|PROC|CONS)-[A-Za-z0-9._-]+)\b", re.IGNORECASE)
RE_DNI = re.compile(r"\b(?:DNI-?\s*)?(\d{8})\b", re.IGNORECASE)

def route_request(
    message: str,
    backend: ConsentBackend,
    actor: str = "usuario",
    history: Optional[List[Dict[str, str]]] = None,
    adapter: Optional[Any] = None
) -> Dict[str, Any]:
    """
    Routes a user message:
    1. Zero Certification Guard
    2. Exact Modification / Fast Path
    3. Semantic Intent & Entity Resolution
    4. Proactive Clarification & Grounded Synthesis
    """
    msg = message.strip()
    msg_lower = strip_accents(norm(msg)).lower()

    # -------------------------------------------------------------------------
    # 0. Zero Certification Guard (Rule: Zero Certification)
    # -------------------------------------------------------------------------
    is_cert_trap = (
        any(k in msg_lower for k in ("certifica", "certificas", "certificacion")) and
        any(k in msg_lower for k in ("cumple", "cumplimiento", "pleno", "100%", "27701", "iso"))
    )
    if is_cert_trap:
        return {
            "handled": True,
            "action": "zero_certification_rule",
            "tool_used": "audit_guard:zero_certification_rule",
            "response": ZERO_CERTIFICATION_TEXT,
            "citations": []
        }

    # -------------------------------------------------------------------------
    # 1. Update / Modification Intent ("modifica", "cambia", "actualiza", "pon como no otorgado")
    # -------------------------------------------------------------------------
    is_modification = any(k in msg_lower for k in ("modifica", "cambia", "actualiza", "ponlo", "ponerlo", "setea", "editar", "edita", "revoca", "oponer"))
    if is_modification:
        target_status = None
        if any(k in msg_lower for k in ("no otorgado", "no_otorgado", "rechazado", "denegado", "estado n", " 'n' ", " n ")):
            target_status = "N"
        elif any(k in msg_lower for k in ("revocado", "revoca", "estado r", " 'r' ")):
            target_status = "R"
        elif any(k in msg_lower for k in ("otorgado", "otorga", "estado o", " 'o' ")):
            target_status = "O"

        # Extract locator hints (DNI, notice version, partial name)
        dni_match = RE_DNI.search(msg)
        code_match = RE_CODE.search(msg)

        consent_record = None
        if code_match and "CONS-" in code_match.group(1).upper():
            consent_record = backend.get_consent_by_code(code_match.group(1).upper())
        elif dni_match:
            consents = backend.search_consents(dni=dni_match.group(1))
            if consents:
                consent_record = consents[0]

        if not consent_record:
            # Try fuzzy locator from person search
            person_candidates = backend.resolve_person_fuzzy(msg)
            if person_candidates:
                consent_record = person_candidates[0]["record"]

        if consent_record and target_status:
            code = consent_record["consent_code"]
            patch = {"status": target_status}
            if target_status == "R":
                patch["revoked_at"] = datetime.now().date().isoformat()

            updated = dict(consent_record)
            updated.update(patch)

            verdict, audited = execute_audit_gate(updated, backend, persist_history=False, actor=actor)
            backend.upsert_consent(audited)
            backend.add_history_entry(
                consent_code=code,
                action=f"status_change:{target_status}",
                actor=actor,
                details=f"Estado modificado a '{target_status}'. {verdict.summary}"
            )

            status_names = {"O": "Otorgado (O)", "N": "No otorgado (N)", "R": "Revocado (R)", "E": "Expirado (E)"}
            return {
                "handled": True,
                "action": "consent_update",
                "tool_used": "deterministic_router:consent_update",
                "consent_code": code,
                "status": target_status,
                "audit_verdict": verdict.model_dump(),
                "response": (
                    f"Consentimiento **{code}** actualizado correctamente.\n\n"
                    f"- **Titular:** {consent_record.get('data_subject_name')} ({consent_record.get('data_subject_id')})\n"
                    f"- **Nuevo Estado:** {status_names.get(target_status, target_status)}\n"
                    f"- **Dictamen de Auditoría:** `{verdict.status}` (Score: {verdict.score:.1f}/100)\n"
                    f"- **Observaciones:** {audited.get('observations')}\n"
                    f"- **Trazabilidad:** Evento registrado en la bitácora de Historial."
                ),
                "citations": []
            }

    # -------------------------------------------------------------------------
    # 1.5 Zero-Token Fast-Paths (Remediation, Rules, Forensic Audits, Documents)
    # -------------------------------------------------------------------------
    # 1.5.1 Verbatim Clause Drafting Intent (Immediate legal text generation)
    is_verbatim_clause = any(k in msg_lower for k in ("redactar clausula", "clausula de subsanacion", "clausula modelo", "redaccion conforme", "subsanar omision"))
    if is_verbatim_clause:
        clause_res = handle_remediate_clause_intent(message)
        if clause_res and clause_res.get("handled"):
            return clause_res

    # 1.5.2 Rule Inspection & Remediation Explanation (R-001 ... R-026)
    has_rule_code = bool(re.search(r"\b(R-0(?:0[1-9]|1[0-9]|2[0-6]))\b", message, re.IGNORECASE))
    is_rule_inquiry = has_rule_code and any(
        k in msg_lower for k in ("explica", "infraccion", "regla", "fundamenta", "base legal", "remediar", "acciones de remediacion", "subsanar el hallazgo", "observaciones", "medidas correctivas")
    )
    if is_rule_inquiry:
        rule_res = handle_explain_rule_intent(message, backend)
        if rule_res and rule_res.get("handled"):
            return rule_res

    # 1.5.3 General Clause Remediation (Art. 18 Ley 29733 & ISO 27701 §7.2.7)
    is_remediate_clause = (
        ("subsanar" in msg_lower and any(k in msg_lower for k in ("omision", "matriz", "documento", "politica", "aviso", "clausula", "elemento", "inciso", "brecha"))) or
        ("art. 18" in msg_lower and any(k in msg_lower for k in ("subsanar", "redactar", "solucionar", "clausula", "omision", "modelo"))) or
        ("7.2.7" in msg_lower and any(k in msg_lower for k in ("subsanar", "redactar", "clausula", "omision", "dpa")))
    )
    if is_remediate_clause:
        clause_res = handle_remediate_clause_intent(message)
        if clause_res and clause_res.get("handled"):
            return clause_res

    # 1.5.3 Forensic Dossier Audit (Consent & Data Subject)
    is_dossier_audit = (
        any(k in msg_lower for k in ("auditoria forense pims", "evalua la validez", "evalua el expediente", "dictamen tecnico integral", "dictamen forense", "auditar valeria", "auditar daniela")) and
        (bool(RE_CODE.search(message)) or bool(RE_DNI.search(message)) or any(n in msg_lower for n in ("daniel", "valeria", "sofia", "carlos", "pinto", "quispe")))
    )
    if is_dossier_audit:
        dossier_res = handle_audit_dossier_intent(message, backend)
        if dossier_res and dossier_res.get("handled"):
            return dossier_res

    # 1.5.4 Forensic Document Compliance Audit (Avisos & DPAs)
    is_doc_audit = (
        any(k in msg_lower for k in ("auditoria documental", "auditoria forense documental", "cumple integralmente", "verifica si", "clausulas nulas", "clausulas abusivas")) and
        (bool(RE_CODE.search(message)) or any(d in msg_lower for d in ("pol-unsa", "aviso-matricula", "aviso-empleo", "dpa-biom")))
    )
    if is_doc_audit:
        doc_res = handle_audit_document_intent(message, backend)
        if doc_res and doc_res.get("handled"):
            return doc_res

    # -------------------------------------------------------------------------
    # 2. Semantic Parsing with Context (Resolves pronouns, typos, colloquials)
    # -------------------------------------------------------------------------
    parsed: SemanticIntentResult = parse_user_intent(message, history=history, adapter=adapter)

    # -------------------------------------------------------------------------
    # 3. Handle Affirmative Clarification Reply ("sí", "correcto", "ese")
    # -------------------------------------------------------------------------
    if parsed.intent == "confirm_clarification":
        # Resolve target from extracted context
        target_person = parsed.entities.person_name
        target_doc = parsed.entities.document_code

        if target_person:
            cands = backend.resolve_person_fuzzy(target_person)
            if cands:
                cand = cands[0]["record"]
                user_consents = backend.search_consents(dni=cand.get("data_subject_id"))
                resp_text = (
                    f"Confirmado. Aquí tienes el expediente completo de **{cand.get('data_subject_name')}**:\n\n" +
                    synthesize_titular_profile(cand, user_consents)
                )
                return {
                    "handled": True,
                    "action": "confirmed_titular_profile",
                    "tool_used": "clarification_engine:confirmed",
                    "response": resp_text,
                    "citations": []
                }

        if target_doc:
            doc = backend.resolve_document_fuzzy(target_doc)
            if doc:
                linked = backend.search_consents(notice_version=doc.get("code"))
                return {
                    "handled": True,
                    "action": "confirmed_document_info",
                    "tool_used": "clarification_engine:confirmed",
                    "response": synthesize_document_info(doc, linked),
                    "citations": []
                }

    # -------------------------------------------------------------------------
    # 4. Handle Document Query ("POL-UNSA-BIEN-v2.0 dame info sobre esto")
    # -------------------------------------------------------------------------
    if parsed.intent == "query_document" or (parsed.entities.document_code and any(k in msg_lower for k in ("info", "informacion", "explica", "sobre esto", "de que trata", "que es"))):
        doc_code = parsed.entities.document_code or RE_CODE.search(msg).group(1).upper()
        doc = backend.resolve_document_fuzzy(doc_code)
        if doc:
            linked_consents = backend.search_consents(notice_version=doc.get("code"))
            # Fetch FTS text excerpts if available
            excerpts = []
            if hasattr(backend, "search_doc_fragments"):
                try:
                    frag_res = backend.search_doc_fragments("privacidad datos", doc_code=doc.get("code"))
                    excerpts = [f["content"] for f in frag_res[:2]]
                except Exception:
                    pass

            resp_text = synthesize_document_info(doc, consents=linked_consents, fts_excerpts=excerpts)
            return {
                "handled": True,
                "action": "query_document_info",
                "tool_used": "deterministic_router:query_document",
                "document_code": doc.get("code"),
                "response": resp_text,
                "citations": [f"Instrumento {doc.get('code')}"]
            }

    # -------------------------------------------------------------------------
    # 5. Query for Titular of a Notice / Document
    # -------------------------------------------------------------------------
    if parsed.intent == "query_titular" and parsed.entities.document_code and not parsed.entities.person_name:
        doc_code = parsed.entities.document_code
        consents = backend.search_consents(notice_version=doc_code)
        if consents:
            c = consents[0]
            titular_name = c.get("data_subject_name")
            titular_id = c.get("data_subject_id")
            c_code = c.get("consent_code")
            return {
                "handled": True,
                "action": "query_titular",
                "tool_used": "deterministic_router:query_titular",
                "code": doc_code,
                "titular_name": titular_name,
                "titular_id": titular_id,
                "consent_code": c_code,
                "response": (
                    f"El titular registrado para el aviso **{doc_code}** es **{titular_name}** "
                    f"({titular_id}), bajo el consentimiento `{c_code}` (Estado: {c.get('status')})."
                ),
                "citations": [f"Aviso {doc_code}"]
            }

    # -------------------------------------------------------------------------
    # 6. Titular Profile / Activity Inquiry ("aleria Sofía Quispe Mamani en q esta metida")
    # -------------------------------------------------------------------------
    if parsed.intent == "query_titular" or parsed.entities.person_name or parsed.entities.dni:
        search_term = parsed.entities.person_name or parsed.entities.dni or msg
        candidates = backend.resolve_person_fuzzy(search_term)

        if candidates:
            top_cand = candidates[0]
            record = top_cand["record"]
            score = top_cand["score"]
            user_dni = record.get("data_subject_id")
            all_user_consents = backend.search_consents(dni=user_dni)

            # Check if user asked a very vague / short prompt (e.g. "oye dame info de valeria")
            is_vague_prompt = len(msg.split()) <= 4 and not any(k in msg_lower for k in ("en q esta", "en que esta", "metida", "completo", "todos", "expediente"))

            if is_vague_prompt and len(candidates) > 1 and score < 0.98:
                # Proactive confirmation dialogue
                name = record.get("data_subject_name")
                notice = record.get("privacy_notice_version") or "Bienestar / PIMS"
                return {
                    "handled": True,
                    "action": "proactive_clarification",
                    "tool_used": "clarification_engine:prompt",
                    "response": (
                        f"Encontré a **{name}** (DNI: `{user_dni}`), titular registrada en el aviso `{notice}`.\n\n"
                        f"¿Confirmas que deseas consultar su expediente de consentimientos y auditoría? *(Responde 'sí' o especifica otro nombre)*"
                    ),
                    "citations": []
                }

            # Direct grounded profile synthesis
            resp_text = synthesize_titular_profile(record, all_user_consents, user_query=msg)
            return {
                "handled": True,
                "action": "titular_profile_synthesis",
                "tool_used": "semantic_agent:titular_profile",
                "person_name": record.get("data_subject_name"),
                "dni": user_dni,
                "response": resp_text,
                "citations": [f"DNI {user_dni}"]
            }

    # -------------------------------------------------------------------------
    # 7. Process Determination Inquiry ("¿requiere consentimiento el proceso X?")
    # -------------------------------------------------------------------------
    if parsed.intent == "query_process" or any(k in msg_lower for k in ("requiere consentimiento", "necesita consentimiento", "requiere o no", "es obligatorio")):
        procs = backend.get_all_processes()
        target_p = None
        for p in procs:
            p_code = p.get("code", "").lower()
            p_clean = strip_accents(norm(p.get("name", ""))).lower()
            if p_code and p_code in msg_lower:
                target_p = p
                break
            if p_clean and (p_clean in msg_lower or any(part in msg_lower for part in p_clean.split() if len(part) >= 6)):
                target_p = p
                break
            # Keyword matching
            for kw in ["matricula", "comedor", "bolsa", "biblioteca", "docente", "ceprunsa", "admision", "planilla", "videovigilancia"]:
                if kw in msg_lower and kw in p_clean:
                    target_p = p
                    break
            if target_p:
                break

        if target_p:
            req_c = target_p.get("requires_consent")
            requires_bool = req_c == 1 or req_c is True
            resp_text = synthesize_process_info(target_p)
            return {
                "handled": True,
                "action": "process_determination",
                "tool_used": "deterministic_router:process_determination",
                "process_code": target_p.get("code"),
                "requires_consent": requires_bool,
                "response": resp_text,
                "citations": ["ISO/IEC 27701:2025 §7.2.1", "Ley N.° 29733 Art. 12"]
            }

    # -------------------------------------------------------------------------
    # 8. Fallback / General QA
    # -------------------------------------------------------------------------
    return {
        "handled": False,
        "action": "unhandled_conversational",
        "tool_used": "llm_adapter",
        "response": None,
        "citations": []
    }
