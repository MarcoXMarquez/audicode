"""
consent_agent_routes.py
FastAPI router for PIMS Consent Engine API (/api/ce/*) and GESTITEL integration (/api/v1/gestitel/chat).
Supports:
- Consent CRUD with real-time Audit-on-Write gate
- Official 4 GESTITEL Templates (.xlsx) download, import, export
- Process Determination (SK-C01)
- LLM Configuration (Ollama / Gemini Key in ce_settings)
- 1-Click UNSA Dataset Loader
- Direct PIMS Chat Endpoint with low-compute deterministic routing
"""
import os
import io
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any

from fastapi import APIRouter, UploadFile, File, Form, Query, HTTPException, Request, Response
from fastapi.responses import StreamingResponse, JSONResponse, FileResponse
from pydantic import BaseModel

from audicode.features.consent_engine.backends import LocalSQLiteBackend, get_backend
from audicode.features.consent_engine.audit_gate import execute_audit_gate
from audicode.features.consent_engine.gestitel_templates import (
    parse_template_xlsx,
    export_template_xlsx,
    TEMPLATE_FILES,
    DOCUMENT_COLS,
    PROCESS_COLS,
    ASSET_COLS,
    CONSENT_COLS,
)
from audicode.features.consent_engine.router import route_request
from audicode.features.consent_engine.llm_provider import get_llm_adapter
from audicode.features.consent_engine.normalize import norm
from audicode.features.consent_engine.document_auditor import audit_document_bytes, audit_privacy_notice, audit_processor_contract

logger = logging.getLogger("consent_engine.routes")

ce_router = APIRouter(prefix="/api/ce", tags=["consent_engine"])
gestitel_chat_router = APIRouter(tags=["gestitel_integration"])

# -----------------------------------------------------------------------------
# Request & Response Models
# -----------------------------------------------------------------------------
class ConsentCreateRequest(BaseModel):
    consent_code: Optional[str] = None
    data_subject_id: str
    data_subject_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    purpose: str
    purpose_category: Optional[str] = None
    legal_basis: Optional[str] = None
    privacy_notice_version: str
    capture_method: Optional[str] = "D"
    granted_at: Optional[str] = None
    expires_at: Optional[str] = None
    evidence_type: Optional[str] = "DIGITAL"
    ip_address: Optional[str] = None
    evidence_url: Optional[str] = None
    observations: Optional[str] = ""
    status: Optional[str] = "O"
    evidence_hash: Optional[str] = None
    evidence_file_name: Optional[str] = None
    actor: Optional[str] = "agente_api"

class ConsentUpdateRequest(BaseModel):
    patch: Dict[str, Any]
    reason: Optional[str] = "Actualización via API"
    actor: Optional[str] = "agente_api"

class ProcessDeterminationRequest(BaseModel):
    process_code_or_text: str

class LLMConfigRequest(BaseModel):
    provider: Optional[str] = None
    gemini_api_key: Optional[str] = None
    gemini_model: Optional[str] = None
    ollama_model: Optional[str] = None

class GestitelChatRequest(BaseModel):
    message: str
    context: Optional[Dict[str, Any]] = None
    history: Optional[List[Dict[str, Any]]] = None
    conversation_history: Optional[List[Dict[str, Any]]] = None

# -----------------------------------------------------------------------------
# 1. Health & Status
# -----------------------------------------------------------------------------
@ce_router.get("/health")
async def ce_health():
    db = get_backend()
    all_c = db.get_all_consents()
    all_d = db.get_all_documents()
    all_p = db.get_all_processes()
    return {
        "status": "healthy",
        "mode": "consent",
        "consents_count": len(all_c),
        "documents_count": len(all_d),
        "processes_count": len(all_p),
        "llm_provider": os.getenv("LLM_PROVIDER", "ollama"),
        "timestamp": datetime.now().isoformat()
    }

# -----------------------------------------------------------------------------
# 2. 1-Click UNSA Dataset Loader
# -----------------------------------------------------------------------------
@ce_router.post("/dataset/unsa/load")
async def load_unsa_dataset():
    """Loads the official UNSA synthetic dataset and seeds app.db in 1 click."""
    try:
        from scripts.seeders.generar_dataset_unsa import run_generation
        run_generation()
        db = get_backend()
        return {
            "success": True,
            "message": "Dataset sintético UNSA 2026-B cargado exitosamente en SQLite app.db.",
            "consents_total": len(db.get_all_consents()),
            "documents_total": len(db.get_all_documents()),
            "processes_total": len(db.get_all_processes()),
            "assets_total": len(db.get_all_assets()),
        }
    except Exception as e:
        logger.error("Error loading UNSA dataset: %s", e)
        raise HTTPException(status_code=500, detail=str(e))

# -----------------------------------------------------------------------------
# 3. Consents CRUD + Audit-on-Write
# -----------------------------------------------------------------------------
@ce_router.get("/consents")
async def list_consents(
    query: Optional[str] = None,
    dni: Optional[str] = None,
    code: Optional[str] = None,
    status: Optional[str] = None,
    notice_version: Optional[str] = None
):
    db = get_backend()
    results = db.search_consents(
        query=query,
        dni=dni,
        code=code,
        status=status,
        notice_version=notice_version
    )
    return {"total": len(results), "consents": results}

@ce_router.get("/documents")
async def list_documents():
    db = get_backend()
    docs = db.get_all_documents()
    return {"total": len(docs), "documents": docs}

