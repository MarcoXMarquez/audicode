"""FastAPI router para el catálogo de 39 plantillas ISO/IEC 27701:2025, instancias, roadmap y PDCA."""

import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, File, HTTPException, Query, Request, Response, UploadFile
from fastapi.responses import FileResponse

from app.config import settings
from app.core.pims_engine import (
    PimsTemplateEngine,
    compile_management_review_inputs,
    export_pims_xlsx,
    filter_templates,
    get_template_by_slug,
    get_templates_root,
    import_pims_xlsx,
    load_manifest,
    scan_ooxml_comments,
    scan_placeholders,
)
from app.core.state import state
from app.repository import DocumentRepo
from app.repository.pims_templates_repo import (
    DocumentVersionRepo,
    KpiResultRepo,
    OrgProfileRepo,
    PimsTemplateRepo,
    PrivacyObjectiveRepo,
    TemplateInstanceRepo,
)

router = APIRouter(tags=["pims_templates"])

ROADMAP_15_STEPS = [
    (1, "Inicio y Plan del Proyecto PIMS", ["tpl-project-plan", "tpl-impl-diagram"]),
    (2, "Contexto, Roles y Partes Interesadas (4.1–4.2)", ["tpl-context-proc", "tpl-context-roles-matrix", "tpl-legal-reqs-list"]),
    (3, "Alcance del PIMS (4.3)", ["tpl-pims-scope"]),
    (4, "Política de Privacidad y Liderazgo (5.1–5.3)", ["tpl-privacy-policy"]),
    (5, "Control de Documentos y Registros (7.5)", ["tpl-doc-control-proc", "tpl-blank-pims"]),
    (6, "Metodología y Evaluación de Riesgos PIMS (6.1.2)", ["tpl-risk-methodology", "tpl-risk-eval-xlsx"]),
    (7, "Tratamiento de Riesgos y SoA (6.1.3)", ["tpl-risk-treat-xlsx", "tpl-risk-report", "tpl-soa-full", "tpl-soa-controller", "tpl-soa-processor", "tpl-risk-treat-plan"]),
    (8, "ROPA Controller y ROPA Processor (A.1.2.9 / A.2.2.7)", ["tpl-ropa-controller", "tpl-ropa-processor"]),
    (9, "EIPD / DPIA de Alto Riesgo (A.1.2.6)", ["tpl-eipd-dpia"]),
    (10, "Consentimiento y Aviso de Privacidad (A.1.2.4–A.1.3.4)", ["tpl-consent-notice"]),
    (11, "Derechos ARCO / DSAR y Asistencia Processor (A.1.3.5–11)", ["tpl-arco-dsar", "tpl-processor-assist"]),
    (12, "Acuerdos DPA y Transferencias Internacionales (A.1.2.7 / A.1.5)", ["tpl-dpa-subprocessors", "tpl-transfers-disclosures"]),
    (13, "Seguridad PII, Brechas y Capacitación (A.3 / 7.2)", ["tpl-infosec-program", "tpl-pii-breach", "tpl-training-plan"]),
    (14, "Objetivos, KPIs y Gestión de Cambios (6.2 / 6.3 / 9.1)", ["tpl-objectives-kpis", "tpl-comm-changes"]),
    (15, "Auditoría Interna, Revisión Dirección y Mejora (9.2–10.2)", ["tpl-audit-proc", "tpl-audit-program", "tpl-audit-report", "tpl-audit-check-full", "tpl-audit-check-ctrl", "tpl-audit-check-proc", "tpl-mgmt-review-minutes", "tpl-corrective-proc", "tpl-corrective-form"]),
]


@router.get("/api/organization-profile/")
async def get_org_profile(tenant: str = "unsa"):
    prof = OrgProfileRepo.get(tenant)
    if not prof:
        prof = OrgProfileRepo.upsert({"tenant_slug": tenant})
    return prof


@router.put("/api/organization-profile/")
async def update_org_profile(req: Request):
    data = await req.json()
    return OrgProfileRepo.upsert(data)


