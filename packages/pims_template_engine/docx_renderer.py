"""Motor OOXML run-safe y comment-aware para plantillas .docx (33 plantillas ISO 27701:2025)."""

import copy
import io
import re
import zipfile
import xml.etree.ElementTree as ET
from typing import Dict, List, Optional, Tuple

NS_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_XML = "http://www.w3.org/XML/1998/namespace"
NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
NS_W14 = "http://schemas.microsoft.com/office/word/2010/wordml"
NS_W15 = "http://schemas.microsoft.com/office/word/2012/wordml"

WORD_NS = {
    "w": NS_W,
    "r": NS_R,
    "mc": NS_MC,
    "w14": NS_W14,
    "w15": NS_W15,
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "o": "urn:schemas-microsoft-com:office:office",
    "v": "urn:schemas-microsoft-com:vml",
}


def _w(tag: str) -> str:
    return f"{{{NS_W}}}{tag}"


def _register_word_ns():
    for k, v in WORD_NS.items():
        ET.register_namespace(k, v)


def _is_comment_ref_run(r_el: ET.Element) -> bool:
    rPr = r_el.find(_w("rPr"))
    if rPr is not None:
        rs = rPr.find(_w("rStyle"))
        if rs is not None and rs.attrib.get(_w("val")) == "CommentReference":
            return True
    return r_el.find(_w("commentReference")) is not None


def replace_in_paragraph_run_safe(p_el: ET.Element, replacements: Dict[str, str]) -> int:
    """
    Reemplaza placeholders fragmentados entre múltiples <w:r> dentro de un párrafo <w:p>,
    preservando formato del primer run afectado e ignorando/preservando nodos de comentario
    (<w:commentRangeStart>, <w:commentRangeEnd>, <w:r> CommentReference).
    """
    if not replacements:
        return 0

    count = 0
    # Iterar hasta estabilizar (por si hay múltiples tokens en el mismo párrafo)
    for _ in range(30):
        runs = []
        for ch in list(p_el):
            if ch.tag == _w("r") and not _is_comment_ref_run(ch):
                t_els = ch.findall(_w("t"))
                if t_els:
                    runs.append((ch, t_els[0]))
        if not runs:
            break

        full = ""
        spans: List[Tuple[ET.Element, ET.Element, int, int, str]] = []
        for r_el, t_el in runs:
            txt = t_el.text or ""
            spans.append((r_el, t_el, len(full), len(full) + len(txt), txt))
            full += txt

        hit = None
        for token, val in replacements.items():
            if not token:
                continue
            pos = full.find(token)
            if pos != -1:
                hit = (token, str(val), pos, pos + len(token))
                break
        if hit is None:
            break

        token, val, pos, end_pos = hit
        replaced_first = False
        for r_el, t_el, s, e, txt in spans:
            if e <= pos or s >= end_pos:
                continue
            prefix = txt[: max(0, pos - s)] if s < pos else ""
            suffix = txt[max(0, end_pos - s) :] if e > end_pos else ""
            if not replaced_first:
                new_txt = prefix + val + suffix
                t_el.text = new_txt
                if new_txt.startswith(" ") or new_txt.endswith(" "):
                    t_el.attrib[f"{{{NS_XML}}}space"] = "preserve"
                replaced_first = True
            else:
                # Si el run tenía texto posterior al token, conservarlo; si no, vaciarlo
                t_el.text = suffix
        count += 1
    return count


def _replace_in_tree(root_el: ET.Element, replacements: Dict[str, str]) -> int:
    total = 0
    for p in root_el.iter(_w("p")):
        total += replace_in_paragraph_run_safe(p, replacements)
    return total


def _set_cell_text(tc: ET.Element, text: str) -> None:
    ps = tc.findall(_w("p"))
    if not ps:
        p = ET.SubElement(tc, _w("p"))
    else:
        p = ps[0]
        for extra_p in ps[1:]:
            tc.remove(extra_p)
    first_r = p.find(_w("r"))
    rPr_copy = copy.deepcopy(first_r.find(_w("rPr"))) if first_r is not None and first_r.find(_w("rPr")) is not None else None
    for ch in list(p):
        if ch.tag != _w("pPr"):
            p.remove(ch)
    r = ET.SubElement(p, _w("r"))
    if rPr_copy is not None:
        r.append(rPr_copy)
    t = ET.SubElement(r, _w("t"))
    if text.startswith(" ") or text.endswith(" "):
        t.attrib[f"{{{NS_XML}}}space"] = "preserve"
    t.text = text


