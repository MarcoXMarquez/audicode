"""Internal and external audits endpoints."""

import io

import openpyxl
from fastapi import APIRouter, Query, Request
from fastapi.responses import StreamingResponse

from app.core.state import state
from app.core.pims_engine import build_checklist_items_for_role
from app.repository.pims_ops_repo import audits_store

router = APIRouter()


def _sync_audits():
    items = audits_store.list_all(state.audits_db)
    state.audits_db = items
    return items


# ==========================================
# AUDITS (AUDITORÍAS)
# ==========================================

@router.get("/api/audits/stats/")
async def get_audits_stats():
    total = len(state.audits_db)
    in_prog = len([a for a in state.audits_db if a.get("status") in ["en_progreso", "en_curso", "IP"]])
    findings_count = sum(len(a.get("hallazgos", [])) for a in state.audits_db) or 1
    return {
        "total": total,
        "in_progress": in_prog,
        "findings": findings_count,
        "nonconformities": 1,
        "overdue_actions": 0,
        "closed_actions": 0
    }

@router.get("/api/audits/")
async def get_audits(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    _sync_audits()
    total = len(state.audits_db)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "count": total,
        "next": f"/api/audits/?page={page+1}" if end < total else None,
        "previous": f"/api/audits/?page={page-1}" if page > 1 else None,
        "results": state.audits_db[start:end]
    }

@router.get("/api/audits/{audit_id}/")
async def get_audit_by_id(audit_id: int):
    _sync_audits()
    for a in state.audits_db:
        if a.get("id") == audit_id:
            return a
    return state.audits_db[0] if state.audits_db else {}

@router.post("/api/audits/")
async def create_audit(req: Request):
    _sync_audits()
    data = await req.json()
    new_id = max([a.get("id", 0) for a in state.audits_db] + [0]) + 1
    data["id"] = new_id
    if "code" not in data:
        data["code"] = f"AUD-2026-{new_id:03d}"
    if "status" not in data:
        data["status"] = "planificada"
    if "hallazgos" not in data:
        data["hallazgos"] = []
    if not data.get("checklist"):
        role_profile = data.get("role_profile", "BOTH")
        data["checklist"] = build_checklist_items_for_role(role_profile)
    audits_store.upsert(data)
    state.audits_db.append(data)
    return data

@router.api_route("/api/audits/{audit_id}/", methods=["PATCH", "PUT"])
async def update_audit(audit_id: int, req: Request):
    _sync_audits()
    data = await req.json()
    for a in state.audits_db:
        if a.get("id") == audit_id:
            a.update(data)
            audits_store.upsert(a)
            return a
    data["id"] = audit_id
    audits_store.upsert(data)
    state.audits_db.append(data)
    return data

@router.delete("/api/audits/{audit_id}/")
async def delete_audit(audit_id: int):
    _sync_audits()
    audits_store.delete(audit_id)
    state.audits_db = [a for a in state.audits_db if a.get("id") != audit_id]
    return {"success": True}

@router.get("/api/audits/export/")
async def export_audits_excel():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Auditorias_UNSA"
    ws.append(["Código", "Nombre", "Tipo", "Estado", "Líder", "Fecha Inicio", "Fecha Fin"])
    for a in state.audits_db:
        ws.append([a.get("code"), a.get("name"), a.get("type"), a.get("status"), a.get("leader"), a.get("start_date"), a.get("end_date")])
    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=auditorias_unsa.xlsx"})

