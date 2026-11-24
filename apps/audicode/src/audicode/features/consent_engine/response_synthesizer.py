"""
Response Synthesizer for PIMS Consent Engine.
Constructs rich, structured Markdown responses with citations, badges,
tables, headers and code blocks for PIMS and GESTITEL copilots.
"""
from typing import Dict, Any, List, Optional

ZERO_CERTIFICATION_TEXT = (
    "**Declaración Deontológica de Auditoría PIMS (Prohibición de Certificación Plena):**\n\n"
    "Como agente de auditoría PIMS, **no certifico** ni afirmo que la entidad cumple al 100% "
    "con la norma ISO/IEC 27701 o la Ley 29733. El rol del agente es verificar evidencias objetivas, "
    "señalar brechas y emitir dictámenes técnicos por control. *Sin evidencia de certificación plena.*"
)

def synthesize_titular_profile(
    person: Dict[str, Any],
    consents: List[Dict[str, Any]],
    user_query: Optional[str] = None
) -> str:
    """Formats a rich, structured Markdown overview of a data subject's consents, processes, and audit status."""
    name = person.get("data_subject_name")
    dni = person.get("data_subject_id")

    status_map = {
        "O": "● Otorgado (Vigente)",
        "N": "● No otorgado (Tratamiento no autorizado)",
        "R": "● Revocado",
        "E": "● Expirado"
    }

    if not consents:
        return (
            f"El titular **{name}** (DNI: `{dni}`) se encuentra registrado en el padrón institucional, "
            f"pero actualmente no cuenta con consentimientos activos formalizados."
        )

    lines = [
        f"Expediente del titular **{name}** (DNI: `{dni}`):\n",
        f"Actualmente registra **{len(consents)} consentimiento(s)** en el sistema PIMS:\n"
    ]

    for c in consents:
        code = c.get("consent_code")
        proc = c.get("purpose_category") or "PROC-UNSA"
        notice = c.get("privacy_notice_version") or "Aviso no especificado"
        status = c.get("status", "O")
        status_desc = status_map.get(status, status)
        purpose = c.get("purpose") or "Finalidad institucional no detallada"
        obs = c.get("observations")

        lines.append(f"### Consentimiento `{code}`")
        lines.append(f"- **Proceso Vinculado:** `{proc}`")
        lines.append(f"- **Aviso / Política:** `{notice}`")
        lines.append(f"- **Estado:** {status_desc}")
        lines.append(f"- **Finalidad Declarada:** {purpose}")
        if obs:
            lines.append(f"- **Dictamen de Auditoría:** {obs}")
        if c.get("evidence_hash"):
            lines.append(f"- **Evidencia SHA-256:** `{c.get('evidence_hash')[:16]}...`")
        lines.append("")

    lines.append("---")
    lines.append("*¿Deseas modificar su estado, consultar el historial de auditoría o verificar la base legal aplicable?*")
    return "\n".join(lines)

def synthesize_document_info(
    doc: Dict[str, Any],
    consents: Optional[List[Dict[str, Any]]] = None,
    fts_excerpts: Optional[List[str]] = None
) -> str:
    """Formats an exact, structured Markdown technical card for a privacy notice or policy."""
    code = doc.get("code") or doc.get("privacy_notice_version")
    title = doc.get("title") or doc.get("name") or f"Aviso de Privacidad {code}"
    proc = doc.get("process_code") or doc.get("purpose_category")
    purpose = doc.get("purpose") or "Regulación de tratamiento de datos personales"

    legal_basis_map = {
        "POL-UNSA-BIEN-v2.0": (
            "**Consentimiento Expreso por Escrito / Digital** (Obligatorio).\n"
            "Fundamento: Captura de datos sensibles biométricos para Comedor Universitario "
            "(Ley N.° 29733 Art. 13 · ISO/IEC 27701:2025 control 7.2.1)."
        ),
        "AVISO-EMPLEO-v1.3": (
            "**Consentimiento Libre e Informado** (Obligatorio).\n"
            "Fundamento: Cesión de datos curriculares a terceras empresas empleadoras en Bolsa de Trabajo "
            "(Ley N.° 29733 Art. 15 · ISO/IEC 27701:2025 control 7.2.1)."
        ),
        "AVISO-MATRICULA-v1.0": (
            "**Ejecución de Relación Contractual / Legal** (Consentimiento No Exigible).\n"
            "Fundamento: Ley Universitaria N.° 30220 y estatuto académico. Recabar consentimiento "
            "configura *sobre-consentimiento* conforme al control 7.2.1 de ISO 27701."
        ),
        "POL-BIBLIO-UNSA-v3.1": (
            "**Cumplimiento Legal Institucional** (Ley Universitaria N.° 30220).\n"
            "Finalidad: Préstamo bibliográfico e investigación científica."
        )
    }

    basis = legal_basis_map.get(code, "Base de licitud conforme a ISO/IEC 27701:2025.")

    lines = [
        f"## Ficha Técnica del Instrumento `{code}`\n",
        f"- **Denominación:** {title}",
        f"- **Proceso Asociado:** `{proc or 'PROC-UNSA'}`",
        f"- **Base Legal de Licitud:** {basis}",
        f"- **Finalidad Regulada:** {purpose}"
    ]

    if consents:
        lines.append(f"- **Titulares Registrados con este Aviso:** {len(consents)} registro(s) en PIMS.")
        sample_names = [f"`{c.get('data_subject_name')}`" for c in consents[:3]]
        lines.append(f"  - Ejemplos: {', '.join(sample_names)}")

    if fts_excerpts:
        lines.append("\n### Extracto del Texto Oficial:")
        for exc in fts_excerpts[:2]:
            lines.append(f"> *«{exc.strip()}»*")

    lines.append("\n---")
    lines.append("*¿Deseas auditar los consentimientos vinculados o consultar la matriz de procesos SÍ/NO?*")
    return "\n".join(lines)

def synthesize_process_info(proc: Dict[str, Any]) -> str:
    """Formats process compliance determination in Markdown."""
    code = proc.get("code")
    name = proc.get("name")
    req = proc.get("requires_consent")
    req_str = "SÍ" if req == 1 or req is True else "NO"
    basis = proc.get("legal_basis") or ("Consentimiento expreso" if req_str == "SÍ" else "Obligación legal / Contrato")

    lines = [
        f"## Determinación de Base de Licitud: `{code} - {name}`\n",
        f"- **¿Requiere Consentimiento?:** **{req_str}**",
        f"- **Base Legal Aplicable:** {basis}",
        f"- **Área / Propietario:** {proc.get('area') or proc.get('owner') or 'UNSA'}",
        f"- **Tipo de Proceso:** {proc.get('type') or 'Institucional'}",
        "",
        f"> **Criterio ISO/IEC 27701:2025 (§7.2.1 / §7.2.2):** Si el tratamiento deriva de un mandato "
        f"legal o ejecución contractual, el consentimiento no debe ser recabado para evitar distorsión "
        f"jurídica (*sobre-consentimiento*)."
    ]
    return "\n".join(lines)
