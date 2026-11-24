"""FastAPI entrypoint, middleware, router mounting and SPA static serving."""

import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.core.bootstrap import sync_from_postgres
from app.routes import ALL_ROUTERS

app = FastAPI(title="GESTITEL Production Clone & Consent Orchestrator", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    sync_from_postgres()


for _router in ALL_ROUTERS:
    app.include_router(_router)


# ==========================================
# STATIC FILES & SPA FALLBACK
# ==========================================

@app.get("/media/{media_path:path}")
async def serve_media(media_path: str):
    file_path = os.path.join(settings.MEDIA_DIR, media_path)
    if os.path.exists(file_path) and os.path.isfile(file_path):
        return FileResponse(file_path)
    raise HTTPException(status_code=404, detail="Archivo no encontrado")

@app.get("/static/assets/{asset_name}")
async def serve_static_assets(asset_name: str):
    file_path = os.path.join(settings.STATIC_DIR, "assets", asset_name)
    if os.path.exists(file_path):
        media_type = "text/css" if asset_name.endswith(".css") else "application/javascript" if asset_name.endswith(".js") else None
        return FileResponse(file_path, media_type=media_type, headers={"Cache-Control": "no-cache, no-store, must-revalidate"})
    raise HTTPException(status_code=404, detail="Asset no encontrado")

if os.path.exists(settings.STATIC_DIR):
    app.mount("/static", StaticFiles(directory=settings.STATIC_DIR), name="static")

@app.get("/{full_path:path}")
async def spa_fallback(full_path: str):
    index_path = os.path.join(settings.STATIC_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path, media_type="text/html", headers={"Cache-Control": "no-cache, no-store, must-revalidate"})
    return HTMLResponse("<h1>GESTITEL Reconstructed Backend Online</h1>")
