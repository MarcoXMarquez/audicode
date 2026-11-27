"""Cargador y consultor de template_manifest.json (SSOT de las 39 plantillas)."""

import json
import os
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional


def get_monorepo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def get_templates_root() -> Path:
    env_root = os.getenv("PIMS_TEMPLATES_ROOT")
    if env_root and Path(env_root).exists():
        return Path(env_root)
    return get_monorepo_root() / "docs" / "templates" / "iso-27701-2025"


@lru_cache(maxsize=2)
def _load_manifest_cached(manifest_path_str: str) -> Dict[str, Any]:
    return json.loads(Path(manifest_path_str).read_text(encoding="utf-8"))


def load_manifest(templates_root_or_force: Any = False, force_reload: bool = False) -> Dict[str, Any]:
    if isinstance(templates_root_or_force, bool):
        force = templates_root_or_force or force_reload
        root = get_templates_root()
    elif templates_root_or_force:
        force = force_reload
        root = Path(templates_root_or_force)
    else:
        force = force_reload
        root = get_templates_root()
    m_path = root / "template_manifest.json"
    if force:
        _load_manifest_cached.cache_clear()
    return _load_manifest_cached(str(m_path))


def get_template_by_slug(slug_or_code: str) -> Optional[Dict[str, Any]]:
    key = (slug_or_code or "").strip()
    for tpl in load_manifest().get("templates", []):
        if tpl["slug"] == key or tpl["template_code"] == key or str(tpl["id"]) == key:
            return tpl
    return None


def filter_templates(
    role: Optional[str] = None,
    tier: Optional[str] = None,
    module: Optional[str] = None,
    clause: Optional[str] = None,
    control: Optional[str] = None,
    mandatory_only: bool = False,
) -> List[Dict[str, Any]]:
    items = load_manifest().get("templates", [])
    out = []
    role_up = (role or "").upper().strip()
    for t in items:
        if role_up in ("CONTROLLER", "C") and t["pims_role"] not in ("A", "C"):
            continue
        if role_up in ("PROCESSOR", "P") and t["pims_role"] not in ("A", "P"):
            continue
        if tier and t["tier"].upper() != tier.upper().strip():
            continue
        if module and t["gestitel_module"] != module.strip():
            continue
        if clause and not any(clause.strip() in c for c in t.get("iso_clauses", [])):
            continue
        if control and not any(control.strip() in c for c in t.get("annex_a_controls", [])):
            continue
        if mandatory_only and not t.get("is_mandatory_iso"):
            continue
        out.append(t)
    return out
