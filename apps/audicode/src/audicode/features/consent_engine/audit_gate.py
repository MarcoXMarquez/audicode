"""
Audit-on-Write Gate (Compuerta Automática de Auditoría)
Executes in < 5 ms on every create/update/import of consent records,
cross-referencing Processes, Assets, Documents, and Consents deterministically.
"""
import time
import logging
from typing import Dict, Any, Optional, List, Tuple
from .schemas import AuditVerdict, Finding
from .rules import run_all_consent_rules, run_cross_template_rules
from .backends import ConsentBackend, LocalSQLiteBackend

logger = logging.getLogger("consent_engine.audit_gate")

def execute_audit_gate(
    consent_data: Dict[str, Any],
    backend: ConsentBackend,
    persist_history: bool = True,
    actor: str = "sistema"
) -> Tuple[AuditVerdict, Dict[str, Any]]:
    """
    Evaluates consent data against the 18 deterministic rules and related entities.
    Returns (verdict, updated_consent_data).
    """
    t0 = time.perf_counter()

    # 1. Fetch related process
    proc_code = consent_data.get("process") or consent_data.get("process_code") or consent_data.get("purpose_category")
    process = None
    all_procs = backend.get_all_processes()
    if proc_code:
        for p in all_procs:
            if p.get("code") == proc_code or proc_code.startswith(p.get("code") or "___"):
                process = p
                break

    # 2. Fetch document catalog
    all_docs = backend.get_all_documents()
    known_docs = [d.get("code") for d in all_docs if d.get("code")]
    doc_records = {d.get("code"): d for d in all_docs if d.get("code")}

    # 3. Fetch existing consents for duplicate/contradiction check
    all_consents = backend.get_all_consents()

    # 4. Fetch history for this consent if exists
    code = consent_data.get("consent_code")
    history = backend.get_consent_history(code) if code else []

    # 5. Run all 18 consent rules (+ optional R-019..R-026 cross-template rules)
    findings = run_all_consent_rules(
        consent=consent_data,
        all_consents=all_consents,
        known_documents=known_docs,
        doc_records=doc_records,
        process=process,
        history_entries=history,
    )
    cross_ctx = consent_data.get("_cross_template_context")
    if isinstance(cross_ctx, dict):
        findings.extend(run_cross_template_rules(cross_ctx))

    # 6. Compute verdict
    has_error = any(f.severity == "ERROR" for f in findings)
    has_warning = any(f.severity == "WARNING" for f in findings)

    if has_error:
        status = "BLOQUEADO"
        score = max(0.0, 100.0 - (len(findings) * 25.0))
    elif has_warning:
        status = "OBSERVADO"
        score = max(50.0, 100.0 - (len(findings) * 10.0))
    else:
        status = "CONFORME"
        score = 100.0

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    summary = f"AuditVerdict: {status} ({len(findings)} hallazgos, score {score:.1f}/100 en {elapsed_ms:.2f} ms)"

    verdict = AuditVerdict(
        status=status,
        findings=findings,
        score=score,
        summary=summary,
        elapsed_ms=round(elapsed_ms, 2)
    )

    # 7. Update observations and record in history if needed
    updated_consent = dict(consent_data)
    prev_obs = str(consent_data.get("observations") or "").strip()

    audit_note = f"[AUDIT:{status}:{len(findings)}F]"
    if audit_note not in prev_obs:
        new_obs = f"{prev_obs} | {audit_note}".strip(" |") if prev_obs else audit_note
        updated_consent["observations"] = new_obs

    if persist_history and code:
        hist_action = f"audit_gate:{status.lower()}"
        hist_details = f"{len(findings)} hallazgos. {', '.join(f.rule_id for f in findings[:5])}" if findings else "Conforme."
        backend.add_history_entry(code, action=hist_action, actor=actor, details=hist_details)

    return verdict, updated_consent
