"""
document_auditor.py
Forensic PIMS Document Auditor for Privacy Notices (Art. 18 Ley 29733 & ISO 27701 A.1.3.3)
and Data Processing Agreements / DPAs (Art. 21 Ley 29733 & ISO 27701 §7.2.7).
Supports PDF (fitz), DOCX (python-docx), TXT, and Markdown files.
"""
import io
import re
import hashlib
from typing import Dict, Any, List, Optional, Tuple

logger = None
try:
    import logging
    logger = logging.getLogger("consent_engine.document_auditor")
except Exception:
    pass


def compute_sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def extract_text_from_file_bytes(content: bytes, filename: str) -> str:
    """Extracts raw text from PDF, DOCX, TXT, or MD files."""
    fn_lower = filename.lower().strip()

    if fn_lower.endswith(".pdf"):
        import fitz  # PyMuPDF
        doc = fitz.open(stream=content, filetype="pdf")
        pages_text = []
        for i in range(len(doc)):
            page = doc[i]
            pages_text.append(page.get_text("text"))
        doc.close()
        return "\n\n".join(pages_text).strip()

    elif fn_lower.endswith(".docx"):
        import docx
        doc = docx.Document(io.BytesIO(content))
        lines = []
        for p in doc.paragraphs:
            if p.text.strip():
                lines.append(p.text.strip())
        for table in doc.tables:
            for row in table.rows:
                row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
                if row_text:
                    lines.append(row_text)
        return "\n".join(lines).strip()

    else:
        # Default text decode
        try:
            return content.decode("utf-8").strip()
        except UnicodeDecodeError:
            return content.decode("latin-1", errors="replace").strip()


def find_matching_excerpt(text: str, keywords: List[str], max_len: int = 180) -> Optional[str]:
    """Finds the most relevant text excerpt containing one or more keywords."""
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    for line in lines:
        line_lower = line.lower()
        if any(kw in line_lower for kw in keywords):
            return line[:max_len] + ("..." if len(line) > max_len else "")
    return None


def audit_privacy_notice(text: str, filename: str = "Aviso.pdf", doc_code: Optional[str] = None) -> Dict[str, Any]:
    """
    Audits a Privacy Notice / Política de Privacidad against the 6 mandatory elements
    of Art. 18 of Ley N.° 29733 (Peru) and ISO/IEC 27701:2025 A.1.3.3 / A.1.3.4.
    """
    text_lower = text.lower()
    code = doc_code or "AVISO-AUDIT"

    elements_spec = [
        {
            "id": "identidad",
            "name": "1. Identidad y domicilio del titular del banco de datos (Responsable)",
            "norm": "Art. 18 inc. a Ley 29733 / ISO 27701 A.1.3.3",
            "keywords": ["unsa", "universidad", "responsable", "titular del banco", "domicilio", "arequipa", "santa catalina"],
            "required": True
        },
        {
            "id": "finalidad",
            "name": "2. Finalidad o finalidades determinadas, explícitas y lícitas",
            "norm": "Art. 18 inc. b Ley 29733 / ISO 27701 A.1.3.3",
            "keywords": ["finalidad", "finalidades", "fines", "objetivo del tratamiento", "propósito"],
            "required": True
        },
        {
            "id": "destinatarios",
            "name": "3. Destinatarios o categorías de destinatarios (Transferencias / Encargados)",
            "norm": "Art. 18 inc. c Ley 29733 / ISO 27701 A.1.3.3",
            "keywords": ["destinatario", "transferencia", "tercero", "encargado", "cesión", "compartir"],
            "required": True
        },
        {
            "id": "banco_datos",
            "name": "4. Existencia del banco de datos personales y registro oficial ANPDP",
            "norm": "Art. 18 inc. d Ley 29733",
            "keywords": ["banco de datos", "registro nacional", "código de registro", "anpdp", "fichero"],
            "required": True
        },
        {
            "id": "consecuencias_negativa",
            "name": "5. Carácter obligatorio o facultativo y consecuencias de la negativa",
            "norm": "Art. 18 inc. e Ley 29733",
            "keywords": ["facultativo", "obligatorio", "negativa", "consecuencia", "no entregar", "carácter"],
            "required": True
        },
        {
            "id": "derechos_arco",
            "name": "6. Procedimiento para el ejercicio de derechos ARCO (Acceso, Rectificación, Cancelación, Oposición)",
            "norm": "Art. 18 inc. f Ley 29733 / ISO 27701 A.1.3.4",
            "keywords": ["arco", "acceso", "rectificación", "cancelación", "oposición", "derechos del titular", "solicitud"],
            "required": True
        }
    ]

    elements_result = []
    missing_count = 0
    findings = []

    for spec in elements_spec:
        matched = any(kw in text_lower for kw in spec["keywords"])
        excerpt = find_matching_excerpt(text, spec["keywords"]) if matched else None

        if matched:
            status = "CONFORME"
        else:
            status = "AUSENTE"
            missing_count += 1
            findings.append({
                "rule_id": "R-014",
                "severity": "WARNING",
                "element": spec["id"],
                "message": f"Omisión legal: No se detectó constancia explícita de '{spec['name']}' ({spec['norm']})."
            })

        elements_result.append({
            "id": spec["id"],
            "name": spec["name"],
            "norm": spec["norm"],
            "status": status,
            "evidence_quote": excerpt or "Sin evidencia textual explícita."
        })

    # Scoring
    total_elements = len(elements_spec)
    compliant_elements = total_elements - missing_count
    score = round((compliant_elements / total_elements) * 100.0, 1)

    if missing_count == 0:
        verdict = "CONFORME"
        summary = "El Aviso de Privacidad cumple con los 6 elementos obligatorios del Art. 18 de la Ley N.° 29733."
    elif missing_count <= 2:
        verdict = "OBSERVADO"
        summary = f"Aviso Observado: Faltan {missing_count} de los 6 elementos del Art. 18 de la Ley N.° 29733."
    else:
        verdict = "BLOQUEADO"
        summary = f"Aviso Bloqueado: Omite {missing_count} elementos mandatorios de la Ley N.° 29733 e ISO 27701."

    return {
        "document_type": "privacy_notice",
        "document_type_label": "Aviso o Política de Privacidad",
        "filename": filename,
        "doc_code": code,
        "score": score,
        "verdict": verdict,
        "summary": summary,
        "elements_evaluated": total_elements,
        "elements_compliant": compliant_elements,
        "elements_missing": missing_count,
        "elements": elements_result,
        "findings": findings
    }