def _update_cover_and_history(body: ET.Element, instance_vars: Dict[str, str]) -> None:
    tbls = body.findall(_w("tbl"))
    if not tbls:
        return

    # tbl[0]: ficha de portada sin fila 'Campo | Valor' (row 0 = Código:)
    meta_tbl = tbls[0]
    field_map = {
        "código": instance_vars.get("instance_code"),
        "versión": instance_vars.get("version"),
        "fecha de la versión": instance_vars.get("fecha"),
        "creado por": instance_vars.get("creado_por"),
        "aprobado por": instance_vars.get("aprobado_por"),
        "nivel de confidencialidad": instance_vars.get("nivel_confidencialidad"),
        "propietario": instance_vars.get("propietario"),
    }
    for tr in meta_tbl.findall(_w("tr")):
        tcs = tr.findall(_w("tc"))
        if len(tcs) >= 2:
            k_txt = "".join(tcs[0].itertext()).strip().lower().rstrip(":")
            for fk, fv in field_map.items():
                if fv and fk in k_txt:
                    _set_cell_text(tcs[1], str(fv))
                    break

    # tbl[1]: Historial de modificaciones (8 filas pre-asignadas)
    if len(tbls) >= 2 and instance_vars.get("history_summary"):
        hist_tbl = tbls[1]
        trs = hist_tbl.findall(_w("tr"))
        if len(trs) >= 2:
            row_vals = [
                str(instance_vars.get("fecha", "")),
                str(instance_vars.get("version", "1.0")),
                str(instance_vars.get("creado_por", "Equipo PIMS UNSA")),
                str(instance_vars.get("history_summary", "Instanciación controlada PIMS")),
            ]
            # Buscar fila guía 0.1 o primera fila vacía tras la cabecera
            target_tr = None
            for tr in trs[1:]:
                tcs = tr.findall(_w("tc"))
                row_txt = "".join(tr.itertext()).strip()
                if not row_txt or "DD-MM-AAAA" in row_txt or "Descripción básica" in row_txt:
                    target_tr = tr
                    break
            if target_tr is None:
                target_tr = copy.deepcopy(trs[-1])
                hist_tbl.append(target_tr)
            for idx, tc in enumerate(target_tr.findall(_w("tc"))):
                if idx < len(row_vals):
                    _set_cell_text(tc, row_vals[idx])


def _inject_dynamic_tables(body: ET.Element, dynamic_tables: Optional[List[Dict]]) -> None:
    if not dynamic_tables:
        return
    tbls = body.findall(_w("tbl"))
    for spec in dynamic_tables:
        header_match = (spec.get("header_match") or "").lower()
        rows_data = spec.get("rows") or []
        if not header_match or not rows_data:
            continue
        for tbl in tbls:
            trs = tbl.findall(_w("tr"))
            if not trs:
                continue
            r0_txt = "".join(trs[0].itertext()).lower()
            if header_match in r0_txt:
                # Consumir filas vacías pre-formateadas antes de anexar
                blank_trs = [tr for tr in trs[1:] if not "".join(tr.itertext()).strip()]
                proto_tr = copy.deepcopy(trs[1]) if len(trs) > 1 else copy.deepcopy(trs[0])
                for r_idx, r_vals in enumerate(rows_data):
                    if r_idx < len(blank_trs):
                        tr = blank_trs[r_idx]
                    else:
                        tr = copy.deepcopy(proto_tr)
                        tbl.append(tr)
                    tcs = tr.findall(_w("tc"))
                    for ci, tc in enumerate(tcs):
                        val = str(r_vals[ci]) if ci < len(r_vals) else ""
                        _set_cell_text(tc, val)
                break


