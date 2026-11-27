"""Hard Gates G-01..G-06, 13 MCP tools, /api/ce/pims-templates/*, and LibreOffice .xlsx verification."""

import hashlib
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

import openpyxl
import pytest

MONOREPO_ROOT = Path(__file__).resolve().parents[4]
TEMPLATES_ROOT = MONOREPO_ROOT / "docs" / "templates" / "iso-27701-2025"
LO_PROFILE_URI = "file:///C:/Users/marco/.gemini/antigravity-cli/brain/ef4f4ce8-53ca-4a5d-a281-41466b465d93/scratch/lo_headless_profile"


def _find_soffice() -> str | None:
    found = shutil.which("soffice")
    if found:
        return found
    win_default = r"C:\Program Files\LibreOffice\program\soffice.exe"
    return win_default if os.path.isfile(win_default) else None


def test_g01_manifest_39_templates_and_excel_specs():
    manifest = json.loads((TEMPLATES_ROOT / "template_manifest.json").read_text(encoding="utf-8"))
    templates = manifest["templates"]
    assert len(templates) == 39

    xlsx_specs = {}
    for t in templates:
        src = TEMPLATES_ROOT / t["source_office_path"]
        assert src.is_file(), f"Missing template file: {src}"
        actual_sha = hashlib.sha256(src.read_bytes()).hexdigest()
        assert actual_sha == t["master_sha256"], f"SHA mismatch for {t['slug']}"
        if t["file_format"] == "xlsx":
            xlsx_specs[int(t["id"])] = t["excel_spec"]

    assert set(xlsx_specs.keys()) == {15, 16, 28, 32, 33, 38}
    for tid in (15, 28, 32, 33, 38):
        assert xlsx_specs[tid]["header_row"] == 3
        assert xlsx_specs[tid]["first_data_row"] == 4
    assert xlsx_specs[16]["header_row"] == 4
    assert xlsx_specs[16]["first_data_row"] == 5


def test_g02_rules_r001_to_r026_under_5ms_zero_tokens():
    from audicode.features.consent_engine.rules import run_all_consent_rules, run_cross_template_rules
    from audicode.features.consent_engine.rules_catalog import RULES_PIMS_CATALOG

    assert len(RULES_PIMS_CATALOG) == 26
    for i in range(1, 27):
        assert f"R-{i:03d}" in RULES_PIMS_CATALOG

    consent = {
        "consent_code": "CONS-TEST-001",
        "purpose": "Gestión académica",
        "status": "O",
        "granted_at": "2026-01-10T10:00:00Z",
        "expires_at": "2027-01-10T10:00:00Z",
        "evidence_hash": "a" * 64,
        "privacy_notice_version": "POL-UNSA-BIEN-v2.0",
    }
    cross_ctx = {
        "notice_text": "Autorizo de manera incondicional el tratamiento.",
        "has_cross_border_transfer": True,
        "destination_country": "",
        "has_sensitive_data": True,
        "dpia_code": "",
        "is_pii_breach": True,
        "anpd_notified_48h": False,
        "doc_status": "V",
        "placeholder_count": 2,
        "comment_count": 1,
        "org_pims_role": "CONTROLLER",
        "soa_role": "PROCESSOR",
        "missing_mandatory_docs": ["POL-PIMS"],
        "arcop_elapsed_business_days": 25,
        "arcop_sla_days": 20,
        "arcop_resolved": False,
    }

    t0 = time.perf_counter()
    f1 = run_all_consent_rules(consent, known_documents=["POL-UNSA-BIEN-v2.0"])
    f2 = run_cross_template_rules(cross_ctx)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert elapsed_ms < 5.0, f"Deterministic rules took {elapsed_ms:.2f}ms (>= 5ms)"
    rule_ids = {f.rule_id for f in f2}
    assert rule_ids == {"R-019", "R-020", "R-021", "R-022", "R-023", "R-024", "R-025", "R-026"}


def test_g03_excel_sync_preserves_formulas_and_libreoffice_recalc(tmp_path):
    from audicode.features.consent_engine.pims_engine import (
        export_pims_xlsx,
        import_pims_xlsx,
        inspect_workbook_formulas,
        load_manifest,
    )

    manifest = load_manifest(TEMPLATES_ROOT)
    xlsx_templates = [t for t in manifest["templates"] if t["file_format"] == "xlsx"]
    assert len(xlsx_templates) == 6

    soffice = _find_soffice()
    formula_errors = ("#REF!", "#NAME?", "#VALUE!", "#DIV/0!", "#N/A", "Err:")

    for t in xlsx_templates:
        slug = t["slug"]
        src_bytes = (TEMPLATES_ROOT / t["source_office_path"]).read_bytes()
        src_formulas = inspect_workbook_formulas(src_bytes)

        exported = export_pims_xlsx(slug, rows=[["UNSA-TEST-01", "Registro de prueba PIMS", "Activo"]], strip_template_notes=True)
        assert exported["formula_count"] >= src_formulas["formula_count"]

        imported = import_pims_xlsx(slug, exported["xlsx_bytes"])
        assert imported["rows_count"] >= 1

        if soffice:
            in_file = tmp_path / f"{slug}.xlsx"
            out_dir = tmp_path / "lo_out"
            out_dir.mkdir(exist_ok=True)
            in_file.write_bytes(exported["xlsx_bytes"])
            proc = subprocess.run(
                [
                    soffice,
                    "--headless",
                    f"-env:UserInstallation={LO_PROFILE_URI}",
                    "--convert-to",
                    "xlsx",
                    "--outdir",
                    str(out_dir),
                    str(in_file),
                ],
                capture_output=True,
                text=True,
                timeout=60,
            )
            assert proc.returncode == 0, f"LibreOffice failed for {slug}: {proc.stderr}"
            recalc_file = out_dir / in_file.name
            wb = openpyxl.load_workbook(recalc_file, data_only=True)
            for ws in wb.worksheets:
                for row in ws.iter_rows(values_only=True):
                    for val in row:
                        if isinstance(val, str):
                            for err in formula_errors:
                                assert not val.startswith(err), f"Formula error {err} in {slug} ({ws.title}): {val}"
            wb.close()


