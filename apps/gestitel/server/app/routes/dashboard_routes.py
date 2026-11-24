"""Executive dashboard metrics and targets endpoints."""

from fastapi import APIRouter, Query, Request

from app.core.state import state

router = APIRouter()


# ==========================================
# DASHBOARD
# ==========================================

@router.get("/api/dashboard/")
async def get_dashboard(tab: str = Query("summary")):
    key = f"dashboard_{tab}"
    dump_data = state.prod_data.get(key, {}).get("data")
    if dump_data:
        return dump_data
    return {
        "tab": tab,
        "tabs": [
            {"id": "summary", "label": "Resumen", "icon": "layout-dashboard"},
            {"id": "risk", "label": "Riesgo", "icon": "shield-alert"},
            {"id": "compliance", "label": "Cumplimiento", "icon": "clipboard-check"},
            {"id": "privacy", "label": "Privacidad", "icon": "lock"}
        ],
        "kpis": [],
        "semaphores": [],
        "series": [],
        "charts": [],
        "has_any_data": True,
        "has_sgsi_data": False,
        "risk_period": "Periodo inicial",
        "welcome_message": "Bienvenido al SGSI Integrado de la UNSA.",
        "global_notice": None
    }

@router.get("/api/dashboard-targets/")
async def get_dashboard_targets():
    return state.dashboard_targets_db

@router.api_route("/api/dashboard-targets/{target_id}/", methods=["PATCH", "PUT"])
async def update_dashboard_target(target_id: int, req: Request):
    data = await req.json()
    for t in state.dashboard_targets_db:
        if t.get("id") == target_id:
            t.update(data)
            return t
    data["id"] = target_id
    state.dashboard_targets_db.append(data)
    return data

@router.post("/api/dashboard-targets/{target_id}/reset/")
async def reset_dashboard_target(target_id: int):
    for t in state.dashboard_targets_db:
        if t.get("id") == target_id:
            return t
    return {}

@router.post("/api/dashboard-targets/reset-all/")
async def reset_all_dashboard_targets():
    return {"success": True}