def audit_processor_contract(text: str, filename: str = "DPA.docx", doc_code: Optional[str] = None) -> Dict[str, Any]:
    """
    Audits a Data Processing Agreement (DPA) / Contrato de Encargo against the 8 mandatory clauses
    under ISO/IEC 27701:2025 §7.2.7 (Table A.2) and Art. 21 of Ley N.° 29733 (Peru).
    """
    text_lower = text.lower()
    code = doc_code or "DPA-AUDIT"

    clauses_spec = [
        {
            "id": "instrucciones",
            "name": "1. Tratamiento únicamente bajo instrucciones documentadas del responsable",
            "norm": "ISO 27701 §7.2.7 a) / Art. 21 Ley 29733",
            "keywords": ["instrucciones documentadas", "por cuenta del responsable", "instrucciones escritas", "fines encomendados"],
            "required": True
        },
        {
            "id": "confidencialidad",
            "name": "2. Deber de confidencialidad y secreto para el personal del encargado",
            "norm": "ISO 27701 §7.2.7 b) / Art. 17 Ley 29733",
            "keywords": ["confidencialidad", "deber de secreto", "compromiso de secreto", "no divulgar"],
            "required": True
        },
        {
            "id": "medidas_seguridad",
            "name": "3. Medidas de seguridad técnicas y organizativas adecuadas",
            "norm": "ISO 27701 §7.2.7 c) / ISO 27001",
            "keywords": ["medidas de seguridad", "seguridad técnica", "cifrado", "control de acceso", "salvaguardas"],
            "required": True
        },
        {
            "id": "subencargo",
            "name": "4. Régimen de subcontratación / subencargo sujeto a autorización previa",
            "norm": "ISO 27701 §7.2.7 d)",
            "keywords": ["subcontratación", "subencargo", "subcontratista", "autorización previa", "subencargado"],
            "required": True
        },
        {
            "id": "asistencia_arco",
            "name": "5. Deber de asistencia al responsable para responder derechos ARCO",
            "norm": "ISO 27701 §7.2.7 e) / Art. 18 Ley 29733",
            "keywords": ["asistencia", "derechos del titular", "arco", "solicitud del titular", "atención"],
            "required": True
        },
        {
            "id": "devolucion_borrado",
            "name": "6. Supresión o devolución de todos los datos personales a la finalización",
            "norm": "ISO 27701 §7.2.7 f) / Art. 21 Ley 29733",
            "keywords": ["devolución", "borrado", "supresión", "destrucción", "finalización del servicio", "término del contrato"],
            "required": True
        },
        {
            "id": "auditoria",
            "name": "7. Colaboración en auditorías e inspecciones promovidas por el responsable",
            "norm": "ISO 27701 §7.2.7 g)",
            "keywords": ["auditoría", "auditorias", "inspección", "demostrar cumplimiento", "verificación"],
            "required": True
        },
        {
            "id": "notificacion_brechas",
            "name": "8. Obligación de notificación inmediata de incidentes y brechas de seguridad",
            "norm": "ISO 27701 §7.2.7 h) / ISO 27001 A.16",
            "keywords": ["brecha", "incidente", "notificación inmediata", "violación de seguridad", "fuga de datos"],
            "required": True
        }
    ]

    clauses_result = []
    missing_count = 0
    findings = []

    for spec in clauses_spec:
        matched = any(kw in text_lower for kw in spec["keywords"])
        excerpt = find_matching_excerpt(text, spec["keywords"]) if matched else None

        if matched:
            status = "CONFORME"
        else:
            status = "AUSENTE"
            missing_count += 1
            findings.append({
                "rule_id": "R-015",
                "severity": "ERROR",
                "clause": spec["id"],
                "message": f"Cláusula DPA omitida: Falta '{spec['name']}' ({spec['norm']})."
            })

        clauses_result.append({
            "id": spec["id"],
            "name": spec["name"],
            "norm": spec["norm"],
            "status": status,
            "evidence_quote": excerpt or "Sin evidencia contractual explícita."
        })

    # Scoring
    total_clauses = len(clauses_spec)
    compliant_clauses = total_clauses - missing_count
    score = round((compliant_clauses / total_clauses) * 100.0, 1)

    if missing_count == 0:
        verdict = "CONFORME"
        summary = "El contrato DPA cumple con las 8 cláusulas obligatorias de encargo de tratamiento (ISO 27701 §7.2.7 y Art. 21 Ley 29733)."
    elif missing_count <= 2:
        verdict = "OBSERVADO"
        summary = f"DPA Observado: Omitió {missing_count} de las 8 cláusulas mandatorias de encargo."
    else:
        verdict = "BLOQUEADO"
        summary = f"DPA Bloqueado: Carece de {missing_count} salvaguardas contractuales críticas exigidas por ISO 27701."

    return {
        "document_type": "processor_dpa",
        "document_type_label": "Acuerdo de Encargo de Tratamiento (DPA)",
        "filename": filename,
        "doc_code": code,
        "score": score,
        "verdict": verdict,
        "summary": summary,
        "clauses_evaluated": total_clauses,
        "clauses_compliant": compliant_clauses,
        "clauses_missing": missing_count,
        "clauses": clauses_result,
        "findings": findings
    }


