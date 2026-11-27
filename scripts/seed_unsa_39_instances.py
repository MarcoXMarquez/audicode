"""Seeds all 39 UNSA PIMS instances into GESTITEL (9 docs/pims-unsa in 'R', 30 generated in 'B', 0 fake 'V')."""

import os
import sys
from pathlib import Path

MONOREPO_ROOT = Path(__file__).resolve().parents[1]
GESTITEL_SERVER = MONOREPO_ROOT / "apps" / "gestitel" / "server"
PACKAGES_DIR = MONOREPO_ROOT / "packages"
for p in (str(GESTITEL_SERVER), str(PACKAGES_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from app.config import settings  # noqa: E402
from app.core.pims_engine import (  # noqa: E402
    PimsTemplateEngine,
    load_manifest,
    scan_unfilled_placeholders,
)
from app.repository.pims_templates_repo import (  # noqa: E402
    OrgProfileRepo,
    PimsTemplateRepo,
    TemplateInstanceRepo,
)


def seed_all_39_unsa() -> dict:
    manifest = load_manifest(settings.PIMS_TEMPLATES_ROOT)
    templates = manifest.get("templates", [])
    PimsTemplateRepo.upsert_many(templates)

    profile = OrgProfileRepo.get("unsa")
    if not profile:
        profile = OrgProfileRepo.upsert({
            "tenant_slug": "unsa",
            "org_name": "Universidad Nacional de San Agustín de Arequipa (UNSA)",
            "short_name": "UNSA",
            "ruc": "20163646499",
            "address": "Calle Santa Catalina N.º 117, Cercado, Arequipa, Perú",
            "dpo_name": "Marco Márquez (DPO UNSA)",
            "dpo_email": "dpd@unsa.edu.pe",
            "pims_role": "BOTH",
            "jurisdiction": "Perú — Ley N.º 29733 y D.S. N.º 016-2024-JUS",
            "scope_description": "Sistema de Gestión de Información de Privacidad (PIMS) de la UNSA.",
        })

    unsa_dir = Path(settings.PIMS_UNSA_DIR)
    unsa_files = sorted(
        f for f in unsa_dir.iterdir()
        if f.is_file() and f.suffix.lower() in (".docx", ".xlsx") and not f.name.startswith("~$")
    ) if unsa_dir.is_dir() else []

    # Match the 9 existing UNSA files to their corresponding templates
    by_slug = {t["slug"]: t for t in templates}
    matched_slugs = {}
    used_slugs = set()
    for fpath in unsa_files:
        stem_low = fpath.stem.lower()
        chosen = None
        for t in templates:
            if t["slug"] in used_slugs:
                continue
            src_stem = Path(t["source_office_path"]).stem.lower()
            if src_stem.replace("_es", "") in stem_low or stem_low.replace("_unsa", "") in src_stem:
                chosen = t
                break
        if not chosen:
            # Fallback match by keyword
            kw_map = {
                "politica": "tpl-pims-policy",
                "plan_de_proyecto": "tpl-project-plan",
                "alcance": "tpl-pims-scope",
                "dpa": "tpl-dpa-template",
                "aviso": "tpl-privacy-notice",
                "consentimiento": "tpl-consent-register",
                "brecha": "tpl-breach-procedure",
                "arco": "tpl-dsr-procedure",
                "rat": "tpl-ropa-register",
                "ropa": "tpl-ropa-register",
            }
            for kw, slug_cand in kw_map.items():
                if kw in stem_low and slug_cand in by_slug and slug_cand not in used_slugs:
                    chosen = by_slug[slug_cand]
                    break
        if not chosen:
            chosen = next(t for t in templates if t["slug"] not in used_slugs)
        used_slugs.add(chosen["slug"])
        matched_slugs[chosen["slug"]] = fpath

    engine = PimsTemplateEngine(instances_root=Path(settings.PIMS_INSTANCES_DIR))
    r_count = 0
    b_count = 0

    for t in templates:
        slug = t["slug"]
        code = f"UNSA-27701-{int(t['id']):02d}"
        if slug in matched_slugs:
            fpath = matched_slugs[slug]
            scan = scan_unfilled_placeholders(str(fpath))
            TemplateInstanceRepo.upsert({
                "template_id": t["id"],
                "instance_code": code,
                "status": "R",
                "version": 1.0,
                "pims_role_applied": "CONTROLLER",
                "unresolved_placeholders": scan.get("placeholders", []),
                "completeness_pct": 0.0 if scan.get("count", 0) > 0 else 100.0,
                "office_file_path": str(fpath),
            })
            r_count += 1
        else:
            res = engine.instantiate(
                template_slug=slug,
                org_profile=profile,
                instance_code=code,
                version="0.1",
                status="B",
                strip_template_notes=False,
                persist_files=True,
            )
            TemplateInstanceRepo.upsert({
                "template_id": t["id"],
                "instance_code": code,
                "status": "B",
                "version": 0.1,
                "pims_role_applied": "CONTROLLER",
                "resolved_variables": res.get("resolved_variables") or {},
                "unresolved_placeholders": res.get("unresolved_placeholders") or [],
                "completeness_pct": float(res.get("completeness_pct") or 0.0),
                "rendered_md_content": res.get("rendered_md_content") or "",
                "office_file_path": res.get("office_file_path") or "",
                "office_file_sha256": res.get("office_file_sha256") or "",
            })
            b_count += 1

    all_inst = TemplateInstanceRepo.list_all()
    return {"total": len(all_inst), "R": r_count, "B": b_count, "V": sum(1 for i in all_inst if i.get("status") == "V")}


if __name__ == "__main__":
    summary = seed_all_39_unsa()
    print("UNSA 39/39 Seeder Summary:", summary)
