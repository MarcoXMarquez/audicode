"""SGSI/PIMS documents, versions and Excel import/export endpoints."""

import os
from datetime import datetime, timezone

from fastapi import APIRouter, File, HTTPException, Query, Request, UploadFile
from fastapi.responses import FileResponse, StreamingResponse

from app.config import settings
from app.core import excel_io
from app.core.state import state
from app.repository import DocumentRepo
from app.repository.pims_templates_repo import DocumentVersionRepo
from app.core.pims_engine import scan_unfilled_placeholders

router = APIRouter()


# ==========================================
# DOCUMENTS (GESTIÓN DOCUMENTAL)
# ==========================================

@router.get("/api/documents/stats/")
async def documents_stats():
    by_status = {"V": 0, "R": 0, "B": 0, "O": 0}
    for d in state.documents_db:
        st = d.get("status", "B")
        by_status[st] = by_status.get(st, 0) + 1
    total = len(state.documents_db)
    return {
        "total": total,
        "by_status": by_status,
        "document_limit": None,
        "documents_used": total,
        "documents_remaining": None,
    }

@router.get("/api/documents/")
async def get_documents(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    total = len(state.documents_db)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "count": total,
        "next": f"/api/documents/?page={page+1}" if end < total else None,
        "previous": f"/api/documents/?page={page-1}" if page > 1 else None,
        "results": state.documents_db[start:end]
    }

@router.get("/api/documents/export/")
async def export_documents_excel():
    tpl_path = os.path.join(settings.TEMPLATES_DIR, "document_template.xlsx")
    buf = excel_io.export_to_template_xlsx(tpl_path, state.documents_db, excel_io.DOCUMENT_COLS)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=documentos_unsa.xlsx"})

@router.get("/api/documents/template/")
async def documents_template():
    tpl_path = os.path.join(settings.TEMPLATES_DIR, "document_template.xlsx")
    if os.path.exists(tpl_path):
        return FileResponse(tpl_path, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", filename="document_template.xlsx")
    buf = excel_io.export_to_template_xlsx("", [], excel_io.DOCUMENT_COLS)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=document_template.xlsx"})

@router.post("/api/documents/import/")
async def import_documents_excel(file: UploadFile = File(...)):
    content = await file.read()
    rows = excel_io.parse_template_xlsx(content, excel_io.DOCUMENT_COLS)
    imported = 0
    errors = []
    for r in rows:
        try:
            res = DocumentRepo.upsert_by_code(r)
            if res:
                imported += 1
        except Exception as e:
            errors.append(f"{r.get('code', 'Documento')}: {str(e)}")
    pg_docs = DocumentRepo.get_all()
    if pg_docs:
        state.documents_db = pg_docs
    return {"success": True, "imported": imported, "errors": errors, "message": f"Importados {imported} documentos correctamente."}

@router.get("/api/documents/{doc_id}/")
async def get_document_by_id(doc_id: int):
    for d in state.documents_db:
        if d.get("id") == doc_id:
            return d
    raise HTTPException(status_code=404, detail="Documento no encontrado")

@router.post("/api/documents/")
async def create_document(req: Request):
    data = await req.json()
    new_id = len(state.documents_db) + 1
    data["id"] = new_id
    if "code" not in data:
        data["code"] = f"DOC-UNSA-{new_id:03d}"
    if "status" not in data:
        data["status"] = "V"
    try:
        pg_res = DocumentRepo.upsert_by_code(data)
        if pg_res and "id" in pg_res:
            data["id"] = pg_res["id"]
    except Exception as e:
        print("DB document insert warning:", e)
    state.documents_db.append(data)
    return data

@router.api_route("/api/documents/{doc_id}/", methods=["PATCH", "PUT"])
async def update_document(doc_id: int, req: Request):
    data = await req.json()
    try:
        DocumentRepo.update(doc_id, data)
    except Exception as e:
        print("DB document update warning:", e)
    for d in state.documents_db:
        if d.get("id") == doc_id:
            d.update(data)
            return d
    data["id"] = doc_id
    state.documents_db.append(data)
    return data

@router.delete("/api/documents/{doc_id}/")
async def delete_document(doc_id: int):
    state.documents_db = [d for d in state.documents_db if d.get("id") != doc_id]
    return {"success": True}

@router.post("/api/documents/{doc_id}/approve/")
async def approve_document(doc_id: int, request: Request):
    force = False
    try:
        body = await request.json()
        if isinstance(body, dict):
            force = bool(body.get("force", False))
    except Exception:
        pass

    for d in state.documents_db:
        if d.get("id") == doc_id:
            file_path = d.get("file_path") or d.get("file") or ""
            if file_path and not file_path.startswith("/media/") and os.path.isfile(file_path):
                scan = scan_unfilled_placeholders(file_path)
                if not scan.get("clean", True) and not force:
                    raise HTTPException(
                        status_code=422,
                        detail={
                            "rule": "R-023",
                            "message": "El documento contiene placeholders, notas de plantilla o comentarios sin limpiar antes de pasar a Vigente ('V').",
                            "placeholders_found": scan.get("count", 0),
                            "comments_found": scan.get("comment_count", 0),
                            "scan": scan,
                        },
                    )
            d["status"] = "V"
            d["updated_at"] = datetime.now(timezone.utc).isoformat()
            return d
    raise HTTPException(status_code=404, detail="Documento no encontrado")

@router.get("/api/documents/{doc_id}/versions/")
async def get_document_versions(doc_id: int):
    versions = DocumentVersionRepo.list_by_doc(doc_id)
    if versions:
        return versions
    doc = next((d for d in state.documents_db if d.get("id") == doc_id), None)
    if not doc:
        return []
    return [
        {
            "id": 1,
            "document_id": doc_id,
            "version_number": doc.get("version", "1.0"),
            "change_summary": "Versión inicial registrada",
            "created_at": doc.get("updated_at") or "2026-02-01T10:00:00Z",
            "created_by": doc.get("owner") or "DPO / PIMS UNSA",
            "file": doc.get("file") or f"/media/documents/{doc.get('code', 'DOC')}.docx",
        }
    ]

@router.post("/api/documents/{doc_id}/versions/")
async def create_document_version(doc_id: int, request: Request):
    payload = await request.json()
    doc = next((d for d in state.documents_db if d.get("id") == doc_id), None)
    if not doc:
        raise HTTPException(status_code=404, detail="Documento no encontrado")
    record = DocumentVersionRepo.create_version(
        doc_id=doc_id,
        version_number=str(payload.get("version_number") or payload.get("version") or "1.1"),
        change_summary=str(payload.get("change_summary") or "Actualización documental"),
        created_by=str(payload.get("created_by") or "DPO / PIMS UNSA"),
        file_path=str(payload.get("file") or payload.get("file_path") or doc.get("file") or ""),
        sha256_hash=str(payload.get("sha256_hash") or ""),
    )
    doc["version"] = record["version_number"]
    doc["updated_at"] = record["created_at"]
    return record




