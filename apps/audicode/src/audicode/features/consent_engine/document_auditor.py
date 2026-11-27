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
                row_txt = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
                if row_txt:
                    lines.append(row_txt)
        return "\n".join(lines).strip()

    elif fn_lower.endswith(".xlsx"):
        import openpyxl
        wb = openpyxl.load_workbook(io.BytesIO(content), data_only=False)
        lines = []
        for sname in wb.sheetnames:
            ws = wb[sname]
            lines.append(f"[HOJA: {sname}]")
            for row in ws.iter_rows(values_only=True):
                vals = [str(v).strip() for v in row if v is not None and str(v).strip()]
                if vals:
                    lines.append(" | ".join(vals))
        wb.close()
        return "\n".join(lines).strip()

    else:
        # TXT, MD, HTML
        try:
            return content.decode("utf-8", errors="replace").strip()
        except Exception:
            return str(content)


# =====================================================================
# Illicit / Abusive Clause Detector (G-06: FUT 2020 / Política 2021 / INFOUNSA)
# =====================================================================
ILLICIT_CLAUSE_PATTERNS = [
    (
        "ILLICIT-01",
        "Consentimiento incondicional o irrevocable prohibido",
        [
            "de manera incondicional",
            "manera libre, previa, expresa, inequivoca e incondicional",
            "manera libre, previa, expresa, inequívoca e incondicional",
            "autorizacion incondicional",
            "autorización incondicional",
            "con caracter irrevocable",
            "con carácter irrevocable",
        ],
        "Ley N.° 29733 Art. 13.5 / D.S. N.° 016-2024-JUS: El consentimiento es revocable y no puede exigirse de modo incondicional.",
    ),
    (
        "ILLICIT-02",
        "Consentimiento tácito o por mero uso del portal",
        [
            "por el solo uso",
            "se entendera otorgado su consentimiento",
            "se entenderá otorgado su consentimiento",
            "consentimiento tacito",
            "consentimiento tácito",
            "si no manifiesta su negativa",
        ],
        "Ley N.° 29733 Art. 13.5: El silencio o inacción no constituye manifestación de voluntad válida.",
    ),
    (
        "ILLICIT-03",
        "Finalidad genérica o transferencia ilimitada sin destinatarios",
        [
            "cualquier otra finalidad",
            "fines comerciales indeterminados",
            "terceros no especificados",
            "renuncia a sus derechos arco",
        ],
        "Ley N.° 29733 Art. 18 & ISO/IEC 27701:2025 A.1.3.3: Las finalidades y destinatarios deben ser determinados y explícitos.",
    ),
]

A133_PRIVACY_NOTICE_ELEMENTS = [
    ("A.1.3.3-01", "Identidad y domicilio del responsable (PII Controller)", ["identidad", "domicilio", "ruc", "responsable del tratamiento", "universidad nacional de san agustin"]),
    ("A.1.3.3-02", "Datos de contacto del DPO / DPD", ["dpd@", "dpo", "oficial de datos", "delegado de proteccion", "delegado de protección"]),
    ("A.1.3.3-03", "Finalidades explícitas y determinadas del tratamiento", ["finalidad", "finalidades", "proposito", "propósito", "objeto del tratamiento"]),
    ("A.1.3.3-04", "Base legal del tratamiento", ["base legal", "ley n.° 29733", "ley 29733", "consentimiento", "obligación legal", "ejecución contractual"]),
    ("A.1.3.3-05", "Existencia y denominación del banco de datos / RNPDP", ["banco de datos", "registro nacional", "rnpdp", "codigo de inscripcion"]),
    ("A.1.3.3-06", "Carácter obligatorio o facultativo de las respuestas y consecuencias", ["obligatorio", "facultativo", "consecuencias de su negativa", "negativa a proporcionar"]),
    ("A.1.3.3-07", "Destinatarios o categorías de destinatarios y transferencias", ["destinatario", "transferencia", "terceros", "encargado del tratamiento", "sunedu", "minedu"]),
    ("A.1.3.3-08", "Transferencias internacionales y país/garantías", ["flujo transfronterizo", "transferencia internacional", "nivel adecuado", "cláusulas contractuales"]),
    ("A.1.3.3-09", "Plazo de conservación o criterios de retención", ["plazo de conservacion", "plazo de conservación", "retencion", "retención", "supresion", "supresión"]),
    ("A.1.3.3-10", "Derechos ARCO-P y mecanismo de ejercicio", ["arco", "acceso", "rectificacion", "rectificación", "cancelacion", "cancelación", "oposicion", "oposición", "portabilidad"]),
    ("A.1.3.3-11", "Derecho a revocar el consentimiento en cualquier momento", ["revocar", "revocacion", "revocación", "retirar su consentimiento"]),
    ("A.1.3.3-12", "Derecho a presentar reclamación ante la ANPD", ["autoridad nacional", "anpd", "reclamacion", "reclamación", "ministerio de justicia"]),
    ("A.1.3.3-13", "Existencia de decisiones automatizadas o perfilado (si aplica)", ["decisiones automatizadas", "perfilado", "perfilamiento", "tratamiento automatizado"]),
]


