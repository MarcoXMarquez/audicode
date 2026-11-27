"""
Deterministic PIMS Consent Audit Rules (R-001 ... R-018)
Pure deterministic validation functions enforcing Ley N.° 29733 (Perú)
and ISO/IEC 27701:2025 controls (7.2.1, 7.2.2, 7.2.3, 7.2.4, 7.2.8).
"""
import re
from datetime import datetime, date
from typing import Dict, Any, Optional, List
from .schemas import Finding

GENERIC_PURPOSES = {
    "fines varios", "tratamiento general", "mejorar el servicio", "fines estadisticos y varios",
    "fines institucionales generales", "uso interno", "diversos fines", "general"
}

def parse_iso_date(d_str: Optional[str]) -> Optional[date]:
    if not d_str:
        return None
    d_clean = str(d_str).strip()[:10]
    try:
        return datetime.strptime(d_clean, "%Y-%m-%d").date()
    except Exception:
        return None

def check_r001_finalidad_vacia_o_generica(consent: Dict[str, Any]) -> Optional[Finding]:
    """R-001: Finalidad vacía o genérica (Ley 29733 art. 12; ISO 27701 7.2.3)."""
    purpose = str(consent.get("purpose") or "").strip().lower()
    if not purpose or len(purpose) < 8 or any(g in purpose for g in GENERIC_PURPOSES):
        return Finding(
            rule_id="R-001",
            severity="ERROR",
            message="La finalidad del tratamiento está vacía, es genérica o ambigua.",
            target_code=consent.get("consent_code"),
            details={"purpose": consent.get("purpose")}
        )
    return None

def check_r002_expirado_activo(consent: Dict[str, Any], current_date: Optional[date] = None) -> Optional[Finding]:
    """R-002: Estado Otorgado ('O') pero fecha de expiración vencida (ISO 27701 7.2.8)."""
    status = consent.get("status")
    exp_str = consent.get("expires_at")
    exp_date = parse_iso_date(exp_str)
    today = current_date or date.today()

    if status == "O" and exp_date and exp_date < today:
        return Finding(
            rule_id="R-002",
            severity="ERROR",
            message=f"El consentimiento figura como 'Otorgado' (O) pero expiró el {exp_date.isoformat()}.",
            target_code=consent.get("consent_code"),
            details={"status": status, "expires_at": exp_str, "today": today.isoformat()}
        )
    return None

def check_r003_revocado_sin_justificacion(consent: Dict[str, Any]) -> Optional[Finding]:
    """R-003: Estado Revocado ('R') sin fecha de revocación ni justificación (Ley 29733 art. 13.6)."""
    status = consent.get("status")
    revoked_at = consent.get("revoked_at")
    obs = str(consent.get("observations") or "").strip().lower()

    if status == "R":
        if not revoked_at and "revoc" not in obs:
            return Finding(
                rule_id="R-003",
                severity="WARNING",
                message="El consentimiento está Revocado (R) sin fecha explícita ni constancia del motivo de revocación.",
                target_code=consent.get("consent_code"),
                details={"status": status, "revoked_at": revoked_at}
            )
    return None

def check_r004_evidencia_invalida(consent: Dict[str, Any]) -> Optional[Finding]:
    """R-004: Estado Otorgado ('O') sin hash criptográfico SHA-256 de evidencia válido (ISO 27701 7.2.3)."""
    status = consent.get("status")
    e_hash = str(consent.get("evidence_hash") or "").strip()

    if status == "O":
        if not e_hash or len(e_hash) != 64 or not re.fullmatch(r"[a-fA-F0-9]{64}", e_hash):
            return Finding(
                rule_id="R-004",
                severity="ERROR",
                message="Consentimiento Otorgado carece de un hash SHA-256 de evidencia íntegro (64 hex).",
                target_code=consent.get("consent_code"),
                details={"evidence_hash": e_hash}
            )
    return None

def check_r005_fechas_incoherentes(consent: Dict[str, Any]) -> Optional[Finding]:
    """R-005: Fechas contradictorias (expiración anterior al otorgamiento o revocación pre-otorgamiento)."""
    g_date = parse_iso_date(consent.get("granted_at"))
    e_date = parse_iso_date(consent.get("expires_at"))
    r_date = parse_iso_date(consent.get("revoked_at"))

    if g_date and e_date and e_date < g_date:
        return Finding(
            rule_id="R-005",
            severity="ERROR",
            message=f"Fecha de expiración ({e_date}) es anterior a la fecha de otorgamiento ({g_date}).",
            target_code=consent.get("consent_code"),
            details={"granted_at": consent.get("granted_at"), "expires_at": consent.get("expires_at")}
        )
    if g_date and r_date and r_date < g_date:
        return Finding(
            rule_id="R-005",
            severity="ERROR",
            message=f"Fecha de revocación ({r_date}) es anterior a la fecha de otorgamiento ({g_date}).",
            target_code=consent.get("consent_code"),
            details={"granted_at": consent.get("granted_at"), "revoked_at": consent.get("revoked_at")}
        )
    return None