@ce_router.post("/consents")
async def create_consent(req: ConsentCreateRequest):
    db = get_backend()
    data = req.model_dump()
    actor = data.pop("actor", "agente_api")

    # Generate code if missing
    if not data.get("consent_code"):
        next_num = len(db.get_all_consents()) + 1
        data["consent_code"] = f"CONS-2026-UNSA-{next_num:03d}"

    # Calculate evidence hash if missing
    if not data.get("evidence_hash"):
        import hashlib
        code = data["consent_code"]
        dni = data["data_subject_id"]
        g_at = data.get("granted_at") or datetime.now().isoformat()
        data["granted_at"] = g_at
        data["evidence_hash"] = hashlib.sha256(f"{code}:{dni}:{g_at}".encode("utf-8")).hexdigest()

    verdict, audited = execute_audit_gate(data, db, persist_history=False, actor=actor)
    db.upsert_consent(audited)
    db.add_history_entry(
        consent_code=audited["consent_code"],
        action="api_create",
        actor=actor,
        details=f"Creación via API. {verdict.summary}"
    )

    return {
        "success": True,
        "consent": audited,
        "audit_verdict": verdict.model_dump()
    }

@ce_router.get("/consents/{consent_id}")
async def get_consent_detail(consent_id: str):
    db = get_backend()
    c = db.find_consent_fuzzy(consent_id)
    if not c:
        raise HTTPException(status_code=404, detail=f"Consentimiento no encontrado: {consent_id}")

    history = db.get_consent_history(c["consent_code"])
    verdict, _ = execute_audit_gate(c, db, persist_history=False)
    res = dict(c)
    res["consent"] = c
    res["history"] = history
    res["audit_verdict"] = verdict.model_dump()
    return res

@ce_router.patch("/consents/{consent_id}")
@ce_router.put("/consents/{consent_id}")
async def update_consent_endpoint(consent_id: str, req: ConsentUpdateRequest):
    db = get_backend()
    record = db.find_consent_fuzzy(consent_id)
    if not record:
        raise HTTPException(status_code=404, detail=f"Consentimiento no encontrado para actualizar: {consent_id}")

    code = record["consent_code"]
    old_status = record.get("status")
    updated = dict(record)
    updated.update(req.patch)

    if req.patch.get("status") == "R" and not updated.get("revoked_at"):
        updated["revoked_at"] = datetime.now().date().isoformat()

    verdict, audited = execute_audit_gate(updated, db, persist_history=False, actor=req.actor or "agente_api")
    db.upsert_consent(audited)
    db.add_history_entry(
        consent_code=code,
        action=f"update:{req.patch.get('status', 'modified')}",
        actor=req.actor or "agente_api",
        details=f"{req.reason}. {verdict.summary}"
    )

    return {
        "success": True,
        "consent_code": code,
        "status": audited.get("status"),
        "old_status": old_status,
        "new_status": audited.get("status"),
        "consent": audited,
        "audit_verdict": verdict.model_dump()
    }

# -----------------------------------------------------------------------------
# 4. GESTITEL Templates: Download, Import, Export
# -----------------------------------------------------------------------------
@ce_router.get("/templates/{kind}")
async def download_clean_template(kind: str):
    k = kind.lower().strip()
    if k not in TEMPLATE_FILES or not os.path.exists(TEMPLATE_FILES[k]):
        raise HTTPException(status_code=404, detail=f"Plantilla no encontrada: {kind}")

    with open(TEMPLATE_FILES[k], "rb") as f:
        file_bytes = f.read()

    return Response(
        content=file_bytes,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{k}_template.xlsx"'}
    )

@ce_router.post("/import/{kind}")
async def import_template_endpoint(
    kind: str,
    file: UploadFile = File(...),
    run_audit: bool = Form(True)
):
    k = kind.lower().strip()
    if k not in ("document", "process", "asset", "consent"):
        raise HTTPException(status_code=400, detail=f"Tipo de plantilla desconocido: {kind}")

    content = await file.read()
    rows = parse_template_xlsx(content, k)
    db = get_backend()

    imported = 0
    findings_count = 0
    for r in rows:
        if k == "consent":
            if run_audit:
                verdict, audited = execute_audit_gate(r, db, persist_history=False, actor="import_api")
                findings_count += len(verdict.findings)
                db.upsert_consent(audited)
            else:
                db.upsert_consent(r)
        elif k == "document":
            db.upsert_document(r)
        elif k == "process":
            db.upsert_process(r)
        elif k == "asset":
            db.upsert_asset(r)
        imported += 1

    return {
        "success": True,
        "template_type": k,
        "imported_rows": imported,
        "total_findings": findings_count
    }

@ce_router.get("/export/{kind}")
async def export_template_endpoint(kind: str):
    k = kind.lower().strip()
    db = get_backend()

    if k == "consent":
        rows = db.get_all_consents()
    elif k == "document":
        rows = db.get_all_documents()
    elif k == "process":
        rows = db.get_all_processes()
    elif k == "asset":
        rows = db.get_all_assets()
    else:
        raise HTTPException(status_code=400, detail=f"Tipo de plantilla inválido: {kind}")

    xlsx_bytes = export_template_xlsx(k, rows)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"gestitel_{k}_export_{timestamp}.xlsx"

    return Response(
        content=xlsx_bytes,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'}
    )

