"""Orquestador principal PimsTemplateEngine (3 capas + versionado inmutable + SHA-256)."""

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from .docx_renderer import render_docx_bytes
from .manifest import get_templates_root, get_template_by_slug
from .md_renderer import render_md_text
from .scanner import compute_completeness, compute_sha256, scan_ooxml_comments, scan_placeholders
from .xlsx_renderer import render_xlsx_bytes


DEFAULT_UNSA_PROFILE: Dict[str, Any] = {
    "tenant_slug": "unsa",
    "org_name": "Universidad Nacional de San Agustín de Arequipa (UNSA)",
    "ruc_or_tax_id": "20163646499",
    "legal_address": "Calle Santa Catalina N.º 117, Cercado de Arequipa, Perú",
    "logo_path": "Escudo Institucional de la Universidad Nacional de San Agustín de Arequipa (UNSA)",
    "pims_role_profile": "CONTROLLER",
    "dpo_name": "[Pendiente de designación formal por Resolución Rectoral]",
    "dpo_title": "Oficial de Datos Personales (ODP)",
    "dpo_email": "odp@unsa.edu.pe",
    "dpo_formal_status": "PENDIENTE_ROF",
    "top_management_title": "Rector de la UNSA (01.03 Rectorado)",
    "top_management_name": "Dr. Richar Paredes Orue",
    "supervisory_authority": "Autoridad Nacional de Protección de Datos Personales (ANPDP — MINJUSDH)",
}


def build_placeholder_replacements(
    org_profile: Dict[str, Any],
    instance_vars: Optional[Dict[str, Any]] = None,
    template_meta: Optional[Dict[str, Any]] = None,
) -> Dict[str, str]:
    org = {**DEFAULT_UNSA_PROFILE, **(org_profile or {})}
    iv = instance_vars or {}
    now_str = iv.get("fecha") or datetime.now(timezone.utc).strftime("%d-%m-%Y")
    ver_str = str(iv.get("version") or "1.0")
    conf_str = str(iv.get("nivel_confidencialidad") or "Uso Interno")
    code_str = str(iv.get("instance_code") or (template_meta or {}).get("template_code") or "UNSA-PIMS-DOC-001")
    creator = str(iv.get("creado_por") or f"{org.get('dpo_title')} / Equipo PIMS UNSA")
    approver = str(iv.get("aprobado_por") or f"{org.get('top_management_name')} — {org.get('top_management_title')}")

    reps = {
        "[nombre de la organización]": str(org["org_name"]),
        "[nombre de organización]": str(org["org_name"]),
        "[logo de la organización]": str(org.get("logo_path") or org["org_name"]),
        "[nivel de confidencialidad]": conf_str,
        "[versión]": ver_str,
        "[fecha]": now_str,
        "[DD-MM-AAAA]": now_str,
        "[código del documento]": code_str,
        "[Delegado de Protección de Datos / DPO]": f"{org.get('dpo_title')} ({org.get('dpo_email')})",
        "[cargo / DPO]": str(org.get("dpo_title")),
        "[cargo del responsable]": str(org.get("dpo_title")),
        "[alta dirección]": str(org.get("top_management_title")),
        "[cargo del aprobador]": str(org.get("top_management_title")),
        "[nombre del aprobador]": str(org.get("top_management_name")),
        "[nombre y cargo]": creator,
        "[cargo]": str(org.get("dpo_title")),
        "[nombre]": str(org.get("top_management_name")),
        "[3 años / plazo legal aplicable]": "5 años (plazo de prescripción administrativa Ley N.º 29733)",
    }
    for k, v in (iv.get("custom_vars") or {}).items():
        reps[str(k)] = str(v)
    return reps