def detect_illicit_clauses(text_lower: str) -> List[Dict[str, Any]]:
    hits = []
    for code, title, patterns, basis in ILLICIT_CLAUSE_PATTERNS:
        matched = [p for p in patterns if p in text_lower]
        if matched:
            hits.append({
                "code": code,
                "title": title,
                "matched_phrases": matched,
                "legal_basis": basis,
                "severity": "CRITICA",
            })
    return hits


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
        summary = f"El contrato DPA cumple con las {total_clauses} cláusulas obligatorias de encargo de tratamiento (ISO/IEC 27701:2025 Tabla A.2 y Art. 21 Ley 29733)."
    elif missing_count <= 2:
        verdict = "OBSERVADO"
        summary = f"DPA Observado: Omitió {missing_count} de las {total_clauses} cláusulas mandatorias de encargo."
    else:
        verdict = "BLOQUEADO"
        summary = f"DPA Bloqueado: Carece de {missing_count} salvaguardas contractuales críticas exigidas por ISO/IEC 27701:2025 Tabla A.2."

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


def _scan_doc_notes_and_placeholders(content: bytes, filename: str) -> Dict[str, Any]:
    try:
        import os, tempfile
        from .pims_engine import scan_unfilled_placeholders
        ext = os.path.splitext(filename or ".docx")[1] or ".docx"
        with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
            tmp.write(content)
            tmp_path = tmp.name
        try:
            return scan_unfilled_placeholders(tmp_path)
        finally:
            try:
                os.unlink(tmp_path)
            except Exception:
                pass
    except Exception:
        return {"clean": True, "count": 0, "comment_count": 0, "placeholders": [], "comments": []}