# -----------------------------------------------------------------------------
# 4.1 Forensic Document Auditor (PDF, DOCX, TXT, MD)
# -----------------------------------------------------------------------------
@ce_router.post("/audit/document")
async def audit_document_endpoint(
    file: Optional[UploadFile] = File(None),
    doc_type: Optional[str] = Form("auto"),
    raw_text: Optional[str] = Form(None),
    filename: Optional[str] = Form(None),
    request: Request = None
):
    """
    Audits an uploaded document (PDF, DOCX, TXT) or raw text against:
    - Art. 18 Ley 29733 & ISO 27701 A.1.3.3 (Privacy Notices: 6 legal elements)
    - ISO 27701 §7.2.7 & Art. 21 Ley 29733 (Processor DPAs: 8 mandatory clauses)
    """
    fn = "documento_inspeccionado.txt"
    content_bytes = b""

    if file:
        fn = file.filename or fn
        content_bytes = await file.read()
    elif raw_text:
        fn = filename or "texto_directo.txt"
        content_bytes = raw_text.encode("utf-8")
    elif request and request.headers.get("content-type", "").startswith("application/json"):
        try:
            body = await request.json()
            raw_text_json = body.get("raw_text") or body.get("text") or body.get("content")
            fn = body.get("filename") or "texto_json.txt"
            doc_type = body.get("doc_type") or doc_type or "auto"
            if raw_text_json:
                content_bytes = str(raw_text_json).encode("utf-8")
        except Exception:
            pass

    if not content_bytes:
        raise HTTPException(status_code=400, detail="Debe proporcionar un archivo (file) o texto (raw_text).")

    # If user uploads an Excel template to document audit endpoint, route to Excel parser
    if fn.lower().endswith(".xlsx"):
        from audicode.features.consent_engine.gestitel_templates import parse_template_xlsx
        db = get_backend()
        rows = parse_template_xlsx(content_bytes, "consent")
        total_eval = len(rows)
        conforme = 0
        bloqueado = 0
        observado = 0
        findings_all = []
        for r in rows:
            verdict, audited = execute_audit_gate(r, db, persist_history=False, actor="audit_doc_api")
            if verdict.status == "CONFORME":
                conforme += 1
            elif verdict.status == "BLOQUEADO":
                bloqueado += 1
            else:
                observado += 1
            for f in verdict.findings:
                findings_all.append(f.model_dump())

        import hashlib
        return {
            "success": True,
            "document_type": "batch_excel_consents",
            "document_type_label": "Padrón Masivo de Consentimientos (.xlsx)",
            "filename": fn,
            "total_records": total_eval,
            "score": round((conforme / total_eval) * 100.0, 1) if total_eval else 0,
            "verdict": "BLOQUEADO" if bloqueado > 0 else ("OBSERVADO" if observado > 0 else "CONFORME"),
            "summary": f"Padrón evaluado: {conforme} conformes, {observado} observados, {bloqueado} bloqueados.",
            "evidence_hash": hashlib.sha256(content_bytes).hexdigest(),
            "findings": findings_all[:20]
        }

    # Run forensic audit
    report = audit_document_bytes(content_bytes, fn, doc_type=doc_type)
    return report

# -----------------------------------------------------------------------------
# 5. Process Determination (SK-C01)
# -----------------------------------------------------------------------------
@ce_router.post("/processes/determination")
@ce_router.get("/processes/determination")
async def process_determination_endpoint(process_code: Optional[str] = None, request: Request = None):
    # Handle GET query param or POST JSON body
    target_code = process_code
    if not target_code and request and request.method == "POST":
        try:
            body = await request.json()
            target_code = body.get("process_code") or body.get("process_code_or_text")
        except Exception:
            pass

    db = get_backend()
    procs = db.get_all_processes()

    if not target_code:
        items = []
        for p in procs:
            r = p.get("requires_consent") == 1
            items.append({
                "process_code": p.get("code"),
                "process_name": p.get("name"),
                "requiere_consentimiento": "SÍ" if r else "NO",
                "requires_consent": r,
                "base_legal": p.get("legal_basis") or ("Consentimiento libre, previo, expreso e informado" if r else "Obligación legal / Contrato de servicio educativo"),
                "articulo_ley": "Art. 12-13 Ley N.° 29733" if r else "Art. 14 num. 1 y 5 Ley N.° 29733 (Excepciones)",
                "category": p.get("category"),
                "description": p.get("description") or f"Proceso institucional {p.get('name')}"
            })
        return {"total": len(items), "processes": items}

    target = None
    for p in procs:
        if p.get("code") and p["code"].lower() == target_code.lower():
            target = p
            break
        if p.get("name") and norm(target_code) in norm(p["name"]):
            target = p
            break

    if not target:
        raise HTTPException(status_code=404, detail=f"Proceso no encontrado: {target_code}")

    req = target.get("requires_consent") == 1
    req_str = "SÍ" if req else "NO"
    basis = target.get("legal_basis") or ("Consentimiento libre, previo, expreso e informado" if req else "Obligación legal / Contrato de servicio educativo")
    law = "Art. 12-13 Ley N.° 29733" if req else "Art. 14 num. 1 y 5 Ley N.° 29733 (Excepciones)"

    return {
        "process_code": target.get("code"),
        "process_name": target.get("name"),
        "requiere_consentimiento": req_str,
        "requires_consent": req,
        "base_legal": basis,
        "articulo_ley": law,
        "cita_literal": f"Proceso {target.get('code')}: {target.get('name')}."
    }

