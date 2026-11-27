"""Risk periods and DPIIA risk evaluations endpoints."""

import io

import openpyxl
from fastapi import APIRouter, Query, Request
from fastapi.responses import StreamingResponse

from app.core.state import state
from app.repository.pims_ops_repo import risk_evals_store, risk_periods_store

router = APIRouter()


def _sync_risk_periods():
    items = risk_periods_store.list_all(state.risk_periods_db)
    state.risk_periods_db = items
    return items


def _sync_risk_evals():
    items = risk_evals_store.list_all(state.risk_evaluations_db)
    state.risk_evaluations_db = items
    return items


# ==========================================
# RISKS & RISK EVALUATIONS
# ==========================================

@router.get("/api/risk-periods/")
async def get_risk_periods():
    return _sync_risk_periods()

@router.post("/api/risk-periods/")
async def create_risk_period(req: Request):
    _sync_risk_periods()
    data = await req.json()
    new_id = max([p.get("id", 0) for p in state.risk_periods_db] + [0]) + 1
    data["id"] = new_id
    risk_periods_store.upsert(data)
    state.risk_periods_db.append(data)
    return data

@router.api_route("/api/risk-periods/{period_id}/", methods=["PATCH", "PUT"])
async def update_risk_period(period_id: int, req: Request):
    _sync_risk_periods()
    data = await req.json()
    for p in state.risk_periods_db:
        if p.get("id") == period_id:
            p.update(data)
            risk_periods_store.upsert(p)
            return p
    data["id"] = period_id
    risk_periods_store.upsert(data)
    state.risk_periods_db.append(data)
    return data

@router.delete("/api/risk-periods/{period_id}/")
async def delete_risk_period(period_id: int):
    _sync_risk_periods()
    risk_periods_store.delete(period_id)
    state.risk_periods_db = [p for p in state.risk_periods_db if p.get("id") != period_id]
    return {"success": True}

@router.get("/api/risk-evaluations/catalogs/")
async def get_risk_catalogs():
    return {
        "threats": [
            {"id": 1, "code": "AMEN-01", "name": "Acceso no autorizado", "category": "Seguridad"},
            {"id": 2, "code": "AMEN-02", "name": "Fuga de información", "category": "Privacidad"}
        ],
        "vulnerabilities": [
            {"id": 1, "code": "VULN-01", "name": "Ausencia de autenticación multifactor", "category": "Técnica"},
            {"id": 2, "code": "VULN-02", "name": "Políticas no formalizadas", "category": "Organizacional"}
        ]
    }

@router.get("/api/risk-evaluations/asset-board/")
async def get_risk_asset_board(page: int = Query(1), page_size: int = Query(20), period: int = Query(1)):
    return {
        "count": len(state.assets_db),
        "results": [
            {
                "asset_id": a["id"],
                "code": a["code"],
                "name": a["name"],
                "appraisal_band": a.get("appraisal_band", "MEDIO"),
                "risk_count": 1,
                "max_risk_level": "Alto"
            }
            for a in state.assets_db
        ]
    }

@router.get("/api/risk-evaluations/stats/")
async def get_risk_stats(tab: str = Query("evaluation"), period: int = Query(1)):
    return {
        "total": len(state.risk_evaluations_db),
        "high_critical": 1,
        "needs_treatment": 1,
        "with_treatment": 1,
        "residual_high_critical": 0
    }

@router.get("/api/risk-evaluations/")
async def get_risk_evaluations(period: int = Query(1)):
    _sync_risk_evals()
    return {
        "count": len(state.risk_evaluations_db),
        "next": None,
        "previous": None,
        "results": state.risk_evaluations_db
    }

@router.get("/api/risk-evaluations/{risk_id}/")
async def get_risk_evaluation_by_id(risk_id: int):
    _sync_risk_evals()
    for r in state.risk_evaluations_db:
        if r.get("id") == risk_id:
            return r
    return state.risk_evaluations_db[0] if state.risk_evaluations_db else {}

@router.post("/api/risk-evaluations/")
async def create_risk_evaluation(req: Request):
    _sync_risk_evals()
    data = await req.json()
    new_id = max([r.get("id", 0) for r in state.risk_evaluations_db] + [0]) + 1
    data["id"] = new_id
    risk_evals_store.upsert(data)
    state.risk_evaluations_db.append(data)
    return data

@router.api_route("/api/risk-evaluations/{risk_id}/", methods=["PATCH", "PUT"])
async def update_risk_evaluation(risk_id: int, req: Request):
    _sync_risk_evals()
    data = await req.json()
    for r in state.risk_evaluations_db:
        if r.get("id") == risk_id:
            r.update(data)
            risk_evals_store.upsert(r)
            return r
    data["id"] = risk_id
    risk_evals_store.upsert(data)
    state.risk_evaluations_db.append(data)
    return data

@router.delete("/api/risk-evaluations/{risk_id}/")
async def delete_risk_evaluation(risk_id: int):
    _sync_risk_evals()
    risk_evals_store.delete(risk_id)
    state.risk_evaluations_db = [r for r in state.risk_evaluations_db if r.get("id") != risk_id]
    return {"success": True}

@router.get("/api/risk-evaluations/export/")
async def export_risks_excel():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Riesgos_UNSA"
    ws.append(["ID", "Periodo", "Activo", "Amenaza", "Vulnerabilidad", "Probabilidad", "Impacto", "Riesgo Inherente", "Nivel", "Tratamiento"])
    for r in state.risk_evaluations_db:
        ws.append([r.get("id"), r.get("period"), r.get("asset"), r.get("threat"), r.get("vulnerability"), r.get("probability"), r.get("impact"), r.get("inherent_risk"), r.get("inherent_level"), r.get("treatment_type")])
    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=riesgos_unsa.xlsx"})