def test_g04_r023_recall_and_strip_template_notes(tmp_path):
    from audicode.features.consent_engine.pims_engine import (
        DEFAULT_UNSA_PROFILE,
        PimsTemplateEngine,
        scan_unfilled_placeholders,
    )

    engine = PimsTemplateEngine(instances_root=tmp_path)
    dirty = engine.instantiate(
        template_slug="tpl-blank-pims",
        org_profile=DEFAULT_UNSA_PROFILE,
        instance_code="TEST-DIRTY-01",
        status="B",
        strip_template_notes=False,
    )
    scan_dirty = scan_unfilled_placeholders(dirty["office_file_path"])
    assert scan_dirty["clean"] is False
    assert scan_dirty["count"] > 0

    clean_res = engine.instantiate(
        template_slug="2",
        org_profile=DEFAULT_UNSA_PROFILE,
        instance_code="TEST-CLEAN-01",
        status="V",
        strip_template_notes=True,
    )
    scan_clean = scan_unfilled_placeholders(clean_res["office_file_path"])
    assert scan_clean["comment_count"] == 0


def test_g05_three_namespace_rag_isolation(tmp_path):
    from audicode.features.consent_engine.backends import LocalSQLiteBackend
    from audicode.features.consent_engine.verifier import (
        RAG_NAMESPACE_NORMATIVA,
        verificar_afirmacion,
    )

    db = LocalSQLiteBackend(db_path=str(tmp_path / "rag_iso.db"))
    counts = db.seed_pims_rag_namespaces(str(TEMPLATES_ROOT), str(MONOREPO_ROOT / "docs" / "pims-unsa"))
    assert counts["ns:normativa_plantillas"] == 39

    norm_hits = db.search_rag_namespace("Política PIMS", namespace="ns:normativa_plantillas")
    evid_hits = db.search_rag_namespace("Política PIMS", namespace="ns:evidencia_institucional")
    assert len(norm_hits) >= 1
    assert len(evid_hits) == 0

    ver = verificar_afirmacion(
        afirmacion="La organización implementa controles de privacidad.",
        cita="Política del PIMS",
        doc_code="tpl-pims-policy",
        docs_catalog={"tpl-pims-policy": "Política del PIMS"},
        rag_namespace=RAG_NAMESPACE_NORMATIVA,
        is_blank_template=True,
    )
    assert ver["es_valida"] is False
    assert ver["resultado"] == "Sin evidencia"


def test_g06_document_auditor_v2_blocks_illicit_unsa_fixtures():
    from audicode.features.consent_engine.document_auditor import audit_document_bytes

    fut_2020 = (
        "UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA - FUT 2020. "
        "Autorizo de manera libre, previa, expresa, inequívoca e incondicional el tratamiento de mis datos personales."
    ).encode("utf-8")
    pol_2021 = (
        "POLÍTICA DE PRIVACIDAD 2021. Por el solo uso de este portal web se entenderá otorgado su consentimiento "
        "para cualquier otra finalidad comercial."
    ).encode("utf-8")
    dpa_incompleto = (
        "CONTRATO DE ENCARGO DE TRATAMIENTO (DPA). El encargado tratará los datos según instrucciones del responsable."
    ).encode("utf-8")

    res_fut = audit_document_bytes(fut_2020, "fut_2020.txt", doc_type="notice")
    res_pol = audit_document_bytes(pol_2021, "politica_2021.txt", doc_type="notice")
    res_dpa = audit_document_bytes(dpa_incompleto, "dpa_incompleto.txt", doc_type="dpa")

    assert res_fut["verdict"] == "BLOQUEADO"
    assert res_pol["verdict"] == "BLOQUEADO"
    assert res_dpa["verdict"] in ("BLOQUEADO", "OBSERVADO")


@pytest.mark.asyncio
async def test_mcp_server_13_tools_and_ce_routes(client):
    from audicode.mcp.servers.consent_pims_server import call_tool, list_tools

    tools = await list_tools()
    assert len(tools) == 13
    names = {t.name for t in tools}
    assert {
        "pims_template_catalog",
        "pims_template_instantiate",
        "pims_template_audit",
        "pims_template_remediate",
        "pims_excel_sync",
        "pims_soa_generate",
    }.issubset(names)

    cat_res = await call_tool("pims_template_catalog", {"file_type": "xlsx"})
    cat_data = json.loads(cat_res[0].text)
    assert cat_data["total"] == 6

    r = client.get("/api/ce/pims-templates")
    assert r.status_code == 200
    assert r.json()["total"] == 39

    r_ready = client.get("/api/ce/pims-templates/readiness")
    assert r_ready.status_code == 200
    assert r_ready.json()["mcp_tools"] == 13
    assert r_ready.json()["rules_active"] == 26
