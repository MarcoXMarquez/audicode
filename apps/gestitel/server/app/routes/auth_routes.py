"""Authentication, business info, and user profile endpoints."""

from fastapi import APIRouter, Request

from app.core.state import state

router = APIRouter()


# AUTH & PROFILE ENDPOINTS
# ==========================================

@router.get("/business/info/")
async def business_info():
    return {
        "name": "UNSA",
        "company_name": "UNSA",
        "tenant": "unsa",
        "country": "PE",
        "currency": "PEN",
        "logo": "/media/logos/unsa.png",
        "is_active": True
    }

@router.post("/business/login/")
async def login(req: Request):
    return {
        "access": "mock_access_token_unsa_gestitel",
        "refresh": "mock_refresh_token_unsa_gestitel",
        "user": state.current_user_profile
    }

@router.post("/business/token/refresh/")
async def token_refresh(req: Request):
    return {"access": "mock_access_token_unsa_gestitel_refreshed"}

@router.post("/business/logout/")
async def logout():
    return {"success": True}

@router.get("/business/profile/")
async def get_business_profile():
    return state.current_user_profile

@router.api_route("/business/profile/", methods=["PATCH", "PUT"])
async def update_business_profile(req: Request):
    data = await req.json()
    if "first_name" in data:
        state.current_user_profile["first_name"] = data["first_name"]
    if "last_name" in data:
        state.current_user_profile["last_name"] = data["last_name"]
    if "email" in data:
        state.current_user_profile["email"] = data["email"]
    state.current_user_profile["name"] = f"{state.current_user_profile.get('first_name', '')} {state.current_user_profile.get('last_name', '')}".strip() or state.current_user_profile["username"]
    return state.current_user_profile

@router.post("/business/change-password/")
async def change_password(req: Request):
    return {"success": True, "message": "Contraseña actualizada exitosamente."}

@router.api_route("/business/system-settings/", methods=["GET", "PATCH", "PUT"])
async def system_settings(req: Request):
    return {"success": True, "settings": {}}

