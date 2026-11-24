"""
GESTITEL Templates Handler
Exact column definitions, openpyxl parser and exporter for the 4 official GESTITEL templates:
- document_template.xlsx (7 cols)
- process_template.xlsx (7 cols)
- asset_template.xlsx (22 cols)
- consent_template.xlsx (19 cols)
Sheet: 'Plantilla'
"""
import io
import os
import logging
from datetime import datetime, date
from typing import List, Dict, Any, Optional, Union
import openpyxl

from audicode.core.constants import BASE_DIR

logger = logging.getLogger("consent_engine.templates")

TEMPLATES_DIR = os.path.join(BASE_DIR, "resource", "template", "gestitel")

DOCUMENT_COLS: List[str] = [
    'code', 'current_version', 'name', 'category', 'status', 'responsible', 'approved_at'
]

PROCESS_COLS: List[str] = [
    'code', 'name', 'type', 'area', 'responsible', 'objective', 'status'
]

ASSET_COLS: List[str] = [
    'process', 'name', 'description', 'owner', 'custodians', 'location',
    'category', 'classification', 'usage_frequency', 'is_data_asset',
    'confidentiality', 'integrity', 'availability', 'cid_method',
    'weight_confidentiality', 'weight_integrity', 'weight_availability',
    'asset_value', 'times_compromised', 'processes_affected', 'loss_range', 'relevance'
]

CONSENT_COLS: List[str] = [
    'consent_code', 'data_subject_id', 'data_subject_name', 'email', 'phone',
    'purpose', 'purpose_category', 'legal_basis', 'privacy_notice_version',
    'capture_method', 'granted_at', 'expires_at', 'evidence_type',
    'ip_address', 'evidence_url', 'observations', 'status',
    'evidence_file_name', 'evidence_hash'
]

TEMPLATE_COLS: Dict[str, List[str]] = {
    "document": DOCUMENT_COLS,
    "process": PROCESS_COLS,
    "asset": ASSET_COLS,
    "consent": CONSENT_COLS,
}

TEMPLATE_FILES: Dict[str, str] = {
    "document": os.path.join(TEMPLATES_DIR, "document_template.xlsx"),
    "process": os.path.join(TEMPLATES_DIR, "process_template.xlsx"),
    "asset": os.path.join(TEMPLATES_DIR, "asset_template.xlsx"),
    "consent": os.path.join(TEMPLATES_DIR, "consent_template.xlsx"),
}

def get_expected_columns(kind: str) -> List[str]:
    k = kind.lower().strip()
    if k in TEMPLATE_COLS:
        return TEMPLATE_COLS[k]
    raise ValueError(f"Plantilla desconocida: {kind}. Válidas: document, process, asset, consent")

def parse_template_xlsx(file_input: Union[str, bytes], kind: str) -> List[Dict[str, Any]]:
    """
    Parses an XLSX file (from path or bytes) against expected columns for `kind`.
    Reads sheet 'Plantilla' (or active if 'Plantilla' is missing).
    """
    expected_cols = get_expected_columns(kind)

    if isinstance(file_input, bytes):
        wb = openpyxl.load_workbook(io.BytesIO(file_input), data_only=True)
    else:
        wb = openpyxl.load_workbook(file_input, data_only=True)

    sheet_name = "Plantilla" if "Plantilla" in wb.sheetnames else wb.sheetnames[0]
    ws = wb[sheet_name]

    if ws.max_row < 1:
        return []

    # Map column headers from row 1
    col_map = {}
    for col_idx in range(1, ws.max_column + 1):
        cell_val = ws.cell(row=1, column=col_idx).value
        if cell_val is not None:
            clean_name = str(cell_val).strip()
            norm_name = clean_name.lower().replace(" ", "_")
            col_map[norm_name] = col_idx

    key_to_col = {}
    for exp in expected_cols:
        exp_norm = exp.lower().replace(" ", "_")
        if exp in col_map:
            key_to_col[exp] = col_map[exp]
        elif exp_norm in col_map:
            key_to_col[exp] = col_map[exp_norm]

    # Fallback to positional mapping if headers match poorly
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

def export_template_xlsx(kind: str, rows: List[Dict[str, Any]], output_path: Optional[str] = None) -> bytes:
    """
    Exports a list of row dicts into an XLSX workbook styled after the official template.
    If official template exists on disk, clones its header and styles.
    """
    expected_cols = get_expected_columns(kind)
    template_file = TEMPLATE_FILES.get(kind)

    if template_file and os.path.exists(template_file):
        wb = openpyxl.load_workbook(template_file)
        sheet_name = "Plantilla" if "Plantilla" in wb.sheetnames else wb.sheetnames[0]
        ws = wb[sheet_name]
        # Clear existing data rows (keep header row 1)
        if ws.max_row > 1:
            ws.delete_rows(2, ws.max_row - 1)
    else:
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Plantilla"
        for c_idx, col_name in enumerate(expected_cols, start=1):
            ws.cell(row=1, column=c_idx, value=col_name)

    # Write data rows
    for r_idx, row_dict in enumerate(rows, start=2):
        for c_idx, col_name in enumerate(expected_cols, start=1):
            val = row_dict.get(col_name)
            if isinstance(val, (datetime, date)):
                val = val.isoformat()
            elif isinstance(val, bool):
                val = "SI" if val else "NO"
            ws.cell(row=r_idx, column=c_idx, value=val)

    if output_path:
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        wb.save(output_path)

    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()
