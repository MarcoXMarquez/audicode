"""Helper script for PIMS internal audit checklists (#25-#27) and PDCA review (#11/#13)."""

from typing import Any, Dict, List


def summarize_audit_readiness(checklist_items: List[Dict[str, Any]]) -> Dict[str, Any]:
    total = len(checklist_items)
    done = sum(1 for i in checklist_items if str(i.get("status", "")).lower() in ("conforme", "completado", "cerrado"))
    pct = round((done / total) * 100.0, 1) if total else 0.0
    return {"total_items": total, "completed_items": done, "readiness_pct": pct}
