"""Sincronización Excel bilateral (pims_excel_sync) para los 6 libros .xlsx ISO/IEC 27701:2025."""

import io
from typing import Any, Dict, List, Optional

import openpyxl

from .manifest import get_template_by_slug, get_templates_root
from .xlsx_renderer import render_xlsx_bytes

SUPPORTED_XLSX_SLUGS = (
    "tpl-risk-eval-xlsx",        # #15
    "tpl-risk-treat-xlsx",       # #16
    "tpl-ropa-controller",       # #28
    "tpl-transfers-disclosures", # #32
    "tpl-ropa-processor",        # #33
    "tpl-objectives-kpis",       # #38
)


def inspect_workbook_formulas(xlsx_bytes: bytes) -> Dict[str, Any]:
    """Inspecciona todas las fórmulas y detecta errores de recálculo (#REF!, #NAME?, #VALUE!, etc.)."""
    wb_f = openpyxl.load_workbook(io.BytesIO(xlsx_bytes), data_only=False)
    wb_v = openpyxl.load_workbook(io.BytesIO(xlsx_bytes), data_only=True)
    formulas_count = 0
    error_cells: List[Dict[str, str]] = []
    excel_errs = ("#REF!", "#NAME?", "#VALUE!", "#N/A", "#NUM!", "#NULL!")

    for sname in wb_f.sheetnames:
        ws_f = wb_f[sname]
        ws_v = wb_v[sname]
        for row in ws_f.iter_rows():
            for cell in row:
                val = cell.value
                if isinstance(val, str) and val.startswith("="):
                    formulas_count += 1
                    cached = ws_v[cell.coordinate].value
                    if isinstance(cached, str) and any(err in cached for err in excel_errs):
                        error_cells.append({"sheet": sname, "cell": cell.coordinate, "formula": val, "value": cached})
                elif isinstance(val, str) and any(err in val for err in excel_errs):
                    error_cells.append({"sheet": sname, "cell": cell.coordinate, "formula": "", "value": val})

    return {
        "sheets": wb_f.sheetnames,
        "formula_count": formulas_count,
        "error_cells": error_cells,
        "formulas_intact": len(error_cells) == 0,
    }


def export_pims_xlsx(
    template_slug: str,
    rows: Optional[List[List[Any]]] = None,
    org_profile: Optional[Dict[str, Any]] = None,
    strip_template_notes: bool = False,
) -> Dict[str, Any]:
    tpl = get_template_by_slug(template_slug)
    if not tpl or tpl["file_format"] != "xlsx":
        raise ValueError(f"Plantilla Excel inválida: {template_slug}")

    src_path = get_templates_root() / tpl["source_office_path"]
    src_bytes = src_path.read_bytes()
    org_name = (org_profile or {}).get("org_name") or "Universidad Nacional de San Agustín de Arequipa (UNSA)"
    replacements = {
        "[nombre de la organización]": org_name,
        "[nivel de confidencialidad]": "Uso Interno",
        "[versión]": "1.0",
        "[fecha]": "26-11-2026",
    }
    out_bytes = render_xlsx_bytes(
        src_bytes,
        replacements=replacements,
        excel_spec=tpl.get("excel_spec") or {},
        data_rows=rows,
        strip_template_notes=strip_template_notes,
    )
    info = inspect_workbook_formulas(out_bytes)
    return {
        "slug": tpl["slug"],
        "template_code": tpl["template_code"],
        "xlsx_bytes": out_bytes,
        "rows_written": len(rows or []),
        **info,
    }


def import_pims_xlsx(template_slug: str, xlsx_bytes: bytes) -> Dict[str, Any]:
    tpl = get_template_by_slug(template_slug)
    if not tpl or tpl["file_format"] != "xlsx":
        raise ValueError(f"Plantilla Excel inválida: {template_slug}")

    spec = tpl.get("excel_spec") or {}
    data_sheet = spec.get("data_sheet")
    header_row = int(spec.get("header_row", 3))
    first_data_row = int(spec.get("first_data_row", 4))

    wb = openpyxl.load_workbook(io.BytesIO(xlsx_bytes), data_only=True)
    ws = wb[data_sheet] if data_sheet in wb.sheetnames else wb.worksheets[0]

    headers = [str(ws.cell(row=header_row, column=c).value or f"col_{c}").strip() for c in range(1, ws.max_column + 1)]
    records: List[Dict[str, Any]] = []
    for r in range(first_data_row, ws.max_row + 1):
        row_vals = [ws.cell(row=r, column=c).value for c in range(1, len(headers) + 1)]
        if not any(v is not None and str(v).strip() != "" for v in row_vals):
            continue
        rec = {headers[i]: row_vals[i] for i in range(len(headers))}
        records.append(rec)

    formula_info = inspect_workbook_formulas(xlsx_bytes)
    return {
        "slug": tpl["slug"],
        "data_sheet": ws.title,
        "header_row": header_row,
        "first_data_row": first_data_row,
        "headers": headers,
        "rows_count": len(records),
        "records": records,
        **formula_info,
    }


def export_records_to_workbook(
    src_path: str,
    out_path: str,
    records: List[Any],
    excel_spec: Optional[Dict[str, Any]] = None,
    strip_template_notes: bool = False,
) -> Dict[str, Any]:
    """Exports records into a workbook preserving all formulas and writes to out_path."""
    from pathlib import Path
    src_bytes = Path(src_path).read_bytes()
    rows: List[List[Any]] = []
    for rec in records or []:
        if isinstance(rec, dict):
            rows.append(list(rec.values()))
        elif isinstance(rec, (list, tuple)):
            rows.append(list(rec))
    out_bytes = render_xlsx_bytes(
        src_bytes,
        replacements={"[nombre de la organización]": "Universidad Nacional de San Agustín de Arequipa (UNSA)"},
        excel_spec=excel_spec or {},
        data_rows=rows,
        strip_template_notes=strip_template_notes,
    )
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_bytes(out_bytes)
    info = inspect_workbook_formulas(out_bytes)
    return {"success": True, "output_path": str(out_path), "rows_written": len(rows), **info}


def import_records_from_workbook(file_path: str, excel_spec: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
    """Imports structured rows from an Excel workbook using its excel_spec."""
    from pathlib import Path
    spec = excel_spec or {}
    wb = openpyxl.load_workbook(io.BytesIO(Path(file_path).read_bytes()), data_only=True)
    data_sheet = spec.get("data_sheet")
    ws = wb[data_sheet] if data_sheet in wb.sheetnames else wb.worksheets[0]
    header_row = int(spec.get("header_row", 3))
    first_data_row = int(spec.get("first_data_row", 4))
    headers = [str(ws.cell(row=header_row, column=c).value or f"col_{c}").strip() for c in range(1, ws.max_column + 1)]
    records: List[Dict[str, Any]] = []
    for r in range(first_data_row, ws.max_row + 1):
        vals = [ws.cell(row=r, column=c).value for c in range(1, len(headers) + 1)]
        if any(v is not None and str(v).strip() != "" for v in vals):
            records.append({headers[i]: vals[i] for i in range(len(headers))})
    wb.close()
    return records
