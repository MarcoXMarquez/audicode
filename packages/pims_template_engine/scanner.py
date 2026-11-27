"""Escáner de placeholders [corchetes], comentarios OOXML residuales y hashes SHA-256."""

import hashlib
import io
import re
import zipfile
import xml.etree.ElementTree as ET
from typing import Any, Dict, List, Optional

NS_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS_S = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"

PLACEHOLDER_RE = re.compile(r"\[([^\[\]\n]{2,80})\]")
CN_NOTE_RE = re.compile(r"\[\^?c\d+\]")


def compute_sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def scan_placeholders(text: str) -> List[str]:
    """Devuelve placeholders [corchetes] sin resolver, excluyendo checkboxes y etiquetas estructurales."""
    if not text:
        return []
    found: List[str] = []
    seen = set()
    for m in PLACEHOLDER_RE.finditer(text):
        token = f"[{m.group(1).strip()}]"
        low = token.lower()
        if low in ("[ ]", "[x]", "[sí]", "[no]", "[si]"):
            continue
        if re.match(r"^\[(\^?c\d+|\d+|[a-z])\]$", low):
            continue
        if token.startswith("[BLOQUE ") or token.startswith("[AUDIT:"):
            continue
        if token not in seen:
            seen.add(token)
            found.append(token)
    return found


def scan_ooxml_comments(file_bytes: Optional[bytes], file_format: str, md_text: Optional[str] = None) -> Dict[str, Any]:
    """Cuenta comentarios nativos OOXML en .docx/.xlsx y notas [^cN] en .md."""
    ooxml_comments = 0
    md_notes_count = 0

    if file_bytes:
        try:
            with zipfile.ZipFile(io.BytesIO(file_bytes)) as z:
                names = z.namelist()
                if file_format == "docx":
                    if "word/comments.xml" in names:
                        cxml = ET.fromstring(z.read("word/comments.xml"))
                        ooxml_comments += len(cxml.findall(f"{{{NS_W}}}comment"))
                    if "word/document.xml" in names and ooxml_comments == 0:
                        dxml = ET.fromstring(z.read("word/document.xml"))
                        ooxml_comments += len(dxml.findall(f".//{{{NS_W}}}commentRangeStart"))
                elif file_format == "xlsx":
                    for n in names:
                        if re.match(r"^xl/comments\d*\.xml$", n):
                            cx = ET.fromstring(z.read(n))
                            ooxml_comments += len(cx.findall(f".//{{{NS_S}}}comment"))
        except Exception:
            pass

    if md_text:
        md_notes_count = len(CN_NOTE_RE.findall(md_text))
        if "## Notas y comentarios de la plantilla" in md_text:
            md_notes_count = max(md_notes_count, 1)

    return {
        "ooxml_comments_count": ooxml_comments,
        "md_notes_count": md_notes_count,
        "has_residual_notes": (ooxml_comments > 0 or md_notes_count > 0),
    }


def compute_completeness(schema_placeholders: List[str], unresolved: List[str]) -> float:
    total = max(len(schema_placeholders), len(unresolved), 1)
    if not unresolved:
        return 100.0
    resolved = max(0, total - len(unresolved))
    return round((resolved / total) * 100.0, 2)


def scan_unfilled_placeholders(file_path: str) -> Dict[str, Any]:
    """Scans a .docx, .xlsx, or .md file for unfilled [placeholders], [^cN] footnotes, and OOXML comments."""
    from pathlib import Path
    p = Path(file_path)
    if not p.is_file():
        return {"clean": True, "count": 0, "comment_count": 0, "placeholders": [], "comments": {}}
    ext = p.suffix.lower().lstrip(".")
    raw = p.read_bytes()
    text_parts: List[str] = []
    md_text: Optional[str] = None
    if ext == "docx":
        import docx, io
        d = docx.Document(io.BytesIO(raw))
        text_parts.extend(par.text for par in d.paragraphs if par.text)
        for tbl in d.tables:
            for row in tbl.rows:
                text_parts.extend(c.text for c in row.cells if c.text)
    elif ext == "xlsx":
        import openpyxl, io
        wb = openpyxl.load_workbook(io.BytesIO(raw), data_only=False)
        for ws in wb.worksheets:
            for row in ws.iter_rows(values_only=True):
                text_parts.extend(str(v) for v in row if v is not None)
        wb.close()
    else:
        md_text = raw.decode("utf-8", errors="replace")
        text_parts.append(md_text)

    placeholders = scan_placeholders("\n".join(text_parts))
    comments = scan_ooxml_comments(raw if ext in ("docx", "xlsx") else None, ext, md_text=md_text)
    comment_count = comments["ooxml_comments_count"] + comments["md_notes_count"]
    return {
        "clean": (len(placeholders) == 0 and comment_count == 0),
        "count": len(placeholders),
        "comment_count": comment_count,
        "placeholders": placeholders,
        "comments": comments,
    }