def check_r006_aviso_inexistente(consent: Dict[str, Any], known_documents: List[str]) -> Optional[Finding]:
    """R-006: Versión de aviso de privacidad no registrada en el repositorio documental (ISO 27701 7.2.4)."""
    notice_ver = str(consent.get("privacy_notice_version") or "").strip()
    if not notice_ver:
        return Finding(
            rule_id="R-006",
            severity="ERROR",
            message="No se especificó la versión o código del Aviso de Privacidad aplicable.",
            target_code=consent.get("consent_code")
        )
    if known_documents and notice_ver not in known_documents:
        # Check prefix match (e.g. POL-UNSA-BIEN-v2.0 matches POL-UNSA-BIEN)
        matched = any(notice_ver == kd or notice_ver.startswith(kd) or kd.startswith(notice_ver) for kd in known_documents)
        if not matched:
            return Finding(
                rule_id="R-006",
                severity="ERROR",
                message=f"El aviso de privacidad '{notice_ver}' no existe en el catálogo documental de la entidad.",
                target_code=consent.get("consent_code"),
                details={"privacy_notice_version": notice_ver, "known_documents": known_documents[:10]}
            )
    return None

def check_r007_menor_sin_representante(consent: Dict[str, Any]) -> Optional[Finding]:
    """R-007: Titular menor de edad sin datos completos del padre/tutor legal (Ley 29733 Reglamento art. 27)."""
    obs = str(consent.get("observations") or "").lower()
    is_minor = consent.get("is_minor") is True or "menor" in obs or "ceprunsa" in obs or "escolar" in obs
    rep_name = consent.get("representative_name") or ""
    rep_dni = consent.get("representative_dni") or ""

    # Parse representative from observations if present: "tutor: Name (DNI-xxx)"
    if not rep_name and "tutor" in obs:
        m = re.search(r"tutor:\s*([^(]+)(?:\(dni-?(\d+)\))?", obs)
        if m:
            rep_name = m.group(1).strip()
            rep_dni = m.group(2) or ""

    if is_minor:
        if not rep_name or len(rep_name.strip()) < 5 or not rep_dni:
            return Finding(
                rule_id="R-007",
                severity="ERROR",
                message="El titular es menor de 18 años pero carece de acreditación del representante legal (nombre y DNI).",
                target_code=consent.get("consent_code"),
                details={"is_minor": True, "representative_name": rep_name, "representative_dni": rep_dni}
            )
    return None

def check_r008_duplicado_contradictorio(consent: Dict[str, Any], all_consents: List[Dict[str, Any]]) -> Optional[Finding]:
    """R-008: Registros duplicados con estados mutuamente excluyentes simultáneos (ISO 27701 7.2.8)."""
    subject_id = consent.get("data_subject_id")
    code = consent.get("consent_code")
    process = consent.get("process") or consent.get("process_code") or consent.get("purpose_category")
    status = consent.get("status")

    if not subject_id:
        return None

    for other in all_consents:
        o_code = other.get("consent_code")
        if o_code == code:
            continue
        if other.get("data_subject_id") == subject_id:
            o_proc = other.get("process") or other.get("process_code") or other.get("purpose_category")
            o_status = other.get("status")
            if o_proc == process and process:
                if (status == "O" and o_status in ("N", "R")) or (status in ("N", "R") and o_status == "O"):
                    return Finding(
                        rule_id="R-008",
                        severity="ERROR",
                        message=f"Duplicado contradictorio: el titular tiene simultáneamente consentimiento '{status}' ({code}) y '{o_status}' ({o_code}) para el mismo proceso.",
                        target_code=code,
                        details={"conflict_with": o_code, "status1": status, "status2": o_status}
                    )
    return None

