"""Privacy & security training endpoints."""

import io

import openpyxl
from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse

from app.core.state import state

router = APIRouter()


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
    return {
        "count": len(state.trainings_db),
        "next": None,
        "previous": None,
        "results": state.trainings_db
    }

@router.get("/api/trainings/{training_id}/")
async def get_training_by_id(training_id: int):
    for t in state.trainings_db:
        if t.get("id") == training_id:
            return t
    return state.trainings_db[0] if state.trainings_db else {}

@router.post("/api/trainings/")
async def create_training(req: Request):
    data = await req.json()
    new_id = len(state.trainings_db) + 1
    data["id"] = new_id
    state.trainings_db.append(data)
    return data

@router.api_route("/api/trainings/{training_id}/", methods=["PATCH", "PUT"])
async def update_training(training_id: int, req: Request):
    data = await req.json()
    for t in state.trainings_db:
        if t.get("id") == training_id:
            t.update(data)
            return t
    data["id"] = training_id
    state.trainings_db.append(data)
    return data

@router.delete("/api/trainings/{training_id}/")
async def delete_training(training_id: int):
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