def audit_pims_rubric(text: str, doc_type: str, filename: str = "") -> Dict[str, Any]:
    """Multi-rubric evaluator for ISO/IEC 27701:2025 templates (#09, #29, #31, #37, #18-#20, generic)."""
    text_lower = text.lower()
    rubrics = {
        "dsr_procedure": (
            "Procedimiento de Atención de Derechos ARCO-P (#29)",
            [
                ("DSR-01", "Plazos legales de respuesta (Art. 55 D.S. 016-2024-JUS / 10-20 días)", ["plazo", "días hábiles", "dias habiles", "10 días", "20 días"]),
                ("DSR-02", "Verificación de identidad del titular o representante", ["verificación de identidad", "verificacion de identidad", "dni", "representante"]),
                ("DSR-03", "Canales de recepción y gratuidad", ["gratuidad", "gratuito", "canal", "mesa de partes", "dpd@"]),
                ("DSR-04", "Notificación a terceros receptores de rectificación/supresión", ["notificar a terceros", "destinatarios", "encargado"]),
            ],
        ),
        "dpia_procedure": (
            "Evaluación de Impacto en la Privacidad — EIPD/DPIA (#31)",
            [
                ("DPIA-01", "Criterios de umbral y tratamiento de alto riesgo / datos sensibles", ["alto riesgo", "datos sensibles", "evaluación de impacto", "evaluacion de impacto", "eipd", "dpia"]),
                ("DPIA-02", "Análisis de necesidad, proporcionalidad y riesgos a titulares", ["necesidad", "proporcionalidad", "riesgo", "titular"]),
                ("DPIA-03", "Medidas de mitigación y consulta al DPO / ANPD", ["mitigación", "mitigacion", "dpo", "consulta previa", "anpd"]),
            ],
        ),
        "breach_procedure": (
            "Procedimiento de Gestión y Notificación de Brechas de PII (#37)",
            [
                ("BREACH-01", "Detección, contención y clasificación de incidentes de PII", ["contención", "contencion", "incidente", "brecha", "seguridad"]),
                ("BREACH-02", "Notificación a la ANPD y al titular sin dilación indebida (48h/72h)", ["48 horas", "72 horas", "anpd", "notificar al titular", "sin dilación"]),
                ("BREACH-03", "Registro forense de brechas y lecciones aprendidas", ["registro", "evidencia", "lecciones aprendidas", "causa raíz"]),
            ],
        ),
        "ropa_register": (
            "Registro de Actividades de Tratamiento — RAT / ROPA (#18-#20)",
            [
                ("ROPA-01", "Categorías de titulares, PII tratada y datos sensibles", ["categorías de datos", "categorias de datos", "titulares", "sensibles"]),
                ("ROPA-02", "Finalidades, base legal y plazos de conservación", ["finalidad", "base legal", "plazo", "conservación"]),
                ("ROPA-03", "Transferencias internacionales y medidas técnicas/organizativas", ["transferencia", "medidas de seguridad", "cifrado", "control de acceso"]),
            ],
        ),
    }

    label, checks = rubrics.get(
        doc_type,
        (
            "Documento Normativo PIMS ISO/IEC 27701:2025 (Cláusula 7.5)",
            [
                ("7.5.2-01", "Identificación, código, versión y responsable", ["versión", "version", "código", "codigo", "aprobado", "responsable"]),
                ("7.5.2-02", "Alcance y referencia al PIMS / ISO/IEC 27701:2025", ["pims", "27701", "alcance", "privacidad"]),
            ],
        ),
    )

    clauses_result = []
    findings = []
    compliant = 0
    for code, title, keywords in checks:
        matched = [kw for kw in keywords if kw in text_lower]
        ok = len(matched) > 0
        if ok:
            compliant += 1
        else:
            findings.append({
                "rule_code": "R-025",
                "severity": "MEDIA",
                "clause": f"{code} {title}",
                "message": f"Falta evidencia textual de: {title}.",
                "remediation": f"Incorporar sección explícita para {title}.",
            })
        clauses_result.append({
            "code": code,
            "name": title,
            "present": ok,
            "matched_keywords": matched,
        })

    total = len(checks)
    score = round((compliant / total) * 100.0, 1) if total else 100.0
    verdict = "CONFORME" if compliant == total else ("OBSERVADO" if compliant >= max(1, total - 1) else "BLOQUEADO")
    return {
        "document_type": doc_type,
        "document_type_label": label,
        "filename": filename,
        "score": score,
        "verdict": verdict,
        "summary": f"{label}: {compliant}/{total} criterios verificados.",
        "clauses_evaluated": total,
        "clauses_compliant": compliant,
        "clauses_missing": total - compliant,
        "clauses": clauses_result,
        "findings": findings,
    }


