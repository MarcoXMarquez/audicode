"""End-to-End Gate G-07 tests for GESTITEL PIMS 39-template endpoints, ops persistence, and UNSA 39/39 seeding."""

import sys
from pathlib import Path

from fastapi.testclient import TestClient

GESTITEL_SERVER = Path(__file__).resolve().parents[1]
if str(GESTITEL_SERVER) not in sys.path:
    sys.path.insert(0, str(GESTITEL_SERVER))

from app.main import app  # noqa: E402
from app.repository.pims_templates_repo import TemplateInstanceRepo  # noqa: E402


client = TestClient(app)


def test_pims_templates_catalog_and_roadmap():
    res = client.get("/api/pims-templates/")
    assert res.status_code == 200
    data = res.json()
    assert len(data.get("templates", data)) == 39

    rm = client.get("/api/pims-roadmap/")
    assert rm.status_code == 200
    assert rm.json()["total_steps"] == 15


def test_documents_limit_removed_and_versions_persisted():
    stats = client.get("/api/documents/stats/")
    assert stats.status_code == 200
    assert stats.json()["document_limit"] is None

    vers = client.get("/api/documents/1/versions/")
    assert vers.status_code == 200
    assert isinstance(vers.json(), list)


def test_unsa_39_instances_seeded_no_fake_vigente():
    instances = TemplateInstanceRepo.list_all()
    assert len(instances) >= 39
    by_status = {}
    for i in instances:
        st = i.get("status", "B")
        by_status[st] = by_status.get(st, 0) + 1
    assert by_status.get("R", 0) >= 9
    assert by_status.get("V", 0) == 0


def test_ops_routes_create_and_audit_checklist_autoseed():
    audit_res = client.post("/api/audits/", json={"name": "Auditoría PIMS Test", "role_profile": "BOTH"})
    assert audit_res.status_code == 200
    audit_body = audit_res.json()
    assert len(audit_body.get("checklist", [])) >= 7

    arco_res = client.post("/api/arcop-requests/", json={"first_name": "Ana", "last_name": "Pérez", "right_type": "Acceso"})
    assert arco_res.status_code == 200
    assert arco_res.json()["code"].startswith("ARCO-")

    inc_res = client.post("/api/incidents/", json={"title": "Prueba brecha PII", "severity": "Alta"})
    assert inc_res.status_code == 200
    assert inc_res.json()["code"].startswith("INC-")
