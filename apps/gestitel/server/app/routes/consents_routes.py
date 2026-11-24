"""PIMS consents CRUD, revocation, history and Excel import/export endpoints."""

import os
from datetime import datetime, timezone
from typing import Optional

from fastapi import APIRouter, File, HTTPException, Query, Request, UploadFile
from fastapi.responses import FileResponse, StreamingResponse

from app.config import settings
from app.core import excel_io
from app.core.state import state
from app.database import connection as db_conn
from app.repository import ConsentRepo

router = APIRouter()


# ==========================================
# CONSENTS (CONSENTIMIENTOS)
# ==========================================

@router.get("/api/consents/stats/")
async def get_consents_stats():
    if db_conn.is_db_available():
        pg = ConsentRepo.get_all()
        if pg:
            state.consents_db = pg
    total = len(state.consents_db)
    active = len([c for c in state.consents_db if c.get("status") in ["otorgado", "Otorgado", "A", "Vigente", "O"]])
    revoked = len([c for c in state.consents_db if c.get("status") in ["revocado", "Revocado", "R"]])
    expired = len([c for c in state.consents_db if c.get("status") in ["expirado", "Expirado", "E"]])
    not_granted = len([c for c in state.consents_db if c.get("status") in ["no otorgado", "No otorgado", "N", "denegado", "Denegado"]])
    return {
        "total": total,
        "active": active,
        "granted": active,
        "revoked": revoked,
        "expired": expired,
        "not_granted": not_granted,
        "by_status": {"otorgado": active, "revocado": revoked, "expirado": expired, "no_otorgado": not_granted}
    }

@router.get("/api/consents/")
async def get_consents(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    search: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    effective_status: Optional[str] = Query(None)
):
    if db_conn.is_db_available():
        pg = ConsentRepo.get_all()
        if pg:
            state.consents_db = pg

    filtered = state.consents_db
    st_filter = status or effective_status
    if st_filter and st_filter not in ["all", "todos", "Todos los estados", ""]:
        st_norm = st_filter.lower()
        if st_norm in ["otorgado", "granted", "o"]:
            filtered = [c for c in filtered if c.get("status") in ["O", "otorgado", "Otorgado", "Vigente"]]
        elif st_norm in ["revocado", "revoked", "r"]:
            filtered = [c for c in filtered if c.get("status") in ["R", "revocado", "Revocado"]]
        elif st_norm in ["expirado", "expired", "e"]:
            filtered = [c for c in filtered if c.get("status") in ["E", "expirado", "Expirado"]]
        elif st_norm in ["no_otorgado", "denegado", "n", "no otorgado"]:
            filtered = [c for c in filtered if c.get("status") in ["N", "no_otorgado", "denegado", "no otorgado"]]

    if search and search.strip():
        s = search.strip().lower()
        filtered = [
            c for c in filtered
            if s in (c.get("data_subject_name") or "").lower()
            or s in (c.get("data_subject_id") or "").lower()
            or s in (c.get("consent_code") or "").lower()
            or s in (c.get("email") or "").lower()
            or s in (c.get("purpose") or "").lower()
        ]

    total = len(filtered)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "count": total,
        "next": f"/api/consents/?page={page+1}" if end < total else None,
        "previous": f"/api/consents/?page={page-1}" if page > 1 else None,
        "results": filtered[start:end]
    }

@router.get("/api/consents/export/")
async def export_consents_excel():
    tpl_path = os.path.join(settings.TEMPLATES_DIR, "consent_template.xlsx")
    buf = excel_io.export_to_template_xlsx(tpl_path, state.consents_db, excel_io.CONSENT_COLS)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=consentimientos_unsa.xlsx"})

