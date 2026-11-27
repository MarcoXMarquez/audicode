"""ARCO-P data subject requests endpoints."""

import io

import openpyxl
from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import StreamingResponse

from app.core.state import state
from app.repository.pims_ops_repo import arcop_store

router = APIRouter()


def _sync_arcop():
    items = arcop_store.list_all(state.arcop_db)
    state.arcop_db = items
    return items


# ==========================================
# ARCO-P REQUESTS (SOLICITUDES ARCO-P)
# ==========================================

@router.get("/api/arcop-requests/stats/")
async def get_arcop_stats():
    total = len(state.arcop_db)
    received = len([r for r in state.arcop_db if r.get("status") in ["Recibido", "recibido"]])
    return {
        "total": total,
        "received": received,
        "in_process": 0,
        "resolved": 0,
        "rejected": 0,
        "overdue": 0
    }

@router.get("/api/arcop-requests/")
async def get_arcop_requests(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    total = len(state.arcop_db)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "count": total,
        "next": f"/api/arcop-requests/?page={page+1}" if end < total else None,
        "previous": f"/api/arcop-requests/?page={page-1}" if page > 1 else None,
        "results": state.arcop_db[start:end]
    }

@router.get("/api/arcop-requests/{request_id}/")
async def get_arcop_by_id(request_id: int):
    for r in state.arcop_db:
        if r.get("id") == request_id:
            return r
    return state.arcop_db[0] if state.arcop_db else {}

@router.post("/api/arcop-requests/")
async def create_arcop(req: Request):
    _sync_arcop()
    data = await req.json()
    new_id = max([r.get("id", 0) for r in state.arcop_db] + [0]) + 1
    data["id"] = new_id
    if "code" not in data:
        data["code"] = f"ARCO-2026-{new_id:04d}"
    if "status" not in data:
        data["status"] = "Recibido"
    arcop_store.upsert(data)
    state.arcop_db.append(data)
    return data

@router.api_route("/api/arcop-requests/{request_id}/", methods=["PATCH", "PUT"])
async def update_arcop(request_id: int, req: Request):
    _sync_arcop()
    data = await req.json()
    for r in state.arcop_db:
        if r.get("id") == request_id:
            r.update(data)
            arcop_store.upsert(r)
            return r
    data["id"] = request_id
    arcop_store.upsert(data)
    state.arcop_db.append(data)
    return data

@router.delete("/api/arcop-requests/{request_id}/")
async def delete_arcop(request_id: int):
    _sync_arcop()
    arcop_store.delete(request_id)
    state.arcop_db = [r for r in state.arcop_db if r.get("id") != request_id]
    return {"success": True}

@router.post("/api/arcop-requests/{request_id}/actions/")
async def add_arcop_action(request_id: int, req: Request):
    data = await req.json()
    for r in state.arcop_db:
        if r.get("id") == request_id:
            if "new_status" in data:
                r["status"] = data["new_status"]
            return r
    raise HTTPException(status_code=404, detail="Solicitud ARCO-P no encontrada")

@router.get("/api/arcop-requests/{request_id}/history/")
async def get_arcop_history(request_id: int):
    return [
        {"id": 1, "created_at": "2026-10-28T09:00:00Z", "user": "Mesa de Partes", "action": "Solicitud ingresada", "note": "Recepción conforme."}
    ]

@router.get("/api/arcop-requests/{request_id}/attachments/")
async def get_arcop_attachments(request_id: int):
    return []

@router.post("/api/arcop-requests/{request_id}/attachments/")
async def upload_arcop_attachment(request_id: int, req: Request):
    return {"id": 1, "filename": "solicitud.pdf", "url": "/media/solicitud.pdf"}

@router.get("/api/arcop-requests/export/")
async def export_arcop_excel():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "ARCO_UNSA"
    ws.append(["Nº Caso", "Solicitante", "Documento", "Derecho", "Estado", "Prioridad", "Fecha Límite"])
    for arc in state.arcop_db:
        ws.append([arc.get("code"), f"{arc.get('first_name', '')} {arc.get('last_name', '')}", arc.get("id_number"), arc.get("right_type"), arc.get("status"), arc.get("priority"), arc.get("deadline_at")])
    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=arcop_unsa.xlsx"})