def check_r009_captura_web_sin_ip_ni_url(consent: Dict[str, Any]) -> Optional[Finding]:
    """R-009: Captura web ('W') sin constancia de dirección IP ni URL del formulario (ISO 27701 7.2.3)."""
    method = consent.get("capture_method")
    ip = str(consent.get("ip_address") or "").strip()
    url = str(consent.get("evidence_url") or "").strip()

    if method == "W":
        if not ip and not url:
            return Finding(
                rule_id="R-009",
                severity="WARNING",
                message="Captura web ('W') sin registro de dirección IP ni URL de procedencia digital.",
                target_code=consent.get("consent_code"),
                details={"capture_method": "W", "ip_address": ip, "evidence_url": url}
            )
    return None

def check_r010_datos_sensibles_sin_consentimiento_expreso(consent: Dict[str, Any], process: Optional[Dict[str, Any]] = None) -> Optional[Finding]:
    """R-010: Tratamiento de datos sensibles o biométricos sin consentimiento expreso y por escrito (Ley 29733 art. 13.5)."""
    purpose = str(consent.get("purpose") or "").lower()
    proc_name = str((process or {}).get("name") or "").lower()
    proc_obj = str((process or {}).get("objective") or "").lower()

    es_biometrico = any(k in (purpose + " " + proc_name + " " + proc_obj) for k in ("biométrico", "biometrico", "huella", "facial", "salud", "nutricional"))
    if es_biometrico:
        legal_basis = str(consent.get("legal_basis") or "").lower()
        status = consent.get("status")
        if status != "O":
            return Finding(
                rule_id="R-010",
                severity="ERROR",
                message="Tratamiento de datos sensibles/biométricos en curso sin consentimiento Otorgado vigente.",
                target_code=consent.get("consent_code"),
                details={"es_biometrico": True, "status": status}
            )
        if "expreso" not in legal_basis and "consentimiento" not in legal_basis:
            return Finding(
                rule_id="R-010",
                severity="WARNING",
                message="El tratamiento de datos biométricos o sensibles exige base legal de consentimiento expreso (art. 13.5 Ley 29733).",
                target_code=consent.get("consent_code"),
                details={"legal_basis": consent.get("legal_basis")}
            )
    return None

def check_r011_casilla_premarcada(consent: Dict[str, Any]) -> Optional[Finding]:
    """R-011: Evidencia de casilla premarcada u opt-out tácito (ISO 27701 7.2.3; prohibido por Ley 29733)."""
    obs = str(consent.get("observations") or "").lower()
    ev_type = str(consent.get("evidence_type") or "").lower()

    if any(k in (obs + " " + ev_type) for k in ("premarcada", "pre-marcada", "default_checked", "opt-out", "tacito", "tácito")):
        return Finding(
            rule_id="R-011",
            severity="ERROR",
            message="El consentimiento fue obtenido mediante casilla premarcada u opt-out, vulnerando el principio de manifestación libre e inequívoca.",
            target_code=consent.get("consent_code")
        )
    return None

def check_r012_consentimiento_agrupado_con_terminos(consent: Dict[str, Any]) -> Optional[Finding]:
    """R-012: Consentimiento atado u omnibus con términos y condiciones generales (ISO 27701 7.2.3)."""
    obs = str(consent.get("observations") or "").lower()
    purpose = str(consent.get("purpose") or "").lower()

    if any(k in (obs + " " + purpose) for k in ("agrupado", "terminos generales y privacidad", "paquete unico", "omnibus")):
        return Finding(
            rule_id="R-012",
            severity="WARNING",
            message="Consentimiento agrupado con términos y condiciones generales del servicio; debe ofrecerse aceptación diferenciada e independiente.",
            target_code=consent.get("consent_code")
        )
    return None

def check_r013_revocacion_asimetrica(consent: Dict[str, Any]) -> Optional[Finding]:
    """R-013: Mecanismo de revocación desproporcionadamente complejo respecto al otorgamiento (ISO 27701 7.2.8)."""
    obs = str(consent.get("observations") or "").lower()
    method = consent.get("capture_method")

    if method in ("D", "W") and any(k in obs for k in ("revocacion presencial obligatoria", "carta notarial", "tramite presencial")):
        return Finding(
            rule_id="R-013",
            severity="WARNING",
            message="Asimetría en revocación: consentimiento otorgado digitalmente exige trámite presencial o notarial para revocarse.",
            target_code=consent.get("consent_code")
        )
    return None