@router.get("/api/consents/template/")
async def consents_template():
    tpl_path = os.path.join(settings.TEMPLATES_DIR, "consent_template.xlsx")
    if os.path.exists(tpl_path):
        return FileResponse(tpl_path, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", filename="consent_template.xlsx")
    buf = excel_io.export_to_template_xlsx("", [], excel_io.CONSENT_COLS)
    return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=consent_template.xlsx"})

@router.post("/api/consents/import/")
async def import_consents_excel(file: UploadFile = File(...)):
    content = await file.read()
    rows = excel_io.parse_template_xlsx(content, excel_io.CONSENT_COLS)
    imported = 0
    errors = []
    for r in rows:
        try:
            res = ConsentRepo.upsert_by_code(r)
            if res:
                imported += 1
        except Exception as e:
            errors.append(f"{r.get('consent_code', 'Consentimiento')}: {str(e)}")
    pg_consents = ConsentRepo.get_all()
    if pg_consents:
        state.consents_db = pg_consents
    return {"success": True, "imported": imported, "errors": errors, "message": f"Importados {imported} consentimientos correctamente."}

@router.get("/api/consents/{consent_id}/")
async def get_consent_by_id(consent_id: int):
    if db_conn.is_db_available():
        pg_c = ConsentRepo.get_by_id(consent_id)
        if pg_c:
            return pg_c
    for c in state.consents_db:
        if c.get("id") == consent_id:
            return c
    raise HTTPException(status_code=404, detail="Consentimiento no encontrado")

@router.post("/api/consents/")
async def create_consent(req: Request):
    data = await req.json()
    new_id = len(state.consents_db) + 1
    data["id"] = new_id
    if "status" not in data:
        data["status"] = "otorgado"
    if "created_at" not in data:
        data["created_at"] = datetime.now(timezone.utc).isoformat()
    try:
        pg_res = ConsentRepo.insert(data)
        if pg_res and "id" in pg_res:
            data["id"] = pg_res["id"]
    except Exception as e:
        print("DB insert consent warning:", e)
    state.consents_db.append(data)
    state.save_consents()
    return data

@router.api_route("/api/consents/{consent_id}/", methods=["PATCH", "PUT"])
async def update_consent(consent_id: int, req: Request):
    data = await req.json()
    if db_conn.is_db_available():
        try:
            ConsentRepo.update(consent_id, data)
            pg_c = ConsentRepo.get_by_id(consent_id)
            if pg_c:
                return pg_c
        except Exception as e:
            print("DB update consent warning:", e)
    for c in state.consents_db:
        if c.get("id") == consent_id:
            c.update(data)
            state.save_consents()
            return c
    raise HTTPException(status_code=404, detail="Consentimiento no encontrado")

@router.delete("/api/consents/{consent_id}/")
async def delete_consent(consent_id: int):
    try:
        ConsentRepo.delete(consent_id)
    except Exception as e:
        print("DB delete consent warning:", e)
    state.consents_db = [c for c in state.consents_db if c.get("id") != consent_id]
    state.save_consents()
    return {"success": True}

@router.post("/api/consents/{consent_id}/revoke/")
async def revoke_consent(consent_id: int, req: Request):
    data = await req.json()
    now_iso = datetime.now(timezone.utc).isoformat()
    reason = data.get("reason", "Revocación a solicitud del titular.")
    if db_conn.is_db_available():
        try:
            ConsentRepo.update(consent_id, {
                "status": "R",
                "revoked_at": now_iso,
                "revoked_reason": reason
            })
            pg_c = ConsentRepo.get_by_id(consent_id)
            if pg_c:
                return pg_c
        except Exception as e:
            print("DB revoke consent warning:", e)
    for c in state.consents_db:
        if c.get("id") == consent_id:
            c["status"] = "revocado"
            c["revoked_at"] = now_iso
            c["revocation_reason"] = reason
            state.save_consents()
            return c
    raise HTTPException(status_code=404, detail="Consentimiento no encontrado")

@router.get("/api/consents/{consent_id}/history/")
async def get_consent_history(consent_id: int):
    if db_conn.is_db_available():
        try:
            rows = db_conn.execute_query("""
                SELECT id, status, changed_at as created_at, actor,
                       COALESCE(reason, 'Cambio de estado') as action,
                       COALESCE(note, '') as details
                FROM demo.core_consenthistory
                WHERE consent_id = %s
                ORDER BY changed_at DESC;
            """, (consent_id,))
            if rows:
                return rows
        except Exception as e:
            print("History query error:", e)
    return [
        {
            "id": 1,
            "created_at": "2026-03-15T08:30:00Z",
            "action": "Consentimiento registrado",
            "actor": "Valeria Quispe (Titular)",
            "details": "Firma digital web registrada con hash SHA-256."
        }
    ]