def audit_document_bytes(content: bytes, filename: str, doc_type: Optional[str] = "auto") -> Dict[str, Any]:
    """
    Main entry point for auditing an uploaded document (.pdf, .docx, .txt, .md).
    Returns complete forensic analysis with SHA-256 hash.
    """
    file_hash = compute_sha256(content)
    raw_text = extract_text_from_file_bytes(content, filename)

    if not raw_text or len(raw_text.strip()) < 15:
        return {
            "success": False,
            "error": "El archivo subido está vacío o no contiene texto legible.",
            "filename": filename,
            "evidence_hash": file_hash
        }

    # Detect document type if auto
    dt = (doc_type or "auto").lower().strip()
    if dt == "auto":
        text_lower = raw_text.lower()
        dpa_signals = sum(1 for kw in ["encargado", "subcontratista", "dpa", "prestador de servicios", "por cuenta del responsable"] if kw in text_lower)
        notice_signals = sum(1 for kw in ["aviso de privacidad", "política de privacidad", "banco de datos", "titular de los datos", "derechos arco"] if kw in text_lower)
        if dpa_signals > notice_signals:
            dt = "dpa"
        else:
            dt = "notice"

    if dt in ("dpa", "contract", "contrato"):
        result = audit_processor_contract(raw_text, filename=filename)
    else:
        result = audit_privacy_notice(raw_text, filename=filename)

    result["success"] = True
    result["file_size_bytes"] = len(content)
    result["text_length_chars"] = len(raw_text)
    result["evidence_hash"] = file_hash
    result["raw_text_excerpt"] = raw_text[:500] + ("..." if len(raw_text) > 500 else "")

    return result
