"""FastAPI HTTP contract and domain router integrity tests for GESTITEL."""
import copy
import io
import sys
from pathlib import Path

import openpyxl
import pytest
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient

SERVER_DIR = Path(__file__).resolve().parent.parent
if str(SERVER_DIR) not in sys.path:
    sys.path.insert(0, str(SERVER_DIR))

from app.config import settings
from app.core.excel_io import ASSET_COLS, CONSENT_COLS, DOCUMENT_COLS, PROCESS_COLS
from app.core.state import state
from app.main import app


def _iter_api_routes(routes):
    for r in routes:
        if isinstance(r, APIRoute):
            yield r
        elif hasattr(r, "original_router"):
            yield from _iter_api_routes(r.original_router.routes)


@pytest.fixture()
def client(tmp_path, monkeypatch):
    """TestClient isolated from disk persistence mutations on consents.json."""
    snapshot = copy.deepcopy(state.consents_db)
    monkeypatch.setattr(settings, "CONSENTS_FILE", str(tmp_path / "consents.json"))
    with TestClient(app) as tc:
        yield tc
    state.consents_db = snapshot


def test_no_duplicate_routes():
    pairs = [(r.path, tuple(sorted(r.methods or []))) for r in _iter_api_routes(app.routes)]
    assert len(pairs) >= 137, f"Expected at least 137 mounted routes, got {len(pairs)}"
    assert len(pairs) == len(set(pairs)), "Duplicate (path, methods) routes detected"


def test_spa_root_and_media_document(client):
    root = client.get("/")
    assert root.status_code == 200
    assert "index-CGN-Qghz.js" in root.text

    doc = client.get("/media/documents/POL-SGSI-UNSA-001.docx")
    assert doc.status_code == 200
    assert doc.content[:2] == b"PK"


@pytest.mark.parametrize(
    "endpoint",
    [
        "/api/consents/",
        "/api/consents/stats/",
        "/api/dashboard/",
        "/api/evaluation-matrices/",
        "/api/appraisal-ranges/",
        "/api/assets/",
        "/api/assets/stats/",
        "/api/processes/",
        "/api/processes/stats/",
        "/api/documents/",
        "/api/documents/stats/",
        "/api/audits/",
        "/api/audits/stats/",
        "/api/incidents/",
        "/api/incidents/stats/",
        "/api/arcop-requests/",
        "/api/arcop-requests/stats/",
        "/api/risk-periods/",
        "/api/risk-evaluations/",
        "/api/trainings/",
        "/api/system-catalogs/",
        "/api/gap-matrix/dashboard/",
    ],
)
def test_domain_read_endpoints_ok(client, endpoint):
    res = client.get(endpoint)
    assert res.status_code == 200, f"{endpoint} returned {res.status_code}: {res.text}"
    payload = res.json()
    assert isinstance(payload, (dict, list))


@pytest.mark.parametrize(
    ("endpoint", "expected_cols"),
    [
        ("/api/documents/template/", DOCUMENT_COLS),
        ("/api/processes/template/", PROCESS_COLS),
        ("/api/assets/template/", ASSET_COLS),
        ("/api/consents/template/", CONSENT_COLS),
        ("/api/documents/export/", DOCUMENT_COLS),
        ("/api/processes/export/", PROCESS_COLS),
        ("/api/assets/export/", ASSET_COLS),
        ("/api/consents/export/", CONSENT_COLS),
    ],
)
def test_excel_templates_and_exports(client, endpoint, expected_cols):
    res = client.get(endpoint)
    assert res.status_code == 200, f"{endpoint} returned {res.status_code}"
    wb = openpyxl.load_workbook(io.BytesIO(res.content))
    assert "Plantilla" in wb.sheetnames
    ws = wb["Plantilla"]
    headers = [ws.cell(1, c).value for c in range(1, len(expected_cols) + 1)]
    assert headers == expected_cols


def test_consent_crud_and_revoke_roundtrip(client):
    create_res = client.post(
        "/api/consents/",
        json={
            "consent_code": "CONS-TEST-CI-001",
            "data_subject_id": "99999999",
            "data_subject_name": "Titular Prueba Contrato",
            "purpose": "Prueba automatizada de contrato",
            "status": "otorgado",
        },
    )
    assert create_res.status_code == 200
    created = create_res.json()
    consent_id = created["id"]

    get_res = client.get(f"/api/consents/{consent_id}/")
    assert get_res.status_code == 200
    assert get_res.json()["consent_code"] == "CONS-TEST-CI-001"

    patch_res = client.patch(
        f"/api/consents/{consent_id}/",
        json={"purpose": "Finalidad actualizada por test"},
    )
    assert patch_res.status_code == 200
    assert patch_res.json()["purpose"] == "Finalidad actualizada por test"

    revoke_res = client.post(
        f"/api/consents/{consent_id}/revoke/",
        json={"reason": "Solicitud del titular en test"},
    )
    assert revoke_res.status_code == 200
    assert revoke_res.json()["status"] in ("revocado", "R")

    hist_res = client.get(f"/api/consents/{consent_id}/history/")
    assert hist_res.status_code == 200
    assert isinstance(hist_res.json(), list)

    del_res = client.delete(f"/api/consents/{consent_id}/")
    assert del_res.status_code == 200
    assert client.get(f"/api/consents/{consent_id}/").status_code == 404