@router.get("/api/pims-templates/")
async def list_pims_templates(
    role: Optional[str] = None,
    tier: Optional[str] = None,
    module: Optional[str] = None,
    clause: Optional[str] = None,
    control: Optional[str] = None,
    mandatory_only: bool = False,
):
    templates = filter_templates(
        role=role,
        tier=tier,
        module=module,
        clause=clause,
        control=control,
        mandatory_only=mandatory_only,
    )
    instances = TemplateInstanceRepo.list_all()
    by_tpl: Dict[int, List[Dict[str, Any]]] = {}
    for inst in instances:
        tid = inst.get("template_id")
        if tid:
            by_tpl.setdefault(int(tid), []).append(
                {
                    "id": inst.get("id"),
                    "instance_code": inst.get("instance_code"),
                    "status": inst.get("status"),
                    "version": inst.get("version"),
                    "completeness_pct": inst.get("completeness_pct"),
                }
            )
    enriched = []
    for t in templates:
        item = dict(t)
        item["instances"] = by_tpl.get(t["id"], [])
        item["instances_count"] = len(item["instances"])
        enriched.append(item)
    return {
        "total": len(enriched),
        "role_profiles": load_manifest().get("role_profiles", {}),
        "templates": enriched,
    }


@router.get("/api/pims-templates/{slug}/preview/")
async def preview_pims_template(slug: str):
    tpl = get_template_by_slug(slug)
    if not tpl:
        raise HTTPException(status_code=404, detail=f"Plantilla no encontrada: {slug}")
    md_path = get_templates_root() / tpl["source_md_path"]
    if not md_path.exists():
        raise HTTPException(status_code=404, detail="Espejo Markdown no encontrado")
    return {
        "template": tpl,
        "content_md": md_path.read_text(encoding="utf-8"),
        "placeholders": tpl.get("placeholder_schema", []),
    }