# -----------------------------------------------------------------------------
# 6. Runs & Findings / Audit Report
# -----------------------------------------------------------------------------
@ce_router.post("/runs")
async def trigger_audit_run():
    """Trigger full audit run across all registered consents, storing findings in ce_findings."""
    db = get_backend()
    consents = db.get_all_consents()
    run_id = f"RUN-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    summary_counts = {"BLOQUEADO": 0, "OBSERVADO": 0, "CONFORME": 0}
    created_findings = []

    for c in consents:
        verdict, _ = execute_audit_gate(c, db, persist_history=False)
        summary_counts[verdict.status] = summary_counts.get(verdict.status, 0) + 1
        for f in verdict.findings:
            if hasattr(db, "record_finding"):
                db.record_finding(
                    run_id=run_id,
                    target_code=c.get("consent_code") or c.get("data_subject_id", "DESCONOCIDO"),
                    rule_id=f.rule_id,
                    severity=f.severity,
                    message=f.message,
                    details=f.details
                )
            created_findings.append({
                "consent_code": c.get("consent_code"),
                "rule_id": f.rule_id,
                "severity": f.severity,
                "message": f.message
            })

    return {
        "run_id": run_id,
        "timestamp": datetime.now().isoformat(),
        "total_consents_evaluated": len(consents),
        "summary": summary_counts,
        "findings_count": len(created_findings),
        "status": "COMPLETED"
    }

