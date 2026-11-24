#!/usr/bin/env python3
"""Template integrity tests and live verification helpers for GESTITEL Fase 2A."""
import io
import os
import sys
from pathlib import Path

import openpyxl
import requests

SERVER_DIR = Path(__file__).resolve().parent.parent
if str(SERVER_DIR) not in sys.path:
    sys.path.insert(0, str(SERVER_DIR))

from app.core.excel_io import ASSET_COLS, CONSENT_COLS, DOCUMENT_COLS, PROCESS_COLS

BASE_URL = "http://localhost:8000"


def test_official_templates_exist_and_headers_match():
    """Verify the 4 bundled official Excel templates match the expected Plantilla columns."""
    templates_dir = SERVER_DIR / "resource" / "template"
    expected_map = {
        "document_template.xlsx": DOCUMENT_COLS,
        "process_template.xlsx": PROCESS_COLS,
        "asset_template.xlsx": ASSET_COLS,
        "consent_template.xlsx": CONSENT_COLS,
    }
    for filename, expected_cols in expected_map.items():
        path = templates_dir / filename
        assert path.is_file(), f"Missing official template: {path}"
        wb = openpyxl.load_workbook(path)
        assert "Plantilla" in wb.sheetnames, f"'Plantilla' sheet missing in {filename}"
        ws = wb["Plantilla"]
        headers = [ws.cell(1, c).value for c in range(1, len(expected_cols) + 1)]
        assert headers == expected_cols, f"Headers mismatch in {filename}: {headers} != {expected_cols}"


def _check_template_download(endpoint: str, expected_cols: list, filename: str):
    url = f"{BASE_URL}{endpoint}"
    r = requests.get(url)
    assert r.status_code == 200, f"Failed GET {url}: status {r.status_code}"
    wb = openpyxl.load_workbook(io.BytesIO(r.content))
    assert "Plantilla" in wb.sheetnames, f"'Plantilla' sheet missing in {filename}"
    ws = wb["Plantilla"]
    headers = [ws.cell(1, c).value for c in range(1, len(expected_cols) + 1)]
    assert headers == expected_cols, f"Headers mismatch in {filename}: expected {expected_cols}, got {headers}"
    print(f"✔ Template {filename} passed: {len(expected_cols)} columns verified.")


def _check_export_and_reimport(export_url: str, import_url: str, expected_cols: list, name: str):
    r_exp = requests.get(f"{BASE_URL}{export_url}")
    assert r_exp.status_code == 200, f"Export failed for {name}"
    wb = openpyxl.load_workbook(io.BytesIO(r_exp.content))
    assert "Plantilla" in wb.sheetnames
    ws = wb["Plantilla"]
    headers = [ws.cell(1, c).value for c in range(1, len(expected_cols) + 1)]
    assert headers == expected_cols, f"Export headers mismatch in {name}"
    print(f"✔ Export {name} passed: {ws.max_row - 1} rows exported.")

    files = {"file": (f"{name}.xlsx", r_exp.content, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")}
    r_imp = requests.post(f"{BASE_URL}{import_url}", files=files)
    assert r_imp.status_code == 200, f"Import failed for {name}: {r_imp.text}"
    data = r_imp.json()
    assert data.get("success") is True, f"Import success false: {data}"
    assert data.get("imported", 0) > 0, f"No rows imported for {name}: {data}"
    print(f"✔ Re-import {name} passed: {data.get('imported')} rows processed.")


def _check_stats():
    r = requests.get(f"{BASE_URL}/api/consents/stats/")
    assert r.status_code == 200
    stats = r.json()
    assert stats["active"] > 0, f"Active consents count should be > 0, got {stats}"
    assert "not_granted" in stats, "not_granted missing from stats"
    print(f"✔ Consent stats passed: active={stats['active']}, revoked={stats['revoked']}, expired={stats['expired']}, not_granted={stats['not_granted']}.")


def _check_canonical_consents():
    r = requests.get(f"{BASE_URL}/api/consents/")
    assert r.status_code == 200
    consents = r.json().get("results", [])
    codes = {c.get("consent_code") for c in consents}
    dnis = {c.get("data_subject_id") for c in consents}

    assert "CONS-2026-UNSA-001" in codes or any("72849102" in str(d) for d in dnis), "Valeria Sofía Quispe Mamani missing!"
    assert "CONS-2026-UNSA-002" in codes or any("45192834" in str(d) for d in dnis), "Carlos Eduardo Mendoza Cornejo missing!"
    print(f"✔ Canonical UNSA consents verified in list ({len(consents)} total).")


if __name__ == "__main__":
    print("\n--- RUNNING GESTITEL FASE 2A VERIFICATION TESTS ---")
    _check_template_download("/api/documents/template/", DOCUMENT_COLS, "document_template.xlsx")
    _check_template_download("/api/processes/template/", PROCESS_COLS, "process_template.xlsx")
    _check_template_download("/api/assets/template/", ASSET_COLS, "asset_template.xlsx")
    _check_template_download("/api/consents/template/", CONSENT_COLS, "consent_template.xlsx")

    _check_canonical_consents()
    _check_stats()

    _check_export_and_reimport("/api/documents/export/", "/api/documents/import/", DOCUMENT_COLS, "documents")
    _check_export_and_reimport("/api/processes/export/", "/api/processes/import/", PROCESS_COLS, "processes")
    _check_export_and_reimport("/api/assets/export/", "/api/assets/import/", ASSET_COLS, "assets")
    _check_export_and_reimport("/api/consents/export/", "/api/consents/import/", CONSENT_COLS, "consents")

    print("\nALL FASE 2A GESTITEL TESTS PASSED SUCCESSFULLY! 🚀")
