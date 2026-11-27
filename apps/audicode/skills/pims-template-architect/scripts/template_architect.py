"""Template Architect helper for ISO/IEC 27701:2025 instantiation and R-023 promotion checks."""

from typing import Any, Dict


def evaluate_promotion_readiness(scan_result: Dict[str, Any]) -> Dict[str, Any]:
    clean = bool(scan_result.get("clean", False))
    return {
        "ready_for_vigente": clean,
        "placeholders_remaining": int(scan_result.get("count", 0)),
        "comments_remaining": int(scan_result.get("comment_count", 0)),
        "rule": "R-023",
    }