def _insert_draft_banner(body: ET.Element, banner_text: str) -> None:
    p = ET.Element(_w("p"))
    pPr = ET.SubElement(p, _w("pPr"))
    shd = ET.SubElement(pPr, _w("shd"))
    shd.attrib[_w("val")] = "clear"
    shd.attrib[_w("color")] = "auto"
    shd.attrib[_w("fill")] = "FFF3CD"
    jc = ET.SubElement(pPr, _w("jc"))
    jc.attrib[_w("val")] = "center"
    r = ET.SubElement(p, _w("r"))
    rPr = ET.SubElement(r, _w("rPr"))
    ET.SubElement(rPr, _w("b"))
    col = ET.SubElement(rPr, _w("color"))
    col.attrib[_w("val")] = "991B1B"
    sz = ET.SubElement(rPr, _w("sz"))
    sz.attrib[_w("val")] = "20"
    ET.SubElement(r, _w("t")).text = banner_text
    body.insert(0, p)


def _strip_ooxml_comments_from_parts(parts: Dict[str, bytes], doc_root: ET.Element) -> None:
    body = doc_root.find(_w("body"))
    if body is not None:
        for parent in list(doc_root.iter()):
            for ch in list(parent):
                if ch.tag in (_w("commentRangeStart"), _w("commentRangeEnd")):
                    parent.remove(ch)
                elif ch.tag == _w("r") and _is_comment_ref_run(ch):
                    parent.remove(ch)

    for dead in ("word/comments.xml", "word/commentsExtended.xml", "word/people.xml"):
        parts.pop(dead, None)

    if "word/_rels/document.xml.rels" in parts:
        rel_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
        ET.register_namespace("", rel_ns)
        rels = ET.fromstring(parts["word/_rels/document.xml.rels"])
        for el in list(rels):
            tgt = el.attrib.get("Target", "")
            if tgt in ("comments.xml", "commentsExtended.xml", "people.xml"):
                rels.remove(el)
        parts["word/_rels/document.xml.rels"] = ET.tostring(rels, encoding="utf-8", xml_declaration=True)

    if "[Content_Types].xml" in parts:
        ct_ns = "http://schemas.openxmlformats.org/package/2006/content-types"
        ET.register_namespace("", ct_ns)
        ct = ET.fromstring(parts["[Content_Types].xml"])
        for ov in list(ct):
            if ov.attrib.get("PartName") in ("/word/comments.xml", "/word/commentsExtended.xml", "/word/people.xml"):
                ct.remove(ov)
        parts["[Content_Types].xml"] = ET.tostring(ct, encoding="utf-8", xml_declaration=True)


def render_docx_bytes(
    source_bytes: bytes,
    replacements: Dict[str, str],
    instance_vars: Optional[Dict[str, str]] = None,
    dynamic_tables: Optional[List[Dict]] = None,
    status: str = "B",
    strip_template_notes: bool = False,
) -> bytes:
    """Renderiza una plantilla .docx manteniendo estilos, encabezados, tablas y comentarios OOXML en B/R."""
    _register_word_ns()
    with zipfile.ZipFile(io.BytesIO(source_bytes), "r") as zin:
        parts = {name: zin.read(name) for name in zin.namelist()}

    doc_root = ET.fromstring(parts["word/document.xml"])
    body = doc_root.find(_w("body"))
    if body is not None:
        _replace_in_tree(body, replacements)
        if instance_vars:
            _update_cover_and_history(body, instance_vars)
        _inject_dynamic_tables(body, dynamic_tables)
        if status == "B":
            _insert_draft_banner(
                body,
                "BORRADOR NO APROBADO — NO CONSTITUYE EVIDENCIA DE CUMPLIMIENTO (ISO/IEC 27701:2025)",
            )

    for hf_part in ("word/header1.xml", "word/footer1.xml", "word/footer2.xml"):
        if hf_part in parts:
            _register_word_ns()
            hf_root = ET.fromstring(parts[hf_part])
            _replace_in_tree(hf_root, replacements)
            parts[hf_part] = ET.tostring(hf_root, encoding="utf-8", xml_declaration=True)

    if strip_template_notes:
        _strip_ooxml_comments_from_parts(parts, doc_root)

    _register_word_ns()
    parts["word/document.xml"] = ET.tostring(doc_root, encoding="utf-8", xml_declaration=True)

    out_buf = io.BytesIO()
    with zipfile.ZipFile(out_buf, "w", zipfile.ZIP_DEFLATED) as zout:
        for name, data in parts.items():
            zout.writestr(name, data)
    return out_buf.getvalue()
