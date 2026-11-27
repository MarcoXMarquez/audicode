"""Deterministic auditor for ISO/IEC 27701:2025 SoA (#15) and Privacy Risk Matrix (#16)."""

from typing import Any, Dict


EXPECTED_COUNTS = {"BOTH": 78, "CONTROLLER": 60, "PROCESSOR": 47}


def audit_soa_alignment(role: str, total_controls: int) -> Dict[str, Any]:
    r = (role or "BOTH").upper()
    expected = EXPECTED_COUNTS.get(r, 78)
    ok = int(total_controls) == expected
    return {
        "role": r,
        "expected_controls": expected,
        "actual_controls": int(total_controls),
        "aligned": ok,
        "rule": "R-024",
    }
