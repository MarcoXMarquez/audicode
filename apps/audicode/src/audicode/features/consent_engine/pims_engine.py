"""Puente de importación hacia packages/pims_template_engine desde AudiCode."""

import sys
from pathlib import Path

_MONOREPO_ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / "packages" / "pims_template_engine").is_dir()),
    Path("/app"),
)
_PACKAGES_DIR = _MONOREPO_ROOT / "packages"
if str(_PACKAGES_DIR) not in sys.path:
    sys.path.insert(0, str(_PACKAGES_DIR))

from pims_template_engine.engine import DEFAULT_UNSA_PROFILE  # noqa: E402, F401
from pims_template_engine import (  # noqa: E402, F401
    PimsTemplateEngine,
    compute_completeness,
    compute_sha256,
    export_records_to_workbook,
    filter_templates,
    generate_soa_workbook,
    get_template_by_slug,
    get_templates_root,
    import_records_from_workbook,
    instantiate_template,
    load_manifest,
    scan_ooxml_comments,
    scan_placeholders,
    scan_unfilled_placeholders,
)
from pims_template_engine.excel_sync import (  # noqa: E402, F401
    SUPPORTED_XLSX_SLUGS,
    export_pims_xlsx,
    import_pims_xlsx,
    inspect_workbook_formulas,
)
from pims_template_engine.soa_generator import (  # noqa: E402, F401
    ROLE_CONTROL_COUNTS,
    build_checklist_items_for_role,
    compile_management_review_inputs,
    get_checklist_slug_for_role,
    get_soa_slug_for_role,
)
