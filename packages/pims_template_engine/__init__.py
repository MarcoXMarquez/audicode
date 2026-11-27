"""Motor compartido PIMS Template Engine para las 39 plantillas ISO/IEC 27701:2025."""

from .manifest import load_manifest, get_templates_root, get_template_by_slug, filter_templates
from .scanner import scan_placeholders, scan_ooxml_comments, scan_unfilled_placeholders, compute_completeness, compute_sha256
from .engine import PimsTemplateEngine, instantiate_template
from .excel_sync import export_records_to_workbook, import_records_from_workbook
from .soa_generator import generate_soa_workbook

__all__ = [
    "load_manifest",
    "get_templates_root",
    "get_template_by_slug",
    "filter_templates",
    "scan_placeholders",
    "scan_ooxml_comments",
    "scan_unfilled_placeholders",
    "compute_completeness",
    "compute_sha256",
    "PimsTemplateEngine",
    "instantiate_template",
    "export_records_to_workbook",
    "import_records_from_workbook",
    "generate_soa_workbook",
]