class PimsTemplateEngine:
    def __init__(self, instances_root: Optional[Path] = None):
        self.templates_root = get_templates_root()
        self.instances_root = Path(instances_root) if instances_root else (
            self.templates_root.parents[2] / "apps" / "gestitel" / "server" / "public" / "media" / "documents" / "instances"
        )

    def instantiate(
        self,
        template_slug: str,
        org_profile: Dict[str, Any],
        instance_code: str,
        version: str = "1.0",
        status: str = "B",
        custom_vars: Optional[Dict[str, str]] = None,
        dynamic_tables: Optional[List[Dict[str, Any]]] = None,
        xlsx_rows: Optional[List[List[Any]]] = None,
        strip_template_notes: Optional[bool] = None,
        persist_files: bool = True,
    ) -> Dict[str, Any]:
        tpl = get_template_by_slug(template_slug)
        if not tpl:
            raise ValueError(f"Plantilla no encontrada: {template_slug}")

        strip_notes = (status == "V") if strip_template_notes is None else bool(strip_template_notes)
        tenant = (org_profile or {}).get("tenant_slug") or "unsa"

        office_src = self.templates_root / tpl["source_office_path"]
        md_src = self.templates_root / tpl["source_md_path"]
        src_office_bytes = office_src.read_bytes()
        src_md_text = md_src.read_text(encoding="utf-8")

        iv = {
            "instance_code": instance_code,
            "version": version,
            "fecha": (custom_vars or {}).get("[DD-MM-AAAA]") or datetime.now(timezone.utc).strftime("%d-%m-%Y"),
            "creado_por": (custom_vars or {}).get("[nombre y cargo]") or "Equipo Técnico PIMS UNSA",
            "aprobado_por": (custom_vars or {}).get("[nombre del aprobador]") or DEFAULT_UNSA_PROFILE["top_management_name"],
            "nivel_confidencialidad": (custom_vars or {}).get("[nivel de confidencialidad]") or "Uso Interno",
            "history_summary": f"Instanciación desde {tpl['template_code']} ({tpl['slug']}) en estado '{status}'.",
            "custom_vars": custom_vars or {},
        }
        replacements = build_placeholder_replacements(org_profile, iv, tpl)

        fmt = tpl["file_format"]
        if fmt == "docx":
            out_office_bytes = render_docx_bytes(
                src_office_bytes,
                replacements=replacements,
                instance_vars=iv,
                dynamic_tables=dynamic_tables,
                status=status,
                strip_template_notes=strip_notes,
            )
        else:
            out_office_bytes = render_xlsx_bytes(
                src_office_bytes,
                replacements=replacements,
                excel_spec=tpl.get("excel_spec") or {},
                data_rows=xlsx_rows,
                strip_template_notes=strip_notes,
            )

        out_md = render_md_text(
            src_md_text,
            replacements=replacements,
            status=status,
            strip_template_notes=strip_notes,
        )

        unresolved = scan_placeholders(out_md)
        completeness = compute_completeness(tpl.get("placeholder_schema") or [], unresolved)
        comments_info = scan_ooxml_comments(out_office_bytes, fmt, out_md)
        office_sha = compute_sha256(out_office_bytes)

        saved_office_path = None
        saved_md_path = None
        if persist_files:
            ver_dir = self.instances_root / tenant / instance_code / f"v{version}"
            ver_dir.mkdir(parents=True, exist_ok=True)
            off_file = ver_dir / f"{instance_code}_v{version}.{fmt}"
            md_file = ver_dir / f"{instance_code}_v{version}.md"
            off_file.write_bytes(out_office_bytes)
            md_file.write_text(out_md, encoding="utf-8")
            saved_office_path = str(off_file)
            saved_md_path = str(md_file)

        return {
            "template_id": tpl["id"],
            "template_code": tpl["template_code"],
            "slug": tpl["slug"],
            "instance_code": instance_code,
            "version": version,
            "status": status,
            "file_format": fmt,
            "office_bytes": out_office_bytes,
            "office_file_path": saved_office_path,
            "md_file_path": saved_md_path,
            "office_file_sha256": office_sha,
            "rendered_md_content": out_md,
            "resolved_variables": replacements,
            "unresolved_placeholders": unresolved,
            "completeness_pct": completeness,
            "comments_check": comments_info,
        }


def instantiate_template(
    slug: str,
    context: Optional[Dict[str, Any]] = None,
    output_dir: Optional[str] = None,
    templates_root: Optional[str] = None,
    strip_template_notes: bool = False,
    status: str = "B",
    instance_code: Optional[str] = None,
) -> Dict[str, Any]:
    """Convenience wrapper around PimsTemplateEngine.instantiate() returning JSON-serializable metadata."""
    import os
    if templates_root:
        os.environ["PIMS_TEMPLATES_ROOT"] = str(templates_root)
    engine = PimsTemplateEngine(instances_root=Path(output_dir) if output_dir else None)
    org_profile = {**DEFAULT_UNSA_PROFILE, **(context or {})}
    code = instance_code or f"UNSA-{slug.upper()}"
    res = engine.instantiate(
        template_slug=slug,
        org_profile=org_profile,
        instance_code=code,
        status=status,
        custom_vars=context or {},
        strip_template_notes=strip_template_notes,
        persist_files=True,
    )
    res.pop("office_bytes", None)
    res["output_path"] = res.get("office_file_path")
    res["placeholder_count"] = len(res.get("unresolved_placeholders") or [])
    return res
