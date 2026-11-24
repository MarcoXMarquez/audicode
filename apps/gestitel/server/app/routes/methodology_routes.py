"""Evaluation matrices and appraisal range endpoints."""

from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, Request

from app.core.state import state
from app.repository import AppraisalRangeRepo, EvaluationMatrixRepo

router = APIRouter()


# ==========================================
# METHODOLOGY & EVALUATION MATRICES
# ==========================================

@router.get("/api/evaluation-matrices/")
async def get_evaluation_matrices():
    return {
        "count": len(state.evaluation_matrices_db),
        "next": None,
        "previous": None,
        "results": state.evaluation_matrices_db
    }

@router.get("/api/evaluation-matrices/{matrix_id}/")
async def get_evaluation_matrix_by_id(matrix_id: int):
    for m in state.evaluation_matrices_db:
        if m.get("id") == matrix_id:
            return m
    raise HTTPException(status_code=404, detail="Matriz no encontrada")

@router.api_route("/api/evaluation-matrices/{matrix_id}/", methods=["PATCH", "PUT"])
async def update_evaluation_matrix(matrix_id: int, req: Request):
    data = await req.json()
    try:
        EvaluationMatrixRepo.update(matrix_id, data)
    except Exception as e:
        print("DB update matrix warning:", e)
    for m in state.evaluation_matrices_db:
        if m.get("id") == matrix_id:
            m.update(data)
            m["updated_at"] = datetime.now(timezone.utc).isoformat()
            return m
    data["id"] = matrix_id
    state.evaluation_matrices_db.append(data)
    return data

@router.get("/api/appraisal-ranges/")
async def get_appraisal_ranges():
    return {
        "count": len(state.appraisal_ranges_db),
        "next": None,
        "previous": None,
        "results": state.appraisal_ranges_db
    }

@router.get("/api/appraisal-ranges/{range_id}/")
async def get_appraisal_range(range_id: int):
    for r in state.appraisal_ranges_db:
        if r.get("id") == range_id:
            return r
    raise HTTPException(status_code=404, detail="Rango no encontrado")

@router.api_route("/api/appraisal-ranges/{range_id}/", methods=["PATCH", "PUT"])
async def update_appraisal_range(range_id: int, req: Request):
    data = await req.json()
    try:
        AppraisalRangeRepo.update(range_id, data)
    except Exception as e:
        print("DB update appraisal range warning:", e)
    for r in state.appraisal_ranges_db:
        if r.get("id") == range_id:
            r.update(data)
            return r
    data["id"] = range_id
    state.appraisal_ranges_db.append(data)
    return data

@router.post("/api/appraisal-ranges/")
async def create_appraisal_range(req: Request):
    data = await req.json()
    new_id = len(state.appraisal_ranges_db) + 1
    data["id"] = new_id
    state.appraisal_ranges_db.append(data)
    return data

@router.delete("/api/appraisal-ranges/{range_id}/")
async def delete_appraisal_range(range_id: int):
    state.appraisal_ranges_db = [r for r in state.appraisal_ranges_db if r.get("id") != range_id]
    return {"success": True}

