"""Privacy & security training endpoints."""

import io

import openpyxl
from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse

from app.core.state import state
from app.repository.pims_ops_repo import trainings_store

router = APIRouter()


def _sync_trainings():
    items = trainings_store.list_all(state.trainings_db)
    state.trainings_db = items
    return items


# ==========================================
# TRAININGS (CAPACITACIONES)
# ==========================================

@router.get("/api/trainings/stats/")
async def get_trainings_stats():
    return {
        "trainings": len(state.trainings_db),
        "assignments": 5,
        "completed": 5,
        "in_progress": 0
    }

@router.get("/api/trainings/")
async def get_trainings():
    _sync_trainings()
    return {
        "count": len(state.trainings_db),
        "next": None,
        "previous": None,
        "results": state.trainings_db
    }

@router.get("/api/trainings/{training_id}/")
async def get_training_by_id(training_id: int):
    _sync_trainings()
    for t in state.trainings_db:
        if t.get("id") == training_id:
            return t
    return state.trainings_db[0] if state.trainings_db else {}

@router.post("/api/trainings/")
async def create_training(req: Request):
    _sync_trainings()
    data = await req.json()
    new_id = max([t.get("id", 0) for t in state.trainings_db] + [0]) + 1
    data["id"] = new_id
    trainings_store.upsert(data)
    state.trainings_db.append(data)
    return data

@router.api_route("/api/trainings/{training_id}/", methods=["PATCH", "PUT"])
async def update_training(training_id: int, req: Request):
    _sync_trainings()
    data = await req.json()
    for t in state.trainings_db:
        if t.get("id") == training_id:
            t.update(data)
            trainings_store.upsert(t)
            return t
    data["id"] = training_id
    trainings_store.upsert(data)
    state.trainings_db.append(data)
    return data

@router.delete("/api/trainings/{training_id}/")
async def delete_training(training_id: int):
    _sync_trainings()
    trainings_store.delete(training_id)
    state.trainings_db = [t for t in state.trainings_db if t.get("id") != training_id]
    return {"success": True}

@router.get("/api/trainings/export/")
async def export_trainings_excel():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Capacitaciones_UNSA"
    ws.append(["ID", "Título", "Instructor", "Horas", "Estado"])
    for t in state.trainings_db:
        ws.append([t.get("id"), t.get("title"), t.get("instructor"), t.get("duration_hours"), t.get("status")])
    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=capacitaciones_unsa.xlsx"})

