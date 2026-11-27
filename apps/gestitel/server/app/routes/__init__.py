"""Domain routers package for the GESTITEL FastAPI application."""

from .auth_routes import router as auth_routes_router
from .ai_chat_routes import router as ai_chat_routes_router
from .dashboard_routes import router as dashboard_routes_router
from .methodology_routes import router as methodology_routes_router
from .assets_routes import router as assets_routes_router
from .processes_routes import router as processes_routes_router
from .documents_routes import router as documents_routes_router
from .gap_annex_routes import router as gap_annex_routes_router
from .consents_routes import router as consents_routes_router
from .audits_routes import router as audits_routes_router
from .incidents_routes import router as incidents_routes_router
from .arcop_routes import router as arcop_routes_router
from .risks_routes import router as risks_routes_router
from .trainings_routes import router as trainings_routes_router
from .catalogs_routes import router as catalogs_routes_router
from .pims_templates_routes import router as pims_templates_routes_router

ALL_ROUTERS = [
    auth_routes_router,
    ai_chat_routes_router,
    dashboard_routes_router,
    methodology_routes_router,
    assets_routes_router,
    processes_routes_router,
    documents_routes_router,
    gap_annex_routes_router,
    consents_routes_router,
    audits_routes_router,
    incidents_routes_router,
    arcop_routes_router,
    risks_routes_router,
    trainings_routes_router,
    catalogs_routes_router,
    pims_templates_routes_router,
]

__all__ = [
    "ALL_ROUTERS",
    "auth_routes_router",
    "ai_chat_routes_router",
    "dashboard_routes_router",
    "methodology_routes_router",
    "assets_routes_router",
    "processes_routes_router",
    "documents_routes_router",
    "gap_annex_routes_router",
    "consents_routes_router",
    "audits_routes_router",
    "incidents_routes_router",
    "arcop_routes_router",
    "risks_routes_router",
    "trainings_routes_router",
    "catalogs_routes_router",
]
