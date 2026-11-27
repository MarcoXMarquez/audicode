"""Motor formula-safe para los 6 libros .xlsx ISO/IEC 27701:2025."""

import io
import re
import zipfile
import xml.etree.ElementTree as ET
from typing import Any, Dict, List, Optional

import openpyxl

NS_S = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def _strip_xlsx_comments(xlsx_bytes: bytes) -> bytes:
    with zipfile.ZipFile(io.BytesIO(xlsx_bytes), "r") as zin:
        parts = {name: zin.read(name) for name in zin.namelist()}

    removed = []
    for name in list(parts.keys()):
        if re.match(r"^xl/comments\d*\.xml$", name) or re.match(r"^xl/drawings/vmlDrawing\d*\.vml$", name):
            parts.pop(name, None)
            removed.append(name)

    if removed:
        ET.register_namespace("", NS_S)
        ET.register_namespace("r", "http://schemas.openxmlformats.org/officeDocument/2006/relationships")
        for n in list(parts.keys()):
            if re.match(r"^xl/worksheets/sheet\d+\.xml$", n):
                ws = ET.fromstring(parts[n])
                for ld in list(ws.findall(f"{{{NS_S}}}legacyDrawing")):
                    ws.remove(ld)
                parts[n] = ET.tostring(ws, encoding="utf-8", xml_declaration=True)
            elif re.match(r"^xl/worksheets/_rels/sheet\d+\.xml\.rels$", n):
                rel_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
                ET.register_namespace("", rel_ns)
                rels = ET.fromstring(parts[n])
                for el in list(rels):
                    tgt = el.attrib.get("Target", "")
                    if "comments" in tgt or "vmlDrawing" in tgt:
                        rels.remove(el)
                parts[n] = ET.tostring(rels, encoding="utf-8", xml_declaration=True)

        if "[Content_Types].xml" in parts:
            ct_ns = "http://schemas.openxmlformats.org/package/2006/content-types"
            ET.register_namespace("", ct_ns)
            ct = ET.fromstring(parts["[Content_Types].xml"])
            for el in list(ct):
                pn = el.attrib.get("PartName", "")
                if pn.startswith("/xl/comments") or el.attrib.get("Extension") == "vml":
                    ct.remove(el)
            parts["[Content_Types].xml"] = ET.tostring(ct, encoding="utf-8", xml_declaration=True)

    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for k, v in parts.items():
            zout.writestr(k, v)
    return out.getvalue()


def render_xlsx_bytes(
    source_bytes: bytes,
    replacements: Dict[str, str],
    excel_spec: Dict[str, Any],
    data_rows: Optional[List[List[Any]]] = None,
    strip_template_notes: bool = False,
) -> bytes:
    """
    Carga libro .xlsx maestro preservando fórmulas (data_only=False),
    reemplaza placeholders en celdas de texto no-fórmula e inyecta filas desde first_data_row.
    """
    wb = openpyxl.load_workbook(io.BytesIO(source_bytes), data_only=False)
    protected = set(excel_spec.get("protected_formula_sheets") or [])
    data_sheet_name = excel_spec.get("data_sheet")
    first_data_row = int(excel_spec.get("first_data_row", 4))

    for ws in wb.worksheets:
        # Actualizar header/footer si tiene placeholders
        for hf_attr in ("oddHeader", "oddFooter"):
            hf_obj = getattr(ws, hf_attr, None)
            if hf_obj:
                for side in ("left", "center", "right"):
                    part = getattr(hf_obj, side, None)
                    if part and getattr(part, "text", None):
                        txt = part.text
                        for k, v in replacements.items():
                            txt = txt.replace(k, str(v))
                        part.text = txt

        # Reemplazar placeholders en celdas de texto que NO sean fórmulas
        for row in ws.iter_rows():
            for cell in row:
                val = cell.value
                if isinstance(val, str) and not val.startswith("="):
                    new_val = val
                    for k, v in replacements.items():
                        if k in new_val:
                            new_val = new_val.replace(k, str(v))
                    if new_val != val:
                        cell.value = new_val

    if data_rows and data_sheet_name and data_sheet_name in wb.sheetnames and data_sheet_name not in protected:
        ws = wb[data_sheet_name]
        for r_offset, row_vals in enumerate(data_rows):
            r_idx = first_data_row + r_offset
            for c_offset, val in enumerate(row_vals, start=1):
                cell = ws.cell(row=r_idx, column=c_offset)
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    continue  # Jamás sobrescribir una celda con fórmula
                cell.value = val

    out_buf = io.BytesIO()
    wb.save(out_buf)
    result_bytes = out_buf.getvalue()

    if strip_template_notes:
        result_bytes = _strip_xlsx_comments(result_bytes)
    return result_bytes
