"""ISO 27001/27701 Annex-A controls and gap requirements endpoints."""

import io
from typing import Optional

import openpyxl
from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import StreamingResponse

from app.core.state import state

router = APIRouter()


# ==========================================
# GAP REQUIREMENTS & ANNEX-A CONTROLS (SOA)
# ==========================================

@router.get("/api/annex-a-controls/meta/")
async def get_annex_a_meta():
    meta = state.prod_data.get("annex_a_controls_meta", {}).get("data")
    if not meta:
        meta = {
            "standard": {
                "code": "ISO27001_27701_INT",
                "label": "ISO/IEC 27001:2022 + ISO/IEC 27701:2025 (integrada)",
                "annex_label": "Anexo A de ISO/IEC 27001:2022 y Tablas A.1–A.2 de ISO/IEC 27701:2025",
                "total_controls": 142,
                "is_superseded": False
            },
            "groups": [],
            "roles": [],
            "sources": [],
            "has_law_29733": True
        }
    return meta

@router.get("/api/annex-a-controls/")
async def get_annex_a_controls(page: int = Query(1, ge=1), page_size: int = Query(100, ge=1, le=200)):
    total = len(state.annex_a_controls_db)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "count": total,
        "next": f"/api/annex-a-controls/?page={page+1}&page_size={page_size}" if end < total else None,
        "previous": f"/api/annex-a-controls/?page={page-1}&page_size={page_size}" if page > 1 else None,
        "results": state.annex_a_controls_db[start:end]
    }

@router.get("/api/gap-matrix/dashboard/")
async def get_gap_matrix_dashboard():
    dashboard = state.prod_data.get("gap_matrix_dashboard", {}).get("data")
    return dashboard or []

@router.get("/api/annex-a-assessments/stats/")
async def get_annex_a_assessments_stats():
    total = len(state.annex_a_assessments_db)
    applicable_true = len([c for c in state.annex_a_assessments_db if c.get("is_applicable", True)])
    applicable_false = total - applicable_true
    return {
        "total": total,
        "by_status": {"P": total},
        "by_is_applicable": {"true": applicable_true, "false": applicable_false}
    }

@router.get("/api/annex-a-assessments/")
async def get_annex_a_assessments(
    page: int = Query(1, ge=1),
    page_size: int = Query(100, ge=1, le=200),
    annex_a_control__group_code: Optional[str] = Query(None),
    applicable_to: Optional[str] = Query(None),
    annex_a_control__source_standard: Optional[str] = Query(None),
    is_applicable: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    q: Optional[str] = Query(None)
):
    filtered = state.annex_a_assessments_db
    if annex_a_control__group_code and annex_a_control__group_code != "todos":
        filtered = [c for c in filtered if c.get("annex_a_control_group_code") == annex_a_control__group_code]
    if applicable_to and applicable_to != "todos":
        filtered = [c for c in filtered if c.get("annex_a_control_applicable_role") == applicable_to]
    if annex_a_control__source_standard and annex_a_control__source_standard != "todas":
        filtered = [c for c in filtered if c.get("annex_a_control_source_standard") == annex_a_control__source_standard]
    if is_applicable and is_applicable != "todas":
        is_app_bool = is_applicable.lower() in ["true", "1", "si", "sí"]
        filtered = [c for c in filtered if bool(c.get("is_applicable")) == is_app_bool]
    if status and status != "todos":
        filtered = [c for c in filtered if c.get("status") == status]
    if q:
        q_l = q.lower()
        filtered = [c for c in filtered if q_l in (c.get("annex_a_control_code", "") + c.get("annex_a_control_name", "")).lower()]
    
    total = len(filtered)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "count": total,
        "next": f"/api/annex-a-assessments/?page={page+1}&page_size={page_size}" if end < total else None,
        "previous": f"/api/annex-a-assessments/?page={page-1}&page_size={page_size}" if page > 1 else None,
        "results": filtered[start:end]
    }

@router.api_route("/api/annex-a-assessments/{assessment_id}/", methods=["PATCH", "PUT"])
async def update_annex_a_assessment(assessment_id: int, req: Request):
    data = await req.json()
    for item in state.annex_a_assessments_db:
        if item.get("id") == assessment_id:
            item.update(data)
            return item
    raise HTTPException(status_code=404, detail="Control no encontrado")

@router.get("/api/annex-a-assessments/export/")
async def export_annex_a_excel():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "SOA_Controles"
    ws.append(["Código", "Control", "Grupo", "Norma", "Rol", "Aplicabilidad", "Estado"])
    for c in state.annex_a_assessments_db:
        ws.append([
            c.get("annex_a_control_code"),
            c.get("annex_a_control_name"),
            c.get("annex_a_control_group_code"),
            c.get("annex_a_control_source_standard"),
            c.get("annex_a_control_applicable_role_display"),
            "SÍ" if c.get("is_applicable") else "NO",
            c.get("status")
        ])
    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=declaracion_aplicabilidad_soa.xlsx"})

@router.get("/api/gap-requirements/stats/")
async def get_gap_stats():
    total = len(state.gap_requirements_db)
    pending = len([r for r in state.gap_requirements_db if r.get("status", "P") == "P"])
    in_progress = len([r for r in state.gap_requirements_db if r.get("status") == "E"])
    compliant = len([r for r in state.gap_requirements_db if r.get("status") == "C"])
    return {
        "total": total,
        "by_status": {"P": pending, "E": in_progress, "C": compliant},
        "by_priority": {"A": 58, "M": 10, "B": 1},
        "avg_compliance": 0
    }

@router.get("/api/gap-requirements/")
async def get_gap_requirements(
    page: int = Query(1, ge=1),
    page_size: int = Query(100, ge=1, le=200),
    soa_clause: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    q: Optional[str] = Query(None)
):
    filtered = state.gap_requirements_db
    if soa_clause and soa_clause != "todas":
        filtered = [r for r in filtered if str(r.get("soa_clause")) == str(soa_clause)]
    if status and status != "todos":
        filtered = [r for r in filtered if r.get("status") == status]
    if q:
        q_l = q.lower()
        filtered = [r for r in filtered if q_l in (r.get("requirement_code", "") + r.get("description", "")).lower()]
    
    total = len(filtered)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "count": total,
        "next": f"/api/gap-requirements/?page={page+1}&page_size={page_size}" if end < total else None,
        "previous": f"/api/gap-requirements/?page={page-1}&page_size={page_size}" if page > 1 else None,
        "results": filtered[start:end]
    }

@router.api_route("/api/gap-requirements/{req_id}/", methods=["PATCH", "PUT"])
async def update_gap_requirement(req_id: int, req: Request):
    data = await req.json()
    for item in state.gap_requirements_db:
        if item.get("id") == req_id:
            item.update(data)
            return item
    raise HTTPException(status_code=404, detail="Requisito no encontrado")

@router.get("/api/gap-requirements/export/")
async def export_gap_requirements_excel():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Matriz_Brecha"
    ws.append(["Cláusula", "Código", "Descripción", "Prioridad", "Estado"])
    for r in state.gap_requirements_db:
        ws.append([r.get("soa_clause"), r.get("requirement_code"), r.get("description"), r.get("priority"), r.get("status")])
    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=matriz_de_brecha.xlsx"})