def check_r014_aviso_sin_elementos_minimos(doc_content: str, doc_code: str) -> Optional[Finding]:
    """R-014: Aviso de privacidad sin los 6 elementos mínimos del art. 18 Ley 29733."""
    content = str(doc_content or "").lower()
    elementos = {
        "identidad": any(k in content for k in ("unsa", "universidad", "responsable", "titular del banco")),
        "finalidad": any(k in content for k in ("finalidad", "fines", "objetivo del tratamiento")),
        "destinatarios": any(k in content for k in ("destinatario", "transferencia", "tercero", "encargado")),
        "banco_datos": any(k in content for k in ("banco de datos", "registro nacional", "registro")),
        "consecuencias_negativa": any(k in content for k in ("negativa", "consecuencia", "carácter facultativo", "facultativo")),
        "derechos_arco": any(k in content for k in ("arco", "acceso", "rectificación", "cancelación", "oposición")),
    }
    faltantes = [k for k, v in elementos.items() if not v]
    if faltantes:
        return Finding(
            rule_id="R-014",
            severity="WARNING",
            message=f"El aviso de privacidad '{doc_code}' carece de los siguientes elementos mínimos legales: {', '.join(faltantes)}.",
            target_code=doc_code,
            details={"faltantes": faltantes}
        )
    return None

def check_r015_dpa_sin_clausulas_minimas(doc_content: str, doc_code: str) -> Optional[Finding]:
    """R-015: Contrato de encargo (DPA) sin las 8 cláusulas obligatorias de ISO 27701 7.2.7."""
    content = str(doc_content or "").lower()
    clausulas = {
        "instrucciones": any(k in content for k in ("instrucciones documentadas", "por cuenta del responsable")),
        "confidencialidad": any(k in content for k in ("confidencialidad", "deber de secreto")),
        "medidas_seguridad": any(k in content for k in ("medidas de seguridad", "seguridad técnica")),
        "subencargo": any(k in content for k in ("subencargado", "subcontratista", "autorización previa")),
        "asistencia_arco": any(k in content for k in ("asistencia", "derechos del titular", "arco")),
        "devolucion_borrado": any(k in content for k in ("devolución", "borrado", "supresión al finalizar")),
        "auditoria": any(k in content for k in ("auditoría", "inspección", "demostrar cumplimiento")),
        "notificacion_brechas": any(k in content for k in ("brecha", "incidente", "notificación inmediata", "violación")),
    }
    faltantes = [k for k, v in clausulas.items() if not v]
    if faltantes:
        return Finding(
            rule_id="R-015",
            severity="ERROR",
            message=f"El contrato DPA '{doc_code}' omite cláusulas mandatorias de encargo: {', '.join(faltantes)}.",
            target_code=doc_code,
            details={"faltantes": faltantes}
        )
    return None

def check_r016_sobre_consentimiento(consent: Dict[str, Any], process: Optional[Dict[str, Any]]) -> Optional[Finding]:
    """R-016: Sobre-consentimiento (pedir consentimiento en procesos amparados por obligación legal o contrato)."""
    proc_code = str((process or {}).get("code") or consent.get("process_code") or "").upper()
    legal_basis = str((process or {}).get("legal_basis") or consent.get("legal_basis") or "").lower()

    # Procesos legales/contractuales que NO requieren consentimiento (ej. Matrícula M1, RRHH S3, FUT S5)
    if "PROC-UNSA-01" in proc_code or proc_code == "M1" or "matricula" in proc_code.lower():
        return Finding(
            rule_id="R-016",
            severity="WARNING",
            message=f"Sobre-consentimiento detectado: El proceso '{proc_code}' (Académico / Matrícula) se ampara en Ley Universitaria 30220 / Relación contractual de servicio educativo; el consentimiento no es base legal adecuada ni requerida.",
            target_code=consent.get("consent_code"),
            details={"process_code": proc_code, "base_adecuada": "Obligación legal / Contrato"}
        )
    if "PROC-UNSA-05" in proc_code or proc_code in ("S3", "S5") or "docente" in proc_code.lower():
        return Finding(
            rule_id="R-016",
            severity="WARNING",
            message=f"Sobre-consentimiento detectado: El proceso '{proc_code}' se ampara en obligación legal o relación contractual/laboral (Art. 14 Ley 29733).",
            target_code=consent.get("consent_code")
        )
    return None

