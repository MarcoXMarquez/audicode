"""Business processes CRUD and Excel import/export endpoints."""

import os

from fastapi import APIRouter, File, HTTPException, Query, Request, UploadFile
from fastapi.responses import FileResponse, StreamingResponse

from app.config import settings
from app.core import excel_io
from app.core.state import state
from app.repository import ProcessRepo

router = APIRouter()


# ==========================================
# PROCESSES (PROCESOS)
# ==========================================

@router.get("/api/processes/stats/")
async def processes_stats():
    return {
        "total": len(state.processes_db),
        "by_type": {
            "E": len([p for p in state.processes_db if p.get("type") in ["E", "Estratégico"]]),
            "O": len([p for p in state.processes_db if p.get("type") in ["O", "Operativo"]]),
            "S": len([p for p in state.processes_db if p.get("type") in ["S", "Soporte"]])
        },
        "strategic": len([p for p in state.processes_db if p.get("type") in ["E", "Estratégico"]]),
        "operational": len([p for p in state.processes_db if p.get("type") in ["O", "Operativo"]]),
        "support": len([p for p in state.processes_db if p.get("type") in ["S", "Soporte"]])
    }

@router.get("/api/processes/")
async def get_processes(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    total = len(state.processes_db)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "count": total,
        "next": f"/api/processes/?page={page+1}" if end < total else None,
        "previous": f"/api/processes/?page={page-1}" if page > 1 else None,
        "results": state.processes_db[start:end]
    }

@router.get("/api/processes/export/")
async def export_processes_excel():
    tpl_path = os.path.join(settings.TEMPLATES_DIR, "process_template.xlsx")
    buf = excel_io.export_to_template_xlsx(tpl_path, state.processes_db, excel_io.PROCESS_COLS)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=procesos_unsa.xlsx"})

@router.get("/api/processes/template/")
async def processes_template():
    tpl_path = os.path.join(settings.TEMPLATES_DIR, "process_template.xlsx")
    if os.path.exists(tpl_path):
        return FileResponse(tpl_path, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", filename="process_template.xlsx")
    buf = excel_io.export_to_template_xlsx("", [], excel_io.PROCESS_COLS)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=process_template.xlsx"})

@router.post("/api/processes/import/")
async def import_processes_excel(file: UploadFile = File(...)):
    content = await file.read()
    rows = excel_io.parse_template_xlsx(content, excel_io.PROCESS_COLS)
    imported = 0
    errors = []
    for r in rows:
        try:
            res = ProcessRepo.upsert_by_code(r)
            if res:
                imported += 1
        except Exception as e:
            errors.append(f"{r.get('code', 'Proceso')}: {str(e)}")
    pg_procs = ProcessRepo.get_all()
    if pg_procs:
        state.processes_db = pg_procs
    return {"success": True, "imported": imported, "errors": errors, "message": f"Importados {imported} procesos correctamente."}

@router.get("/api/processes/{process_id}/")
async def get_process_by_id(process_id: int):
    for p in state.processes_db:
        if p.get("id") == process_id:
            return p
    raise HTTPException(status_code=404, detail="Proceso no encontrado")

@router.post("/api/processes/")
async def create_process(req: Request):
    data = await req.json()
    new_id = len(state.processes_db) + 1
    new_proc = {
        "id": new_id,
        "code": data.get("code") or f"PROC-UNSA-{new_id:02d}",
        "name": data.get("name") or "Nuevo Proceso",
        "type": data.get("type") or "O",
        "area": data.get("area") or "Área UNSA",
        "responsible": data.get("responsible") or "Responsable",
        "objective": data.get("objective") or "Objetivo del proceso",
        "status": data.get("status") or "A"
    }
    try:
        pg_res = ProcessRepo.insert(new_proc)
        if pg_res and "id" in pg_res:
            new_proc["id"] = pg_res["id"]
    except Exception as e:
        print("DB insert process warning:", e)
    state.processes_db.append(new_proc)
    return new_proc

@router.api_route("/api/processes/{process_id}/", methods=["PATCH", "PUT"])
async def update_process(process_id: int, req: Request):
    data = await req.json()
    try:
        ProcessRepo.update(process_id, data)
    except Exception as e:
        print("DB update process warning:", e)
    for p in state.processes_db:
        if p.get("id") == process_id:
            p.update(data)
            return p
    data["id"] = process_id
    state.processes_db.append(data)
    return data

@router.delete("/api/processes/{process_id}/")
async def delete_process(process_id: int):
    state.processes_db = [p for p in state.processes_db if p.get("id") != process_id]
    return {"success": True}