@router.get("/api/pims-templates/{slug}/download-blank/")
async def download_blank_template(slug: str):
    tpl = get_template_by_slug(slug)
    if not tpl:
        raise HTTPException(status_code=404, detail=f"Plantilla no encontrada: {slug}")
    office_path = get_templates_root() / tpl["source_office_path"]
    if not office_path.exists():
        raise HTTPException(status_code=404, detail="Archivo maestro no encontrado")
    media_type = (
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        if tpl["file_format"] == "docx"
        else "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    return FileResponse(str(office_path), media_type=media_type, filename=office_path.name)


@router.post("/api/pims-templates/{slug}/instantiate/")
async def instantiate_pims_template(slug: str, req: Request):
    body = await req.json()
    tpl = get_template_by_slug(slug)
    if not tpl:
        raise HTTPException(status_code=404, detail=f"Plantilla no encontrada: {slug}")

    tenant = body.get("tenant_slug") or "unsa"
    org = OrgProfileRepo.get(tenant) or OrgProfileRepo.upsert({"tenant_slug": tenant})
    existing_all = TemplateInstanceRepo.list_all()
    next_num = len(existing_all) + 1
    instance_code = body.get("instance_code") or f"UNSA-{tpl['template_code']}-{next_num:03d}"
    version = str(body.get("version") or "1.0")
    status = "B"  # Siempre nace en Borrador (Regla Riesgo #5 / SK-C06)

    engine = PimsTemplateEngine(instances_root=Path(settings.PIMS_INSTANCES_DIR))
    rendered = engine.instantiate(
        template_slug=tpl["slug"],
        org_profile=org,
        instance_code=instance_code,
        version=version,
        status=status,
        custom_vars=body.get("custom_vars") or {},
        dynamic_tables=body.get("dynamic_tables"),
        xlsx_rows=body.get("xlsx_rows"),
        strip_template_notes=False,
        persist_files=True,
    )

    doc_res = DocumentRepo.upsert_by_code(
        {
            "code": instance_code,
            "current_version": float(version) if version.replace(".", "", 1).isdigit() else 1.0,
            "name": f"{tpl['title']} ({org['org_name']})",
            "category": tpl.get("folder_group") or "PIMS",
            "status": "B",
            "responsible": org.get("dpo_title") or "ODP UNSA",
        }
    )
    doc_id = doc_res.get("id") if doc_res else None
    if doc_id:
        DocumentVersionRepo.create_version(
            doc_id=doc_id,
            version_number=version,
            change_summary=f"Instanciación borrador desde {tpl['template_code']}",
            created_by="pims_template_engine",
            file_path=rendered["office_file_path"] or "",
            sha256_hash=rendered["office_file_sha256"],
        )

    saved = TemplateInstanceRepo.upsert(
        {
            "template_id": tpl["id"],
            "document_id": doc_id,
            "org_profile_id": org.get("id") or 1,
            "instance_code": instance_code,
            "version": float(version) if version.replace(".", "", 1).isdigit() else 1.0,
            "status": status,
            "pims_role_applied": org.get("pims_role_profile") or "CONTROLLER",
            "resolved_variables": rendered["resolved_variables"],
            "unresolved_placeholders": rendered["unresolved_placeholders"],
            "completeness_pct": rendered["completeness_pct"],
            "rendered_md_content": rendered["rendered_md_content"],
            "office_file_path": rendered["office_file_path"],
            "office_file_sha256": rendered["office_file_sha256"],
        }
    )
    return {
        "success": True,
        "instance": saved,
        "comments_check": rendered["comments_check"],
    }


@router.get("/api/pims-instances/")
async def list_pims_instances():
    items = TemplateInstanceRepo.list_all()
    return {"total": len(items), "instances": items}


@router.get("/api/pims-instances/{instance_id}/")
async def get_pims_instance(instance_id: int):
    inst = TemplateInstanceRepo.get_by_id(instance_id)
    if not inst:
        raise HTTPException(status_code=404, detail="Instancia no encontrada")
    return inst


@router.get("/api/pims-instances/{instance_id}/download/")
async def download_pims_instance(instance_id: int):
    inst = TemplateInstanceRepo.get_by_id(instance_id)
    if not inst or not inst.get("office_file_path") or not os.path.exists(inst["office_file_path"]):
        raise HTTPException(status_code=404, detail="Archivo de instancia no encontrado")
    fp = Path(inst["office_file_path"])
    media_type = (
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        if fp.suffix == ".docx"
        else "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    return FileResponse(str(fp), media_type=media_type, filename=fp.name)


@router.patch("/api/pims-instances/{instance_id}/")
async def patch_pims_instance(instance_id: int, req: Request):
    inst = TemplateInstanceRepo.get_by_id(instance_id)
    if not inst:
        raise HTTPException(status_code=404, detail="Instancia no encontrada")
    patch = await req.json()
    tpl = get_template_by_slug(str(inst["template_id"]))
    org = OrgProfileRepo.get("unsa") or {}
    merged_vars = dict(inst.get("resolved_variables") or {})
    for k, v in (patch.get("custom_vars") or {}).items():
        merged_vars[k] = v

    engine = PimsTemplateEngine(instances_root=Path(settings.PIMS_INSTANCES_DIR))
    new_ver = str(patch.get("version") or inst.get("version") or "1.0")
    new_status = str(patch.get("status") or inst.get("status") or "B")[:1].upper()
    rendered = engine.instantiate(
        template_slug=tpl["slug"],
        org_profile=org,
        instance_code=inst["instance_code"],
        version=new_ver,
        status=new_status,
        custom_vars=patch.get("custom_vars") or {},
        strip_template_notes=(new_status == "V"),
        persist_files=True,
    )
    updated = TemplateInstanceRepo.upsert(
        {
            **inst,
            "version": float(new_ver) if new_ver.replace(".", "", 1).isdigit() else 1.0,
            "status": new_status,
            "resolved_variables": merged_vars,
            "unresolved_placeholders": rendered["unresolved_placeholders"],
            "completeness_pct": rendered["completeness_pct"],
            "rendered_md_content": rendered["rendered_md_content"],
            "office_file_path": rendered["office_file_path"],
            "office_file_sha256": rendered["office_file_sha256"],
        }
    )
    return {"success": True, "instance": updated}


@router.post("/api/pims-instances/{instance_id}/sync-from-db/")
async def sync_instance_from_db(instance_id: int):
    inst = TemplateInstanceRepo.get_by_id(instance_id)
    if not inst:
        raise HTTPException(status_code=404, detail="Instancia no encontrada")
    tpl = get_template_by_slug(str(inst["template_id"]))
    org = OrgProfileRepo.get("unsa") or {}
    dynamic_tables = None
    xlsx_rows = None
    if tpl["slug"] == "tpl-consent-notice":
        rows = [
            [
                c.get("consent_code", ""), c.get("data_subject_id", ""), c.get("purpose", "")[:60],
                c.get("privacy_notice_version", ""), c.get("status", ""), c.get("granted_at", ""),
                c.get("capture_method", ""), c.get("evidence_hash", "")[:16], "", "ODP UNSA",
            ]
            for c in state.consents_db[:10]
        ]
        dynamic_tables = [{"header_match": "id evidencia", "rows": rows}]
    elif tpl["slug"] == "tpl-ropa-controller":
        xlsx_rows = [
            [p.get("code"), p.get("name"), p.get("responsible"), p.get("objective"), p.get("legal_basis") or "Art. 14 / Art. 13"]
            for p in state.processes_db[:20]
        ]

    engine = PimsTemplateEngine(instances_root=Path(settings.PIMS_INSTANCES_DIR))
    rendered = engine.instantiate(
        template_slug=tpl["slug"],
        org_profile=org,
        instance_code=inst["instance_code"],
        version=str(inst.get("version") or "1.0"),
        status=inst.get("status") or "B",
        dynamic_tables=dynamic_tables,
        xlsx_rows=xlsx_rows,
        strip_template_notes=(inst.get("status") == "V"),
        persist_files=True,
    )
    updated = TemplateInstanceRepo.upsert(
        {
            **inst,
            "unresolved_placeholders": rendered["unresolved_placeholders"],
            "completeness_pct": rendered["completeness_pct"],
            "rendered_md_content": rendered["rendered_md_content"],
            "office_file_path": rendered["office_file_path"],
            "office_file_sha256": rendered["office_file_sha256"],
        }
    )
    return {"success": True, "instance": updated}


@router.post("/api/pims-instances/{instance_id}/approve/")
async def approve_pims_instance(instance_id: int, req: Request = None):
    inst = TemplateInstanceRepo.get_by_id(instance_id)
    if not inst:
        raise HTTPException(status_code=404, detail="Instancia no encontrada")
    body = {}
    if req is not None:
        try:
            body = await req.json()
        except Exception:
            body = {}

    unresolved = inst.get("unresolved_placeholders") or []
    if unresolved and not body.get("force_with_justification"):
        raise HTTPException(
            status_code=422,
            detail={
                "rule_id": "R-023",
                "message": "Bloqueo de aprobación a Vigente ('V'): existen placeholders [corchetes] sin resolver.",
                "unresolved_placeholders": unresolved,
            },
        )
    if inst.get("last_audit_verdict") == "BLOQUEADO" and not body.get("force_with_justification"):
        raise HTTPException(
            status_code=422,
            detail={
                "rule_id": "R-018",
                "message": "El dictamen forense de AudiCode es BLOQUEADO; subsane las brechas antes de aprobar.",
            },
        )

    tpl = get_template_by_slug(str(inst["template_id"]))
    org = OrgProfileRepo.get("unsa") or {}
    engine = PimsTemplateEngine(instances_root=Path(settings.PIMS_INSTANCES_DIR))
    rendered = engine.instantiate(
        template_slug=tpl["slug"],
        org_profile=org,
        instance_code=inst["instance_code"],
        version=str(inst.get("version") or "1.0"),
        status="V",
        custom_vars=body.get("custom_vars") or {},
        strip_template_notes=True,  # Depura comentarios OOXML y notas [^cN] al pasar a 'V'
        persist_files=True,
    )
    if rendered["comments_check"]["has_residual_notes"]:
        raise HTTPException(status_code=500, detail="Error interno: persistieron notas residuales tras strip_template_notes=True")

    if inst.get("document_id"):
        DocumentRepo.update(
            int(inst["document_id"]),
            {"status": "V", "approved_at": datetime.now(timezone.utc).isoformat()},
        )
        DocumentVersionRepo.create_version(
            doc_id=int(inst["document_id"]),
            version_number=str(inst.get("version") or "1.0"),
            change_summary="Aprobación formal a estado Vigente ('V') sin notas guía residuales (R-023 OK)",
            created_by=body.get("approved_by") or "Rectorado / ODP UNSA",
            file_path=rendered["office_file_path"] or "",
            sha256_hash=rendered["office_file_sha256"],
        )

    updated = TemplateInstanceRepo.upsert(
        {
            **inst,
            "status": "V",
            "unresolved_placeholders": rendered["unresolved_placeholders"],
            "completeness_pct": rendered["completeness_pct"],
            "rendered_md_content": rendered["rendered_md_content"],
            "office_file_path": rendered["office_file_path"],
            "office_file_sha256": rendered["office_file_sha256"],
        }
    )
    return {
        "success": True,
        "instance": updated,
        "comments_check": rendered["comments_check"],
    }


@router.get("/api/pims-templates/excel/{slug}/export/")
async def export_pims_excel_endpoint(slug: str):
    org = OrgProfileRepo.get("unsa") or {}
    rows = None
    if slug == "tpl-ropa-controller":
        rows = [[p.get("code"), p.get("name"), p.get("responsible"), p.get("objective")] for p in state.processes_db]
    res = export_pims_xlsx(slug, rows=rows, org_profile=org)
    return Response(
        content=res["xlsx_bytes"],
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{slug}_unsa.xlsx"'},
    )


@router.post("/api/pims-templates/excel/{slug}/import/")
async def import_pims_excel_endpoint(slug: str, file: UploadFile = File(...)):
    content = await file.read()
    res = import_pims_xlsx(slug, content)
    return {"success": True, **{k: v for k, v in res.items() if k != "records"}, "sample_records": res["records"][:5]}


@router.get("/api/pims-roadmap/")
async def get_pims_roadmap():
    instances = TemplateInstanceRepo.list_all()
    by_slug: Dict[str, List[Dict[str, Any]]] = {}
    for inst in instances:
        tpl = get_template_by_slug(str(inst.get("template_id")))
        if tpl:
            by_slug.setdefault(tpl["slug"], []).append(inst)

    steps = []
    for step_num, title, slugs in ROADMAP_15_STEPS:
        statuses = []
        for s in slugs:
            for i in by_slug.get(s, []):
                statuses.append(i.get("status", "B"))
        if any(st == "V" for st in statuses) and all(st == "V" for st in statuses):
            step_status = "Vigente"
        elif statuses:
            step_status = "En Progreso (" + ("R" if "R" in statuses else "B") + ")"
        else:
            step_status = "Sin Instanciar"
        steps.append({"step": step_num, "title": title, "template_slugs": slugs, "instances_count": len(statuses), "status": step_status})
    return {"total_steps": 15, "steps": steps}


@router.post("/api/pims-pdca/management-review/")
async def generate_management_review_minutes(req: Request):
    body = await req.json()
    inputs = compile_management_review_inputs(
        kpis=KpiResultRepo.list_all(),
        findings=body.get("findings") or [],
        changes=body.get("changes") or [],
    )
    org = OrgProfileRepo.get("unsa") or {}
    engine = PimsTemplateEngine(instances_root=Path(settings.PIMS_INSTANCES_DIR))
    inst_code = body.get("instance_code") or f"UNSA-MINUTA-93-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M')}"
    rendered = engine.instantiate(
        template_slug="tpl-mgmt-review-minutes",
        org_profile=org,
        instance_code=inst_code,
        version="1.0",
        status="B",
        custom_vars={
            "[DD-MM-AAAA]": inputs["review_date"],
            "[nombre y cargo]": "Comité Técnico PIMS / ODP UNSA",
        },
        persist_files=True,
    )
    saved = TemplateInstanceRepo.upsert(
        {
            "template_id": rendered["template_id"],
            "instance_code": inst_code,
            "version": 1.0,
            "status": "B",
            "pims_role_applied": org.get("pims_role_profile") or "CONTROLLER",
            "resolved_variables": rendered["resolved_variables"],
            "unresolved_placeholders": rendered["unresolved_placeholders"],
            "completeness_pct": rendered["completeness_pct"],
            "rendered_md_content": rendered["rendered_md_content"],
            "office_file_path": rendered["office_file_path"],
            "office_file_sha256": rendered["office_file_sha256"],
        }
    )
    return {"success": True, "inputs_9_3_2": inputs, "instance": saved}


@router.post("/api/pims-pdca/corrective-action/")
async def create_corrective_action_form(req: Request):
    body = await req.json()
    org = OrgProfileRepo.get("unsa") or {}
    engine = PimsTemplateEngine(instances_root=Path(settings.PIMS_INSTANCES_DIR))
    inst_code = body.get("instance_code") or f"UNSA-NC-102-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M')}"
    rendered = engine.instantiate(
        template_slug="tpl-corrective-form",
        org_profile=org,
        instance_code=inst_code,
        version="1.0",
        status="B",
        custom_vars={"[nombre y cargo]": body.get("responsible") or "ODP / Propietario de Proceso UNSA"},
        persist_files=True,
    )
    saved = TemplateInstanceRepo.upsert(
        {
            "template_id": rendered["template_id"],
            "instance_code": inst_code,
            "version": 1.0,
            "status": "B",
            "pims_role_applied": org.get("pims_role_profile") or "CONTROLLER",
            "resolved_variables": rendered["resolved_variables"],
            "unresolved_placeholders": rendered["unresolved_placeholders"],
            "completeness_pct": rendered["completeness_pct"],
            "rendered_md_content": rendered["rendered_md_content"],
            "office_file_path": rendered["office_file_path"],
            "office_file_sha256": rendered["office_file_sha256"],
        }
    )
    return {"success": True, "finding_ref": body.get("finding_ref"), "instance": saved}