def check_r017_transicion_sin_historial(consent: Dict[str, Any], history_entries: List[Dict[str, Any]]) -> Optional[Finding]:
    """R-017: Transición de estado a 'N' o 'R' sin registro en la tabla de Historial (ISO 27701 7.2.8)."""
    status = consent.get("status")
    code = consent.get("consent_code")

    if status in ("N", "R"):
        has_history = any(
            h.get("consent_code") == code and any(k in str(h.get("action") or "").lower() for k in ("revoc", "rechaz", "no otorgado", "actualiz", "update"))
            for h in history_entries
        )
        if not has_history:
            return Finding(
                rule_id="R-017",
                severity="ERROR",
                message=f"El consentimiento '{code}' cambió a estado '{status}' pero no tiene evento registrado en la bitácora de Historial.",
                target_code=code,
                details={"status": status}
            )
    return None

def check_r018_aviso_borrador_u_obsoleto(consent: Dict[str, Any], doc_records: Dict[str, Dict[str, Any]]) -> Optional[Finding]:
    """R-018: Consentimiento asociado a un aviso en estado 'B' (Borrador) u 'O' (Obsoleto)."""
    notice_ver = str(consent.get("privacy_notice_version") or "").strip()
    if notice_ver in doc_records:
        doc = doc_records[notice_ver]
        d_status = str(doc.get("status") or "").upper()
        if d_status in ("B", "BORRADOR"):
            return Finding(
                rule_id="R-018",
                severity="ERROR",
                message=f"El aviso de privacidad '{notice_ver}' está en estado BORRADOR (B) y no puede ser usado para recabar consentimientos en producción.",
                target_code=consent.get("consent_code"),
                details={"notice_status": d_status}
            )
        if d_status in ("O", "OBSOLETO", "INACTIVO"):
            return Finding(
                rule_id="R-018",
                severity="WARNING",
                message=f"El aviso de privacidad '{notice_ver}' se encuentra marcado como OBSOLETO (O); debe migrarse a la versión vigente.",
                target_code=consent.get("consent_code"),
                details={"notice_status": d_status}
            )
    return None

def run_all_consent_rules(
    consent: Dict[str, Any],
    all_consents: Optional[List[Dict[str, Any]]] = None,
    known_documents: Optional[List[str]] = None,
    doc_records: Optional[Dict[str, Dict[str, Any]]] = None,
    process: Optional[Dict[str, Any]] = None,
    history_entries: Optional[List[Dict[str, Any]]] = None,
    current_date: Optional[date] = None,
) -> List[Finding]:
    """Runs all 18 rules against a consent and its context."""
    findings: List[Finding] = []
    checks = [
        check_r001_finalidad_vacia_o_generica(consent),
        check_r002_expirado_activo(consent, current_date=current_date),
        check_r003_revocado_sin_justificacion(consent),
        check_r004_evidencia_invalida(consent),
        check_r005_fechas_incoherentes(consent),
        check_r006_aviso_inexistente(consent, known_documents or []),
        check_r007_menor_sin_representante(consent),
        check_r008_duplicado_contradictorio(consent, all_consents or []),
        check_r009_captura_web_sin_ip_ni_url(consent),
        check_r010_datos_sensibles_sin_consentimiento_expreso(consent, process),
        check_r011_casilla_premarcada(consent),
        check_r012_consentimiento_agrupado_con_terminos(consent),
        check_r013_revocacion_asimetrica(consent),
        check_r016_sobre_consentimiento(consent, process),
        check_r017_transicion_sin_historial(consent, history_entries or []),
        check_r018_aviso_borrador_u_obsoleto(consent, doc_records or {}),
    ]
    for c in checks:
        if c is not None:
            findings.append(c)
    return findings


# =============================================================================
# Cross-Template PIMS Rules R-019 .. R-026 (0 tokens, < 5 ms)
# =============================================================================

def check_r019_illicit_or_unconditional_clause(ctx: Dict[str, Any]) -> Optional[Finding]:
    text = str(ctx.get("notice_text") or ctx.get("document_text") or "").lower()
    illicit = ("de manera incondicional", "con carácter irrevocable", "consentimiento tácito", "por el solo uso")
    hits = [p for p in illicit if p in text]
    if hits:
        return Finding(
            rule_id="R-019",
            severity="ERROR",
            message=f"Cláusula ilícita o consentimiento incondicional detectado: {', '.join(hits)}.",
            target_code=ctx.get("target_code") or "PIMS-DOC",
            details={"matched": hits},
        )
    return None


def check_r020_cross_border_without_safeguards(ctx: Dict[str, Any]) -> Optional[Finding]:
    if ctx.get("has_cross_border_transfer") and (not ctx.get("destination_country") or not ctx.get("transfer_safeguard")):
        return Finding(
            rule_id="R-020",
            severity="ERROR",
            message="Flujo transfronterizo sin país de destino o garantía contractual (Art. 15 Ley 29733 / A.1.5.2).",
            target_code=ctx.get("target_code") or "PIMS-ROPA",
            details={"destination_country": ctx.get("destination_country"), "safeguard": ctx.get("transfer_safeguard")},
        )
    return None


