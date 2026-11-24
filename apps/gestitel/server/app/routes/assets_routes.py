"""Information assets CRUD and Excel import/export endpoints."""

import os

from fastapi import APIRouter, File, HTTPException, Query, Request, UploadFile
from fastapi.responses import FileResponse, StreamingResponse

from app.config import settings
from app.core import excel_io
from app.core.state import apply_asset_appraisal, state
from app.repository import AssetRepo

router = APIRouter()


# ==========================================
# ASSETS (INVENTARIO DE ACTIVOS)
# ==========================================

@router.get("/api/assets/stats/")
async def assets_stats():
    return {
        "total": len(state.assets_db),
        "in_scope": len(state.assets_db),
        "by_classification": {
            "Confidencial": len([a for a in state.assets_db if "Confidencial" in a.get("classification", "")]),
            "Restringido": len([a for a in state.assets_db if "Restringido" in a.get("classification", "")])
        }
    }

@router.get("/api/assets/")
async def get_assets(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    total = len(state.assets_db)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "count": total,
        "next": f"/api/assets/?page={page+1}" if end < total else None,
        "previous": f"/api/assets/?page={page-1}" if page > 1 else None,
        "results": state.assets_db[start:end]
    }

@router.get("/api/assets/export/")
async def export_assets_excel():
    tpl_path = os.path.join(settings.TEMPLATES_DIR, "asset_template.xlsx")
    buf = excel_io.export_to_template_xlsx(tpl_path, state.assets_db, excel_io.ASSET_COLS)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=activos_unsa.xlsx"})

@router.get("/api/assets/template/")
async def assets_template():
    tpl_path = os.path.join(settings.TEMPLATES_DIR, "asset_template.xlsx")
    if os.path.exists(tpl_path):
        return FileResponse(tpl_path, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", filename="asset_template.xlsx")
    buf = excel_io.export_to_template_xlsx("", [], excel_io.ASSET_COLS)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=asset_template.xlsx"})

@router.post("/api/assets/import/")
async def import_assets_excel(file: UploadFile = File(...)):
    content = await file.read()
    rows = excel_io.parse_template_xlsx(content, excel_io.ASSET_COLS)
    imported = 0
    errors = []
    for r in rows:
        try:
            res = AssetRepo.upsert_by_code(r)
            if res:
                imported += 1
        except Exception as e:
            errors.append(f"{r.get('name', 'Activo')}: {str(e)}")
    pg_assets = AssetRepo.get_all()
    if pg_assets:
        for a in pg_assets:
            apply_asset_appraisal(a, default_level=2.0, respect_method=False)
        state.assets_db = pg_assets
    return {"success": True, "imported": imported, "errors": errors, "message": f"Importados {imported} activos correctamente."}

@router.get("/api/assets/{asset_id}/")
async def get_asset_by_id(asset_id: int):
    for a in state.assets_db:
        if a.get("id") == asset_id:
            return a
    raise HTTPException(status_code=404, detail="Activo no encontrado")

@router.post("/api/assets/")
async def create_asset(req: Request):
    data = await req.json()
    new_id = len(state.assets_db) + 1
    data["id"] = new_id
    if "code" not in data:
        data["code"] = f"ACT-UNSA-{new_id:03d}"
    try:
        pg_res = AssetRepo.insert(data)
        if pg_res and "id" in pg_res:
            data["id"] = pg_res["id"]
    except Exception as e:
        print("DB insert asset warning:", e)
    state.assets_db.append(data)
    return data

@router.api_route("/api/assets/{asset_id}/", methods=["PATCH", "PUT"])
async def update_asset(asset_id: int, req: Request):
    data = await req.json()
    try:
        AssetRepo.update(asset_id, data)
    except Exception as e:
        print("DB update asset warning:", e)
    for a in state.assets_db:
        if a.get("id") == asset_id:
            a.update(data)
            # Recompute CID score and appraisal band if present
            try:
                apply_asset_appraisal(a, default_level=0.0, respect_method=True)
            except Exception:
                pass
            return a
    data["id"] = asset_id
    state.assets_db.append(data)
    return data

@router.delete("/api/assets/{asset_id}/")
async def delete_asset(asset_id: int):
    state.assets_db = [a for a in state.assets_db if a.get("id") != asset_id]
    return {"success": True}