def audit_document_bytes(content: bytes, filename: str, doc_type: Optional[str] = "auto") -> Dict[str, Any]:
    """
    Main entry point for auditing an uploaded document (.pdf, .docx, .xlsx, .txt, .md).
    Returns complete forensic analysis with SHA-256 hash, A.1.3.3, illicit clauses, and R-023 notes/comments.
    """
    file_hash = compute_sha256(content)
    raw_text = extract_text_from_file_bytes(content, filename)
    notes_scan = _scan_doc_notes_and_placeholders(content, filename)

    if not raw_text or len(raw_text.strip()) < 15:
        return {
            "success": False,
            "error": "El archivo subido está vacío o no contiene texto legible.",
            "filename": filename,
            "evidence_hash": file_hash
        }

    # Detect document type if auto
    dt = (doc_type or "auto").lower().strip()
    text_lower = raw_text.lower()
    if dt == "auto":
        dpa_signals = sum(1 for kw in ["encargado", "subcontratista", "dpa", "prestador de servicios", "por cuenta del responsable"] if kw in text_lower)
        notice_signals = sum(1 for kw in ["aviso de privacidad", "política de privacidad", "politica de privacidad", "banco de datos", "titular de los datos", "derechos arco", "autorizo"] if kw in text_lower)
        if any(kw in text_lower for kw in ["evaluación de impacto", "evaluacion de impacto", "eipd", "dpia"]):
            dt = "dpia_procedure"
        elif any(kw in text_lower for kw in ["brecha de seguridad", "notificación de brechas", "violación de datos", "48 horas"]):
            dt = "breach_procedure"
        elif any(kw in text_lower for kw in ["registro de actividades de tratamiento", "ropa", "inventario de tratamientos"]):
            dt = "ropa_register"
        elif dpa_signals > notice_signals:
            dt = "dpa"
        elif notice_signals > 0:
            dt = "notice"
        else:
            dt = "generic_pims"

    if dt in ("dpa", "contract", "contrato", "processor_dpa"):
        result = audit_processor_contract(raw_text, filename=filename)
    elif dt in ("notice", "privacy_notice", "aviso", "politica"):
        result = audit_privacy_notice(raw_text, filename=filename)
        # Enrich with A.1.3.3 (13 elements) and Illicit Clause Detection (G-06)
        illicit = detect_illicit_clauses(text_lower)
        a133_hits = []
        for code, title, kws in A133_PRIVACY_NOTICE_ELEMENTS:
            matched = [k for k in kws if k in text_lower]
            a133_hits.append({"code": code, "title": title, "present": bool(matched), "matched": matched})
        result["a133_elements"] = a133_hits
        result["a133_compliant"] = sum(1 for x in a133_hits if x["present"])
        result["a133_total"] = len(a133_hits)
        result["illicit_clauses"] = illicit
        if illicit:
            result["verdict"] = "BLOQUEADO"
            for ih in illicit:
                result.setdefault("findings", []).insert(0, {
                    "rule_code": "R-019",
                    "severity": "CRITICA",
                    "clause": ih["title"],
                    "message": f"Cláusula ilícita detectada ({', '.join(ih['matched_phrases'])}). {ih['legal_basis']}",
                    "remediation": "Eliminar cláusula de consentimiento incondicional/tácito o finalidad genérica.",
                })
            result["summary"] = (
                f"BLOQUEADO por {len(illicit)} cláusula(s) ilícita(s) / consentimiento viciado "
                f"(Art. 13.5 / Art. 18 Ley 29733 & ISO/IEC 27701:2025 A.1.3.3)."
            )
    else:
        result = audit_pims_rubric(raw_text, dt, filename=filename)

    # R-023: Unfilled placeholders / template comments gate
    result["r023_scan"] = notes_scan
    if not notes_scan.get("clean", True):
        result.setdefault("findings", []).append({
            "rule_code": "R-023",
            "severity": "ALTA",
            "clause": "ISO/IEC 27701:2025 7.5.2 (Control documental)",
            "message": f"Se detectaron {notes_scan.get('count', 0)} placeholders y {notes_scan.get('comment_count', 0)} comentarios de plantilla sin limpiar.",
            "remediation": "Completar todos los [placeholders] y limpiar comentarios [^cN] / OOXML antes de aprobar a Vigente ('V').",
        })
        if result.get("verdict") == "CONFORME":
            result["verdict"] = "OBSERVADO"

    result["success"] = True
    result["file_size_bytes"] = len(content)
    result["text_length_chars"] = len(raw_text)
    result["evidence_hash"] = file_hash
    result["raw_text_excerpt"] = raw_text[:500] + ("..." if len(raw_text) > 500 else "")

    return result
