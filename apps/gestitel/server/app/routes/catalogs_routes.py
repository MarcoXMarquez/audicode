"""System catalogs and catalog item endpoints."""

from fastapi import APIRouter, Request

from app.core.state import state

router = APIRouter()


# ==========================================
# SYSTEM CATALOGS
# ==========================================

@router.get("/api/system-catalogs/")
async def get_system_catalogs():
    return {
        "count": len(state.catalogs_db),
        "next": None,
        "previous": None,
        "results": state.catalogs_db
    }

@router.get("/api/system-catalogs/stats/")
async def get_system_catalogs_stats():
    return {
        "catalogs": {"total": len(state.catalogs_db)},
        "items": {"total": len(state.catalog_items_db)}
    }

@router.api_route("/api/system-catalogs/{catalog_id}/", methods=["PATCH", "PUT"])
async def update_system_catalog(catalog_id: int, req: Request):
    data = await req.json()
    for c in state.catalogs_db:
        if c.get("id") == catalog_id:
            c.update(data)
            return c
    return data

@router.get("/api/system-catalog-items/")
async def get_system_catalog_items():
    return {
        "count": len(state.catalog_items_db),
        "next": None,
        "previous": None,
        "results": state.catalog_items_db
    }

@router.get("/api/system-catalog-items/stats/")
async def get_system_catalog_items_stats():
    return {"total": len(state.catalog_items_db)}

@router.post("/api/system-catalog-items/")
async def create_system_catalog_item(req: Request):
    data = await req.json()
    new_id = len(state.catalog_items_db) + 1
    data["id"] = new_id
    state.catalog_items_db.append(data)
    return data

@router.api_route("/api/system-catalog-items/{item_id}/", methods=["PATCH", "PUT"])
async def update_system_catalog_item(item_id: int, req: Request):
    data = await req.json()
    for item in state.catalog_items_db:
        if item.get("id") == item_id:
            item.update(data)
            return item
    return data

@router.delete("/api/system-catalog-items/{item_id}/")
async def delete_system_catalog_item(item_id: int):
    state.catalog_items_db = [item for item in state.catalog_items_db if item.get("id") != item_id]
    return {"success": True}

