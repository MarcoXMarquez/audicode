"""
GESTITEL Excel I/O Handler
Supports the 4 official GESTITEL templates:
- document_template.xlsx (7 cols)
- process_template.xlsx (7 cols)
- asset_template.xlsx (22 cols)
- consent_template.xlsx (19 cols)
All using the 'Plantilla' sheet.
"""
import io
import os
import logging
from datetime import datetime, date
from typing import List, Dict, Any
import openpyxl
from openpyxl.styles import Font

logger = logging.getLogger("gestitel.excel_io")

DOCUMENT_COLS = ['code', 'current_version', 'name', 'category', 'status', 'responsible', 'approved_at']
PROCESS_COLS = ['code', 'name', 'type', 'area', 'responsible', 'objective', 'status']
ASSET_COLS = [
    'process', 'name', 'description', 'owner', 'custodians', 'location',
    'category', 'classification', 'usage_frequency', 'is_data_asset',
    'confidentiality', 'integrity', 'availability', 'cid_method',
    'weight_confidentiality', 'weight_integrity', 'weight_availability',
    'asset_value', 'times_compromised', 'processes_affected', 'loss_range', 'relevance'
]
CONSENT_COLS = [
    'consent_code', 'data_subject_id', 'data_subject_name', 'email', 'phone',
    'purpose', 'purpose_category', 'legal_basis', 'privacy_notice_version',
    'capture_method', 'granted_at', 'expires_at', 'evidence_type',
    'ip_address', 'evidence_url', 'observations', 'status',
    'evidence_file_name', 'evidence_hash'
]

def parse_template_xlsx(file_bytes: bytes, expected_cols: List[str]) -> List[Dict[str, Any]]:
    """
    Parses an uploaded XLSX file against the expected columns.
    Checks the 'Plantilla' sheet first, then active sheet.
    Maps header row to expected column keys.
    """
    wb = openpyxl.load_workbook(io.BytesIO(file_bytes), data_only=True)
    if "Plantilla" in wb.sheetnames:
        ws = wb["Plantilla"]
    else:
        ws = wb.active

    if ws.max_row < 1:
        return []

    # Map headers in row 1
    col_map = {}
    for col_idx in range(1, ws.max_column + 1):
        cell_val = ws.cell(row=1, column=col_idx).value
        if cell_val is not None:
            clean_name = str(cell_val).strip()
            # Normalize to lowercase underscore
            norm_name = clean_name.lower().replace(" ", "_")
            col_map[norm_name] = col_idx

    # In case headers match expected_cols directly or via normalization
    key_to_col = {}
    for exp in expected_cols:
        exp_norm = exp.lower().replace(" ", "_")
        if exp in col_map:
            key_to_col[exp] = col_map[exp]
        elif exp_norm in col_map:
            key_to_col[exp] = col_map[exp_norm]

    # If no headers matched, assume order matches expected_cols if column count is close
    if len(key_to_col) < len(expected_cols) // 2:
        for idx, exp in enumerate(expected_cols, start=1):
            if idx <= ws.max_column:
                key_to_col[exp] = idx

    results = []
    for r in range(2, ws.max_row + 1):
        row_dict = {}
        has_content = False
        for exp in expected_cols:
            col_idx = key_to_col.get(exp)
            if col_idx:
                val = ws.cell(row=r, column=col_idx).value
                if val is not None:
                    # Clean strings
                    if isinstance(val, str):
                        val = val.strip()
                    elif isinstance(val, (datetime, date)):
                        val = val.isoformat()
                    has_content = True
                row_dict[exp] = val
            else:
                row_dict[exp] = None
        if has_content and any(v for v in row_dict.values() if v not in [None, ""]):
            results.append(row_dict)

    return results

def export_to_template_xlsx(
    template_path: str,
    rows: List[Dict[str, Any]],
    cols: List[str],
    sheet_title: str = "Plantilla"
) -> io.BytesIO:
    """
    Fills the official template XLSX with rows data.
    Preserves template styles and headers.
    """
    if os.path.exists(template_path):
        wb = openpyxl.load_workbook(template_path)
        if sheet_title in wb.sheetnames:
            ws = wb[sheet_title]
        else:
            ws = wb.active
        # Clear existing data rows if any (keep row 1 header)
        if ws.max_row > 1:
            ws.delete_rows(2, ws.max_row)
    else:
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = sheet_title
        ws.append(cols)
        for c in range(1, len(cols) + 1):
            ws.cell(row=1, column=c).font = Font(bold=True)

    # Append rows
    for r in rows:
        row_vals = []
        for col in cols:
            val = r.get(col)
            # Normalize date objects if needed
            if isinstance(val, (datetime, date)):
                val = val.isoformat()
            row_vals.append(val if val is not None else "")
        ws.append(row_vals)

    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return buf
