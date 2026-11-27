"""Security & privacy incidents endpoints."""

import io

import openpyxl
from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import StreamingResponse

from app.core.state import state
from app.repository.pims_ops_repo import incidents_store

router = APIRouter()


def _sync_incidents():
    items = incidents_store.list_all(state.incidents_db)
    state.incidents_db = items
    return items


# ==========================================
# INCIDENTS (INCIDENTES)
# ==========================================

@router.get("/api/incidents/stats/")
async def get_incidents_stats():
    return {
        "total": len(state.incidents_db),
        "open": len([i for i in state.incidents_db if i.get("status") in ["Abierto", "open"]]),
        "in_progress": len([i for i in state.incidents_db if i.get("status") in ["En proceso", "in_progress"]]),
        "closed": len([i for i in state.incidents_db if i.get("status") in ["Cerrado", "closed"]])
    }

@router.get("/api/incidents/")
async def get_incidents(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    total = len(state.incidents_db)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "count": total,
        "next": f"/api/incidents/?page={page+1}" if end < total else None,
        "previous": f"/api/incidents/?page={page-1}" if page > 1 else None,
        "results": state.incidents_db[start:end]
    }

@router.get("/api/incidents/{incident_id}/")
async def get_incident_by_id(incident_id: int):
    for inc in state.incidents_db:
        if inc.get("id") == incident_id:
            return inc
    return state.incidents_db[0] if state.incidents_db else {}

@router.post("/api/incidents/")
async def create_incident(req: Request):
    _sync_incidents()
    data = await req.json()
    new_id = max([i.get("id", 0) for i in state.incidents_db] + [0]) + 1
    data["id"] = new_id
    if "code" not in data:
        data["code"] = f"INC-{new_id:03d}"
    if "status" not in data:
        data["status"] = "Abierto"
    incidents_store.upsert(data)
    state.incidents_db.append(data)
    return data

@router.api_route("/api/incidents/{incident_id}/", methods=["PATCH", "PUT"])
async def update_incident(incident_id: int, req: Request):
    _sync_incidents()
    data = await req.json()
    for inc in state.incidents_db:
        if inc.get("id") == incident_id:
            inc.update(data)
            incidents_store.upsert(inc)
            return inc
    data["id"] = incident_id
    incidents_store.upsert(data)
    state.incidents_db.append(data)
    return data

@router.delete("/api/incidents/{incident_id}/")
async def delete_incident(incident_id: int):
    _sync_incidents()
    incidents_store.delete(incident_id)
    state.incidents_db = [inc for inc in state.incidents_db if inc.get("id") != incident_id]
    return {"success": True}

@router.post("/api/incidents/{incident_id}/notify/")
async def notify_incident(incident_id: int):
    for inc in state.incidents_db:
        if inc.get("id") == incident_id:
            inc["measure_reported_authorities"] = True
            inc["status"] = "En proceso"
            return inc
    raise HTTPException(status_code=404, detail="Incidente no encontrado")

@router.get("/api/incidents/{incident_id}/history/")
async def get_incident_history(incident_id: int):
    return [
        {"id": 1, "created_at": "2026-10-26T10:15:00Z", "user": "Ana María Quispe", "action": "Reporte inicial", "note": "Laboratorio 204."}
    ]

@router.get("/api/incidents/{incident_id}/attachments/")
async def get_incident_attachments(incident_id: int):
    return []

@router.post("/api/incidents/{incident_id}/attachments/")
async def upload_incident_attachment(incident_id: int, req: Request):
    return {"id": 1, "filename": "evidencia.png", "url": "/media/evidencia.png"}

@router.get("/api/incidents/export/")
async def export_incidents_excel():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Incidentes_UNSA"
    ws.append(["Código", "Título", "Fecha", "Tipo", "Severidad", "Impacto", "Estado", "Reportado Por"])
    for inc in state.incidents_db:
        ws.append([inc.get("code"), inc.get("title"), inc.get("incident_date"), inc.get("incident_type"), inc.get("severity"), inc.get("impact"), inc.get("status"), inc.get("reported_by")])
    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=incidentes_unsa.xlsx"})