@ce_router.get("/runs")
async def get_audit_runs(limit: int = Query(default=10, ge=1, le=100)):
    """Retrieve audit history and recorded findings."""
    db = get_backend()
    if hasattr(db, "get_findings"):
        findings = db.get_findings()
        # Group by run_id
        runs: Dict[str, Any] = {}
        for f in findings:
            r_id = f.get("run_id") or "RUN-LEGACY"
            if r_id not in runs:
                runs[r_id] = {
                    "run_id": r_id,
                    "created_at": f.get("created_at"),
                    "total_findings": 0,
                    "severities": {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
                }
            runs[r_id]["total_findings"] += 1
            sev = f.get("severity", "MEDIUM")
            runs[r_id]["severities"][sev] = runs[r_id]["severities"].get(sev, 0) + 1

        run_list = sorted(runs.values(), key=lambda r: str(r.get("created_at", "")), reverse=True)
        return {"runs": run_list[:limit]}
    return {"runs": []}

@ce_router.get("/findings")
async def list_findings():
    db = get_backend()
    consents = db.get_all_consents()
    all_findings = []
    summary_counts = {"BLOQUEADO": 0, "OBSERVADO": 0, "CONFORME": 0}

    for c in consents:
        verdict, _ = execute_audit_gate(c, db, persist_history=False)
        summary_counts[verdict.status] = summary_counts.get(verdict.status, 0) + 1
        for f in verdict.findings:
            all_findings.append({
                "consent_code": c.get("consent_code"),
                "data_subject_name": c.get("data_subject_name"),
                "rule_id": f.rule_id,
                "severity": f.severity,
                "message": f.message,
                "details": f.details
            })

    return {
        "total_consents_evaluated": len(consents),
        "summary": summary_counts,
        "total_findings": len(all_findings),
        "findings": all_findings
    }

@ce_router.get("/summary")
async def get_compliance_summary():
    """Aggregated compliance metrics calculated deterministically across all records."""
    db = get_backend()
    consents = db.get_all_consents()
    
    status_dist = {"O": 0, "N": 0, "R": 0, "E": 0}
    verdicts_dist = {"CONFORME": 0, "OBSERVADO": 0, "BLOQUEADO": 0}
    severities = {"CRITICAL": 0, "ERROR": 0, "WARNING": 0, "INFO": 0}
    rules_dist = {}
    all_scores = []
    latencies = []
    without_hash_count = 0
    expired_count = 0

    for c in consents:
        st = (c.get("status") or "O").upper()
        status_dist[st] = status_dist.get(st, 0) + 1
        if st == "E":
            expired_count += 1
            
        h = str(c.get("evidence_hash") or "").strip()
        if len(h) != 64:
            without_hash_count += 1

        verdict, _ = execute_audit_gate(c, db, persist_history=False)
        verdicts_dist[verdict.status] = verdicts_dist.get(verdict.status, 0) + 1
        all_scores.append(verdict.score)
        latencies.append(verdict.elapsed_ms)
        
        for f in verdict.findings:
            sev = f.severity.upper()
            severities[sev] = severities.get(sev, 0) + 1
            rules_dist[f.rule_id] = rules_dist.get(f.rule_id, 0) + 1

    avg_score = round(sum(all_scores) / max(1, len(all_scores)), 1)
    avg_latency = round(sum(latencies) / max(1, len(latencies)), 2)

    return {
        "total_consents": len(consents),
        "compliance_score": avg_score,
        "status_distribution": status_dist,
        "audit_verdicts": verdicts_dist,
        "total_findings": sum(severities.values()),
        "findings_by_severity": severities,
        "findings_by_rule": rules_dist,
        "blocked_count": verdicts_dist.get("BLOQUEADO", 0),
        "expired_count": expired_count,
        "without_valid_hash": without_hash_count,
        "avg_gate_latency_ms": avg_latency
    }

@ce_router.get("/history/recent")
async def get_recent_audit_history(limit: int = Query(default=20, ge=1, le=100)):
    """Retrieve the most recent real audit events from the persistent history table."""
    db = get_backend()
    history = db.get_recent_history(limit=limit)
    return {
        "total": len(history),
        "history": history
    }

# -----------------------------------------------------------------------------
# 7. LLM Config: Hot-swap between Ollama and Gemini API Key
# -----------------------------------------------------------------------------
@ce_router.get("/llm-config")
async def get_llm_config():
    db = get_backend()
    # Check ce_settings table in sqlite if present
    gemini_key_set = bool(os.getenv("GEMINI_API_KEY", ""))
    return {
        "provider": os.getenv("LLM_PROVIDER", "ollama"),
        "ollama_base_url": os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        "ollama_model": os.getenv("OLLAMA_MODEL", "qwen2.5-coder:7b"),
        "gemini_model": os.getenv("GEMINI_MODEL", "3.5flash"),
        "gemini_api_key_configured": gemini_key_set
    }

@ce_router.post("/llm-config")
async def update_llm_config(req: LLMConfigRequest):
    if req.provider:
        os.environ["LLM_PROVIDER"] = req.provider.lower().strip()
    if req.gemini_api_key is not None:
        os.environ["GEMINI_API_KEY"] = req.gemini_api_key.strip()
    if req.gemini_model:
        os.environ["GEMINI_MODEL"] = req.gemini_model.strip()
    if req.ollama_model:
        os.environ["OLLAMA_MODEL"] = req.ollama_model.strip()

    return {
        "success": True,
        "message": "Configuración de LLM actualizada en caliente.",
        "active_provider": os.getenv("LLM_PROVIDER"),
        "gemini_key_configured": bool(os.getenv("GEMINI_API_KEY"))
    }

# -----------------------------------------------------------------------------
# 8. GESTITEL Chat Integration (/api/v1/gestitel/chat)
# -----------------------------------------------------------------------------
@gestitel_chat_router.post("/api/v1/gestitel/chat")
async def gestitel_chat_endpoint(req: GestitelChatRequest, response: Response):
    # Set CORS headers for GESTITEL (http://localhost:8000)
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "POST, GET, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "*"

    msg = req.message.strip()
    db = get_backend()
    adapter = get_llm_adapter()
    chat_history = req.conversation_history or req.history or []

    # 1. Adaptive semantic router with clarification & grounding
    route_res = route_request(
        message=msg,
        backend=db,
        actor="gestitel_user",
        history=chat_history,
        adapter=adapter
    )

    if route_res and route_res.get("handled"):
        return {
            "reply": route_res.get("response"),
            "tool_used": route_res.get("tool_used") or f"router:{route_res.get('action')}",
            "audit_verdict": route_res.get("audit_verdict"),
            "handled_locally": True,
            "citations": route_res.get("citations", [])
        }

    # 2. Conversational grounded fallback with LLM provider
    system_p = (
        "Eres AudiCode, copiloto de auditoría PIMS y SGSI de la Universidad Nacional de San Agustín de Arequipa (UNSA).\n"
        "Tu marco normativo es ISO/IEC 27701:2025 y la Ley N.° 29733 de Protección de Datos Personales del Perú.\n"
        "Responde de forma clara, profesional y técnica. No inventes datos que no conozcas.\n\n"
        f"Consulta del usuario: {msg}"
    )
    reply = adapter.generate_text(system_p)

    return {
        "reply": reply,
        "tool_used": "llm_adapter:grounded",
        "handled_locally": False,
        "citations": []
    }

@gestitel_chat_router.options("/api/v1/gestitel/chat")
async def gestitel_chat_options(response: Response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "POST, GET, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "*"
    return {"ok": True}


# -----------------------------------------------------------------------------
# 9. ISO/IEC 27701:2025 39-Template PIMS Endpoints (/api/ce/pims-templates/*)
# -----------------------------------------------------------------------------
def _pims_templates_root() -> str:
    from audicode.features.consent_engine.pims_engine import get_templates_root
    return str(get_templates_root())


def _pims_unsa_dir() -> Path:
    env_dir = os.getenv("PIMS_UNSA_DIR")
    if env_dir and os.path.isdir(env_dir):
        return Path(env_dir)
    if os.path.isdir("/app/docs/pims-unsa"):
        return Path("/app/docs/pims-unsa")
    return Path(_pims_templates_root()).resolve().parents[1] / "pims-unsa"


def _pims_instances_dir() -> Path:
    out = Path(os.getenv("PIMS_INSTANCES_DIR", "/app/temp/pims_instances"))
    out.mkdir(parents=True, exist_ok=True)
    return out


_PHASE_LABELS: Dict[str, str] = {
    "root": "00 · Documentos Base del PIMS",
    "00_Procedimiento_para_control_de_documentos_y_registros_PIMS": "00 · Control Documental (7.5)",
    "01_Plan_del_proyecto_PIMS": "01 · Planificación del Proyecto PIMS",
    "02_Contexto_y_identificacion_de_requisitos_PIMS": "02 · Contexto y Requisitos Legales (4.1-4.2)",
    "03_Documento_sobre_el_alcance_del_PIMS": "03 · Alcance y Roles PIMS (4.3)",
    "04_Politica_de_privacidad": "04 · Política de Privacidad (5.2)",
    "05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos_PIMS": "05 · Metodología de Riesgos PII (6.1.2)",
    "06_Declaracion_de_aplicabilidad_PIMS": "06 · Declaración de Aplicabilidad SoA (6.1.3)",
    "07_Plan_de_tratamiento_de_riesgos_de_privacidad": "07 · Plan de Tratamiento de Riesgos (6.1.3)",
    "08_Controles_y_operacion_PIMS": "08 · Operación, Consentimiento, ROPA y DPAs (8 / Anexo A)",
    "09_Plan_de_capacitacion_y_concienciacion_PIMS": "09 · Capacitación y Concienciación (7.2-7.3)",
    "10_Procedimiento_para_Auditoria_interna_PIMS": "10 · Auditoría Interna PIMS (9.2)",
    "11_Minutas_de_revision_por_parte_de_la_direccion_PIMS": "11 · Revisión por la Dirección (9.3)",
    "12_Procedimiento_para_medidas_correctivas_PIMS": "12 · Medidas Correctivas y Mejora (10.2)",
}

_PURPOSE_BY_GROUP: Dict[str, str] = {
    "root": "Documento estructural base para estandarizar la documentación del Sistema de Gestión de Privacidad (PIMS) en la UNSA.",
    "00_Procedimiento_para_control_de_documentos_y_registros_PIMS": "Define cómo se crean, versionan, aprueban y resguardan los documentos y registros de privacidad de la UNSA.",
    "01_Plan_del_proyecto_PIMS": "Establece el cronograma, responsables, entregables e hitos para implantar la norma ISO/IEC 27701:2025 en la UNSA.",
    "02_Contexto_y_identificacion_de_requisitos_PIMS": "Identifica factores internos/externos, partes interesadas y obligaciones legales aplicables (Ley N.° 29733 y su Reglamento).",
    "03_Documento_sobre_el_alcance_del_PIMS": "Delimita los macroprocesos, sistemas, sedes y roles (Responsable/Encargado) cubiertos por el PIMS universitario.",
    "04_Politica_de_privacidad": "Fija los compromisos institucionales de la UNSA respecto al tratamiento lícito, seguro y transparente de datos personales.",
    "05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos_PIMS": "Define la matriz y criterios para evaluar riesgos de privacidad considerando tanto el impacto institucional como el impacto sobre los titulares.",
    "06_Declaracion_de_aplicabilidad_PIMS": "Documenta qué controles de ISO/IEC 27701:2025 aplican al rol de la UNSA (Controller/Processor) y su justificación.",
    "07_Plan_de_tratamiento_de_riesgos_de_privacidad": "Registra las acciones concretas, plazos y responsables para mitigar los riesgos de privacidad identificados.",
    "08_Controles_y_operacion_PIMS": "Instrumento operativo clave para gestionar consentimientos, avisos, derechos ARCO-P, ROPA, EIPD, transferencias, DPAs o brechas.",
    "09_Plan_de_capacitacion_y_concienciacion_PIMS": "Planifica la formación continua del personal administrativo y docente en protección de datos personales.",
    "10_Procedimiento_para_Auditoria_interna_PIMS": "Establece la metodología, programa, listas de verificación e informe para auditar internamente el PIMS UNSA.",
    "11_Minutas_de_revision_por_parte_de_la_direccion_PIMS": "Registra los acuerdos de la Alta Dirección sobre desempeño, hallazgos, brechas y mejora continua del PIMS.",
    "12_Procedimiento_para_medidas_correctivas_PIMS": "Define el tratamiento de no conformidades y acciones correctivas para evitar la recurrencia de infracciones PIMS.",
}


_UNSA_PREFIX_TO_SLUG: Dict[str, str] = {
    "01_": "tpl-privacy-policy",
    "02_": "tpl-consent-notice",
    "03_": "tpl-ropa-controller",
    "04_": "tpl-dpa-subprocessors",
    "05_": "tpl-legal-reqs-list",
    "06_": "tpl-context-roles-matrix",
    "07_": "tpl-arco-dsar",
    "08_": "tpl-transfers-disclosures",
    "09_": "tpl-soa-controller",
    "10_": "tpl-objectives-kpis",
    "11_": "tpl-risk-eval-xlsx",
    "12_": "tpl-risk-treat-xlsx",
    "13_": "tpl-eipd-dpia",
    "14_": "tpl-pii-breach",
    "15_": "tpl-audit-program",
}


def _match_unsa_docs(templates: List[Dict[str, Any]]) -> Dict[str, Path]:
    unsa_dir = _pims_unsa_dir()
    if not unsa_dir.is_dir():
        return {}
    by_slug = {t.get("slug"): t for t in templates if t.get("slug")}
    matched: Dict[str, Path] = {}
    for fpath in sorted(unsa_dir.iterdir()):
        if not (fpath.is_file() and fpath.suffix.lower() in (".docx", ".xlsx") and not fpath.name.startswith("~$")):
            continue
        for prefix, slug in _UNSA_PREFIX_TO_SLUG.items():
            if fpath.name.startswith(prefix) and slug in by_slug:
                matched[slug] = fpath
                break
    return matched


def _enrich_template_item(t: Dict[str, Any], unsa_map: Dict[str, Path]) -> Dict[str, Any]:
    slug = t.get("slug", "")
    group = t.get("folder_group") or t.get("folder") or "root"
    clauses = t.get("iso_clauses") or []
    unsa_path = unsa_map.get(slug)
    base_purpose = _PURPOSE_BY_GROUP.get(group, "Plantilla operativa del Sistema de Gestión de Privacidad (PIMS) ISO/IEC 27701:2025.")
    clause_hint = f" Cubre cláusulas {', '.join(clauses[:4])}." if clauses else ""
    item = dict(t)
    item["phase_label"] = _PHASE_LABELS.get(group, group.replace("_", " "))
    item["purpose_summary"] = f"{base_purpose}{clause_hint}"
    item["unsa_filled"] = unsa_path is not None
    item["unsa_file_name"] = unsa_path.name if unsa_path else None
    item["placeholder_count"] = len(t.get("placeholder_schema") or [])
    return item


def _find_template(slug: str, templates: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    return next(
        (t for t in templates if t.get("slug") == slug or str(t.get("id") or t.get("order_index")) == str(slug)),
        None,
    )


@ce_router.get("/pims-templates")
async def list_pims_templates_ce(role: Optional[str] = None, file_type: Optional[str] = None):
    from audicode.features.consent_engine.pims_engine import load_manifest
    manifest = load_manifest(_pims_templates_root())
    all_templates = manifest.get("templates", [])
    unsa_map = _match_unsa_docs(all_templates)
    items = [_enrich_template_item(t, unsa_map) for t in all_templates]
    role_map = {"CONTROLLER": ("A", "C", "BOTH", "CONTROLLER"), "PROCESSOR": ("A", "P", "BOTH", "PROCESSOR"), "BOTH": ("A", "C", "P", "BOTH", "CONTROLLER", "PROCESSOR")}
    if role and role.upper() != "ALL":
        allowed_r = role_map.get(role.upper(), (role.upper(), "A", "BOTH"))
        items = [t for t in items if (t.get("pims_role") or t.get("role_scope") or "A") in allowed_r]
    if file_type and file_type.lower() != "all":
        items = [t for t in items if (t.get("file_format") or t.get("file_type")) == file_type.lower()]
    return {
        "total": len(items),
        "unsa_filled_count": sum(1 for t in items if t.get("unsa_filled")),
        "templates": items,
    }


@ce_router.get("/pims-templates/{slug}/preview")
async def preview_pims_template_ce(slug: str):
    from audicode.features.consent_engine.pims_engine import load_manifest
    root = Path(_pims_templates_root())
    manifest = load_manifest(str(root))
    all_templates = manifest.get("templates", [])
    tpl = _find_template(slug, all_templates)
    if not tpl:
        raise HTTPException(status_code=404, detail=f"Plantilla no encontrada: {slug}")
    unsa_map = _match_unsa_docs(all_templates)
    enriched = _enrich_template_item(tpl, unsa_map)

    preview_source = "fallback"
    md_text = ""
    unsa_path = unsa_map.get(tpl.get("slug", ""))
    if unsa_path:
        unsa_md = _pims_unsa_dir() / "md" / f"{unsa_path.stem}.md"
        if unsa_md.is_file():
            md_text = unsa_md.read_text(encoding="utf-8", errors="replace")
            preview_source = "unsa_filled"
    if not md_text and tpl.get("source_md_path"):
        master_md = (root / tpl["source_md_path"]).resolve()
        if str(master_md).startswith(str(root.resolve())) and master_md.is_file():
            md_text = master_md.read_text(encoding="utf-8", errors="replace")
            preview_source = "master_template"
    if not md_text:
        placeholders = tpl.get("placeholder_schema") or []
        md_text = (
            f"# {enriched['title']}\n\n"
            f"{enriched['purpose_summary']}\n\n"
            f"## Campos configurables ({len(placeholders)})\n"
            + ("\n".join(f"- `{p}`" for p in placeholders[:25]) if placeholders else "- Sin placeholders pendientes.")
        )

    return {
        "slug": enriched.get("slug"),
        "title": enriched.get("title"),
        "template_code": enriched.get("template_code"),
        "file_format": enriched.get("file_format") or enriched.get("file_type"),
        "pims_role": enriched.get("pims_role") or enriched.get("role_scope") or "A",
        "is_mandatory_iso": bool(enriched.get("is_mandatory_iso")),
        "iso_clauses": enriched.get("iso_clauses") or [],
        "law_29733_refs": enriched.get("law_29733_refs") or [],
        "phase_label": enriched["phase_label"],
        "purpose_summary": enriched["purpose_summary"],
        "unsa_filled": enriched["unsa_filled"],
        "unsa_file_name": enriched["unsa_file_name"],
        "placeholder_schema": enriched.get("placeholder_schema") or [],
        "preview_source": preview_source,
        "markdown": md_text[:45000],
    }


@ce_router.get("/pims-templates/{slug}/download")
async def download_pims_template_ce(slug: str, source: str = "auto"):
    from audicode.features.consent_engine.pims_engine import load_manifest
    root = Path(_pims_templates_root()).resolve()
    manifest = load_manifest(str(root))
    all_templates = manifest.get("templates", [])
    tpl = _find_template(slug, all_templates)
    if not tpl:
        raise HTTPException(status_code=404, detail=f"Plantilla no encontrada: {slug}")

    unsa_map = _match_unsa_docs(all_templates)
    unsa_path = unsa_map.get(tpl.get("slug", ""))
    src_rel = tpl.get("source_office_path") or tpl.get("relative_path") or ""
    blank_path = (root / src_rel).resolve() if src_rel else None
    if blank_path and not str(blank_path).startswith(str(root)):
        blank_path = None

    inst_dir = _pims_instances_dir().resolve()
    instance_match = None
    if inst_dir.is_dir():
        candidates = sorted(
            (p for p in inst_dir.iterdir() if p.is_file() and tpl.get("slug", "") in p.name and p.suffix.lower() in (".docx", ".xlsx")),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        if candidates:
            instance_match = candidates[0]

    target: Optional[Path] = None
    mode = (source or "auto").lower()
    if mode == "unsa":
        target = unsa_path
    elif mode == "instance":
        target = instance_match
    elif mode == "blank":
        target = blank_path
    else:
        target = instance_match or unsa_path or blank_path

    if not target or not target.is_file():
        raise HTTPException(status_code=404, detail="Archivo no disponible para descarga.")

    ext = target.suffix.lower()
    media = (
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        if ext == ".docx"
        else "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        if ext == ".xlsx"
        else "text/markdown; charset=utf-8"
    )
    return FileResponse(path=str(target), filename=target.name, media_type=media)


@ce_router.get("/pims-templates/readiness")
async def pims_readiness_ce():
    from audicode.features.consent_engine.pims_engine import load_manifest
    manifest = load_manifest(_pims_templates_root())
    tpls = manifest.get("templates", [])
    total = manifest.get("total_templates", len(tpls))
    return {
        "total_templates": total,
        "by_type": {
            "docx": sum(1 for t in tpls if (t.get("file_format") or t.get("file_type")) == "docx"),
            "xlsx": sum(1 for t in tpls if (t.get("file_format") or t.get("file_type")) == "xlsx"),
            "md": sum(1 for t in tpls if (t.get("file_format") or t.get("file_type")) == "md"),
        },
        "rules_active": 26,
        "mcp_tools": 13,
        "status": "READY",
    }


@ce_router.get("/pims-templates/roadmap")
async def pims_roadmap_ce():
    steps = [
        {"step": i, "title": title, "status": "pending"}
        for i, title in enumerate([
            "Definir alcance PIMS (4.1-4.3)",
            "Designar ODP / DPO y roles (5.3)",
            "Aprobar Política PIMS (5.2)",
            "Inventario RAT / ROPA (#28/#18-#20)",
            "Evaluación de riesgos de privacidad (#10/#16)",
            "Declaración de Aplicabilidad SoA (#15)",
            "Avisos de privacidad y consentimiento (#30/#09)",
            "Contratos DPA con encargados (#34/#32)",
            "Procedimiento ARCO-P (#29/#31)",
            "EIPD / DPIA para alto riesgo (#31)",
            "Transferencias internacionales",
            "Gestión de brechas de PII (#37/#38)",
            "Concientización y capacitación (#14)",
            "Auditoría interna PIMS (#25-#27)",
            "Revisión por la dirección (#13)",
        ], start=1)
    ]
    return {"total_steps": 15, "steps": steps}


@ce_router.post("/pims-templates/{slug}/instantiate")
async def instantiate_pims_template_ce(slug: str, request: Request):
    from audicode.features.consent_engine.pims_engine import instantiate_template
    payload = {}
    try:
        payload = await request.json()
    except Exception:
        pass
    out_dir = str(_pims_instances_dir())
    return instantiate_template(
        slug=slug,
        context=payload.get("context") or {},
        output_dir=out_dir,
        templates_root=_pims_templates_root(),
        strip_template_notes=bool(payload.get("strip_template_notes", False)),
    )


@ce_router.post("/pims-templates/audit")
async def audit_pims_template_ce(request: Request):
    from audicode.features.consent_engine.document_auditor import audit_document_bytes
    payload = await request.json()
    fpath = payload.get("file_path")
    if fpath and os.path.isfile(fpath):
        with open(fpath, "rb") as f:
            content = f.read()
        fn = os.path.basename(fpath)
    else:
        raw = str(payload.get("raw_text") or "")
        if not raw:
            raise HTTPException(status_code=400, detail="Se requiere file_path válido o raw_text.")
        content = raw.encode("utf-8")
        fn = payload.get("filename") or "documento_pims.txt"
    return audit_document_bytes(content, fn, doc_type=payload.get("doc_type", "auto"))


@ce_router.post("/pims-templates/remediate")
async def remediate_pims_template_ce(request: Request):
    from audicode.features.consent_engine.deterministic_handlers import remediate_template_gaps
    payload = await request.json()
    return remediate_template_gaps(payload.get("template_slug", ""), payload.get("gaps") or [])


@ce_router.post("/pims-templates/excel/{slug}/sync")
async def sync_pims_excel_ce(slug: str, request: Request):
    from audicode.features.consent_engine.pims_engine import export_records_to_workbook, import_records_from_workbook, load_manifest
    payload = await request.json()
    manifest = load_manifest(_pims_templates_root())
    tpl = next((t for t in manifest.get("templates", []) if t.get("slug") == slug or str(t.get("id") or t.get("order_index")) == str(slug)), None)
    fmt = (tpl.get("file_format") or tpl.get("file_type")) if tpl else None
    if not tpl or fmt != "xlsx":
        raise HTTPException(status_code=404, detail=f"Plantilla Excel no encontrada: {slug}")
    rel_path = tpl.get("source_office_path") or tpl.get("relative_path", "")
    direction = payload.get("direction", "export")
    if direction == "import":
        fpath = payload.get("file_path") or os.path.join(_pims_templates_root(), rel_path)
        recs = import_records_from_workbook(fpath, tpl.get("excel_spec"))
        return {"success": True, "count": len(recs), "records": recs}
    src_path = os.path.join(_pims_templates_root(), rel_path)
    out_path = payload.get("file_path") or str(_pims_instances_dir() / os.path.basename(src_path))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    return export_records_to_workbook(src_path, out_path, payload.get("records") or [], tpl.get("excel_spec"))