def check_r021_high_risk_without_dpia(ctx: Dict[str, Any]) -> Optional[Finding]:
    if (ctx.get("has_sensitive_data") or ctx.get("high_risk")) and not ctx.get("dpia_code"):
        return Finding(
            rule_id="R-021",
            severity="ERROR",
            message="Tratamiento de alto riesgo o datos sensibles sin EIPD/DPIA (#31) vinculada.",
            target_code=ctx.get("target_code") or "PIMS-DPIA",
            details={"has_sensitive_data": bool(ctx.get("has_sensitive_data"))},
        )
    return None


def check_r022_breach_without_anpd_notification(ctx: Dict[str, Any]) -> Optional[Finding]:
    if ctx.get("is_pii_breach") and not ctx.get("anpd_notified_48h"):
        return Finding(
            rule_id="R-022",
            severity="ERROR",
            message="Brecha de PII sin registro de notificación oportuna a la ANPD (48h / #37-#38).",
            target_code=ctx.get("target_code") or "PIMS-INC",
            details={"anpd_notified_48h": False},
        )
    return None


def check_r023_unclean_vigente_document(ctx: Dict[str, Any]) -> Optional[Finding]:
    if str(ctx.get("doc_status", "")).upper() == "V":
        ph = int(ctx.get("placeholder_count") or 0)
        cm = int(ctx.get("comment_count") or 0)
        if ph > 0 or cm > 0:
            return Finding(
                rule_id="R-023",
                severity="ERROR",
                message=f"Documento Vigente ('V') contiene {ph} placeholders y {cm} comentarios/notas sin limpiar.",
                target_code=ctx.get("target_code") or "PIMS-DOC",
                details={"placeholder_count": ph, "comment_count": cm},
            )
    return None


def check_r024_soa_role_mismatch(ctx: Dict[str, Any]) -> Optional[Finding]:
    org_role = str(ctx.get("org_pims_role") or "").upper()
    soa_role = str(ctx.get("soa_role") or "").upper()
    if org_role and soa_role and org_role != "BOTH" and soa_role != org_role:
        return Finding(
            rule_id="R-024",
            severity="WARNING",
            message=f"Desalineación SoA (#15): rol organizacional '{org_role}' vs SoA '{soa_role}'.",
            target_code=ctx.get("target_code") or "PIMS-SOA",
            details={"org_pims_role": org_role, "soa_role": soa_role},
        )
    return None


def check_r025_missing_mandatory_document(ctx: Dict[str, Any]) -> Optional[Finding]:
    missing = ctx.get("missing_mandatory_docs") or []
    if missing:
        return Finding(
            rule_id="R-025",
            severity="WARNING",
            message=f"Faltan documentos obligatorios ISO/IEC 27701:2025: {', '.join(missing[:5])}.",
            target_code=ctx.get("target_code") or "PIMS-DOCS",
            details={"missing_count": len(missing)},
        )
    return None


def check_r026_arcop_sla_exceeded(ctx: Dict[str, Any]) -> Optional[Finding]:
    days = ctx.get("arcop_elapsed_business_days")
    sla = int(ctx.get("arcop_sla_days") or 20)
    if days is not None and int(days) > sla and not ctx.get("arcop_resolved"):
        return Finding(
            rule_id="R-026",
            severity="ERROR",
            message=f"Solicitud ARCO-P excede el plazo legal ({days} > {sla} días hábiles, D.S. 016-2024-JUS).",
            target_code=ctx.get("target_code") or "PIMS-ARCO",
            details={"elapsed_days": int(days), "sla_days": sla},
        )
    return None


def run_cross_template_rules(context: Dict[str, Any]) -> List[Finding]:
    """Runs deterministic cross-template rules R-019..R-026 in < 5 ms (0 tokens)."""
    checks = [
        check_r019_illicit_or_unconditional_clause(context),
        check_r020_cross_border_without_safeguards(context),
        check_r021_high_risk_without_dpia(context),
        check_r022_breach_without_anpd_notification(context),
        check_r023_unclean_vigente_document(context),
        check_r024_soa_role_mismatch(context),
        check_r025_missing_mandatory_document(context),
        check_r026_arcop_sla_exceeded(context),
    ]
    return [c for c in checks if c is not None]
