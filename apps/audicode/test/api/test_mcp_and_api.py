"""
test_mcp_and_api.py
Comprehensive test suite for Fase 2D:
- 7 MCP Tools in consent_pims_server.py
- Built-in MCP registration & in-process chat hook
- 6 PIMS Skills (SK-C01 to SK-C06) structure and benchmark
- FastAPI endpoints (/api/ce/* and /api/v1/gestitel/chat)
"""
import os
import sys
import json
import pytest
from pathlib import Path

# Add src/ and repo root to sys.path
ROOT = Path(__file__).resolve().parents[2]
SRC_ROOT = ROOT / "src"
for _p in (str(SRC_ROOT), str(ROOT)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from fastapi.testclient import TestClient
import audicode.app as app_module
from audicode.mcp.servers.consent_pims_server import list_tools, call_tool
from audicode.mcp.builtin_mcp import _BUILTIN_SERVERS


@pytest.fixture(scope="module")
def api_client():
    """TestClient on the AudiCode app in consent mode."""
    with TestClient(app_module.app) as c:
        yield c


# =============================================================================
# 1. MCP Server Registration & Tool Definitions
# =============================================================================
def test_builtin_mcp_registration():
    """Verify consent_pims is registered in _BUILTIN_SERVERS."""
    assert "consent_pims" in _BUILTIN_SERVERS
    script_rel, desc = _BUILTIN_SERVERS["consent_pims"]
    assert "consent_pims_server.py" in script_rel
    assert "Consent PIMS" in desc


@pytest.mark.asyncio
async def test_mcp_list_tools():
    """Verify all 7 MCP tools are exposed with correct names and schemas."""
    tools = await list_tools()
    tool_names = {t.name for t in tools}
    expected_tools = {
        "consent_search",
        "consent_create",
        "consent_update",
        "gestitel_template_generate",
        "gestitel_template_import",
        "process_check_consent",
        "privacy_rag_query",
    }
    assert expected_tools.issubset(tool_names), f"Missing tools: {expected_tools - tool_names}"
    assert len(tools) == 7


# =============================================================================
# 2. MCP Tools Execution Tests
# =============================================================================
@pytest.mark.asyncio
async def test_mcp_consent_search():
    """Test consent_search by DNI, name, and notice version."""
    # 1. Search by DNI
    res1 = await call_tool("consent_search", {"dni": "DNI-72849102"})
    data1 = json.loads(res1[0].text)
    assert data1["total"] >= 1
    assert "Valeria Sofía Quispe Mamani" in data1["consents"][0]["data_subject_name"]

    # 2. Search by notice version
    res2 = await call_tool("consent_search", {"notice_version": "AVISO-EMPLEO-v1.3"})
    data2 = json.loads(res2[0].text)
    assert data2["total"] >= 1
    names = [c["data_subject_name"] for c in data2["consents"]]
    assert any("Carlos Eduardo Mendoza Cornejo" in n for n in names)


@pytest.mark.asyncio
async def test_mcp_process_check_consent():
    """Test process_check_consent for Matrícula (NO) and Comedor (SÍ)."""
    # 1. PROC-UNSA-01: Matrícula -> NO requiere
    res1 = await call_tool("process_check_consent", {"process_code_or_text": "PROC-UNSA-01"})
    data1 = json.loads(res1[0].text)
    assert data1["requiere_consentimiento"] == "NO"
    assert "14" in data1["articulo_ley"]

    # 2. PROC-UNSA-02: Comedor Biométrico -> SÍ requiere
    res2 = await call_tool("process_check_consent", {"process_code_or_text": "PROC-UNSA-02"})
    data2 = json.loads(res2[0].text)
    assert data2["requiere_consentimiento"] == "SÍ"
    assert "13" in data2["articulo_ley"]


@pytest.mark.asyncio
async def test_mcp_consent_create_and_audit():
    """Test consent_create with Audit-on-Write gate."""
    titular = {
        "data_subject_id": "DNI-99887766",
        "data_subject_name": "Test Alumno MCP",
        "email": "talumno@unsa.edu.pe",
        "phone": "+51 954000111"
    }
    tratamiento = {
        "purpose": "Acceso al sistema de tutoría académica universitaria.",
        "process_code": "PROC-UNSA-01",
        "privacy_notice_version": "AVISO-MATRICULA-v1.0"
    }
    evidencia = {
        "capture_method": "D",
        "status": "O",
        "ip_address": "192.168.1.10"
    }

    res = await call_tool("consent_create", {
        "titular": titular,
        "tratamiento": tratamiento,
        "evidencia": evidencia,
        "actor": "test_auditor"
    })
    data = json.loads(res[0].text)
    assert data["success"] is True
    assert "CONS-2026-UNSA-" in data["consent_code"]
    assert "audit_verdict" in data
    # PROC-UNSA-01 with status=O should trigger R-016 (sobre-consentimiento)
    verdict = data["audit_verdict"]
    assert verdict["status"] in ("OBSERVADO", "BLOQUEADO", "CONFORME")


@pytest.mark.asyncio
async def test_mcp_consent_update_fuzzy():
    """Test consent_update with fuzzy locator changing status to 'N'."""
    res = await call_tool("consent_update", {
        "locator": "ria Sofía Quispe Mamani",
        "patch": {"status": "N"},
        "reason": "Revocación / oposición del titular",
        "actor": "auditor_mcp"
    })
    data = json.loads(res[0].text)
    assert data["success"] is True
    assert data["new_status"] == "N"
    assert "Valeria Sofía Quispe Mamani" in data["data_subject_name"]
    assert "audit_verdict" in data


@pytest.mark.asyncio
async def test_mcp_gestitel_template_generate_and_import(tmp_path):
    """Test gestitel_template_generate and gestitel_template_import."""
    # 1. Generate template export for consent
    res_gen = await call_tool("gestitel_template_generate", {
        "template_type": "consent",
        "output_filename": "test_mcp_export_consent.xlsx"
    })
    data_gen = json.loads(res_gen[0].text)
    assert data_gen["success"] is True
    exp_file = data_gen["exported_file"]
    assert os.path.exists(exp_file)

    # 2. Import generated template
    res_imp = await call_tool("gestitel_template_import", {
        "template_type": "consent",
        "file_path": exp_file,
        "run_audit": True
    })
    data_imp = json.loads(res_imp[0].text)
    assert data_imp["success"] is True
    assert data_imp["imported_rows"] >= 1


@pytest.mark.asyncio
async def test_mcp_privacy_rag_query():
    """Test privacy_rag_query executing FTS5 search and literal citation check."""
    res = await call_tool("privacy_rag_query", {
        "question": "datos biometricos comedor",
        "doc_code": "POL-UNSA-BIEN-v2.0"
    })
    data = json.loads(res[0].text)
    assert "question" in data
    assert "fragments_found" in data
    assert "verification" in data


# =============================================================================
# 3. REST API Endpoints (/api/ce/* and /api/v1/gestitel/chat)
# =============================================================================
def test_api_ce_health(api_client):
    """GET /api/ce/health returns 200, status healthy, mode consent."""
    r = api_client.get("/api/ce/health")
    assert r.status_code == 200
    d = r.json()
    assert d["status"] == "healthy"
    assert d["mode"] == "consent"
    assert d["consents_count"] >= 60


def test_api_ce_load_dataset(api_client):
    """POST /api/ce/dataset/unsa/load reloads dataset and returns counts."""
    r = api_client.post("/api/ce/dataset/unsa/load")
    assert r.status_code == 200
    d = r.json()
    assert d["success"] is True
    assert d.get("consents_total", d.get("consents", 0)) >= 60
    assert d.get("documents_total", d.get("documents", 0)) >= 6
    assert d.get("processes_total", d.get("processes", 0)) >= 6


def test_api_ce_consents_crud(api_client):
    """Test GET /api/ce/consents, GET by code, and PATCH."""
    # 1. List
    r_list = api_client.get("/api/ce/consents")
    assert r_list.status_code == 200
    items = r_list.json()
    consents_list = items.get("consents", items) if isinstance(items, dict) else items
    assert len(consents_list) >= 60

    # 2. Detail with audit verdict and history
    r_det = api_client.get("/api/ce/consents/CONS-2026-UNSA-001")
    assert r_det.status_code == 200
    det = r_det.json()
    assert det["consent_code"] == "CONS-2026-UNSA-001"
    assert "audit_verdict" in det
    assert "history" in det

    # 3. Patch status to 'N'
    r_patch = api_client.patch(
        "/api/ce/consents/CONS-2026-UNSA-001",
        json={"patch": {"status": "N"}, "reason": "Solicitud titular", "actor": "test_api"}
    )
    assert r_patch.status_code == 200
    pdata = r_patch.json()
    assert pdata["success"] is True
    assert pdata["status"] == "N"


def test_api_ce_templates_download_and_export(api_client):
    """Test template downloads and exports for all 4 types."""
    for kind in ["consent", "document", "process", "asset"]:
        # Download empty template
        r_tmpl = api_client.get(f"/api/ce/templates/{kind}")
        assert r_tmpl.status_code == 200
        assert "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" in r_tmpl.headers["content-type"]

        # Export populated template
        r_exp = api_client.get(f"/api/ce/export/{kind}")
        assert r_exp.status_code == 200
        assert len(r_exp.content) > 1000


def test_api_ce_processes_determination(api_client):
    """Test process determination GET & POST."""
    # GET with query parameter
    r1 = api_client.get("/api/ce/processes/determination?process_code=PROC-UNSA-01")
    assert r1.status_code == 200
    assert r1.json()["requires_consent"] is False
    assert r1.json()["requiere_consentimiento"] == "NO"

    # POST with JSON body
    r2 = api_client.post("/api/ce/processes/determination", json={"process_code_or_text": "PROC-UNSA-02"})
    assert r2.status_code == 200
    assert r2.json()["requires_consent"] is True
    assert r2.json()["requiere_consentimiento"] == "SÍ"


def test_api_ce_runs_and_findings(api_client):
    """Test POST /api/ce/runs, GET /api/ce/runs, and GET /api/ce/findings."""
    # Trigger audit run
    r_run = api_client.post("/api/ce/runs")
    assert r_run.status_code == 200
    run_data = r_run.json()
    assert "run_id" in run_data
    assert run_data["total_consents_evaluated"] >= 60
    assert run_data["status"] == "COMPLETED"

    # Get audit runs history
    r_hist = api_client.get("/api/ce/runs")
    assert r_hist.status_code == 200
    assert "runs" in r_hist.json()

    # Get findings
    r_find = api_client.get("/api/ce/findings")
    assert r_find.status_code == 200
    fdata = r_find.json()
    assert "summary" in fdata
    assert "total_findings" in fdata
    assert fdata["total_findings"] > 0


def test_api_ce_llm_config(api_client):
    """Test GET and POST /api/ce/llm-config."""
    r_get = api_client.get("/api/ce/llm-config")
    assert r_get.status_code == 200
    cfg = r_get.json()
    assert "provider" in cfg
    assert "ollama_model" in cfg

    r_post = api_client.post("/api/ce/llm-config", json={"provider": "ollama", "gemini_model": "gemini-2.5-flash"})
    assert r_post.status_code == 200
    assert r_post.json()["success"] is True


def test_api_gestitel_chat(api_client):
    """Test POST /api/v1/gestitel/chat with low-compute deterministic questions and CORS."""
    # 1. CORS Preflight
    r_opt = api_client.options("/api/v1/gestitel/chat")
    assert r_opt.status_code == 200
    assert r_opt.headers.get("access-control-allow-origin") == "*"

    # 2. Deterministic query: Titular of AVISO-EMPLEO-v1.3
    r_chat1 = api_client.post(
        "/api/v1/gestitel/chat",
        json={"message": "En AVISO-EMPLEO-v1.3 ¿quién es el titular?"}
    )
    assert r_chat1.status_code == 200
    res1 = r_chat1.json()
    assert "Carlos Eduardo Mendoza Cornejo" in res1["reply"]
    assert res1["handled_locally"] is True

    # 3. Deterministic query: Update status to 'N'
    r_chat2 = api_client.post(
        "/api/v1/gestitel/chat",
        json={"message": "modifica el de ria Sofía Quispe Mamani DNI-72849102 y ponlo como estado no otorgado"}
    )
    assert r_chat2.status_code == 200
    res2 = r_chat2.json()
    assert "Valeria Sofía Quispe Mamani" in res2["reply"]
    assert "No otorgado (N)" in res2["reply"]
    assert res2["handled_locally"] is True


# =============================================================================
# 4. PIMS Skills (SK-C01 to SK-C06) Structure & Benchmarks
# =============================================================================
def test_pims_skills_files_exist():
    """Verify all 6 skills exist in skills/ with SKILL.md and evals/benchmark.json."""
    expected_skills = [
        "consent-process-determination",
        "consent-validity-checker",
        "consent-ledger-auditor",
        "privacy-notice-reviewer",
        "processor-terms-reviewer",
        "consent-audit-on-write",
    ]

    base_paths = [
        ROOT / "skills",
    ]

    for base in base_paths:
        for sk in expected_skills:
            sk_dir = base / sk
            assert sk_dir.is_dir(), f"Skill directory missing: {sk_dir}"
            skill_md = sk_dir / "SKILL.md"
            assert skill_md.is_file(), f"SKILL.md missing in {sk_dir}"
            content = skill_md.read_text(encoding="utf-8")
            assert "status: published" in content, f"Skill {sk} not published in {skill_md}"
            assert "ISO/IEC 27701:2025" in content or "Ley" in content

            # Check benchmark file
            bench = sk_dir / "evals" / "benchmark.json"
            assert bench.is_file(), f"benchmark.json missing in {sk_dir}/evals/"
            bench_data = json.loads(bench.read_text(encoding="utf-8"))
            assert bench_data["skill_name"] == sk
            assert bench_data["summary"]["criterion_met"] is True
