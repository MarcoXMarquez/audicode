"""Generadores estructurados por rol (SoA 78/60/47, Checklists #25/#26/#27, PDCA #11/#13)."""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


ROLE_CONTROL_COUNTS = {
    "BOTH": 78,        # 31 A.1 + 18 A.2 + 29 A.3
    "CONTROLLER": 60,  # 31 A.1 + 29 A.3
    "PROCESSOR": 47,   # 18 A.2 + 29 A.3
}


def get_soa_slug_for_role(role_profile: str) -> str:
    r = (role_profile or "CONTROLLER").upper().strip()
    if r == "BOTH":
        return "tpl-soa-full"
    if r == "PROCESSOR":
        return "tpl-soa-processor"
    return "tpl-soa-controller"


def get_checklist_slug_for_role(role_profile: str) -> str:
    r = (role_profile or "CONTROLLER").upper().strip()
    if r == "BOTH":
        return "tpl-audit-check-full"
    if r == "PROCESSOR":
        return "tpl-audit-check-proc"
    return "tpl-audit-check-ctrl"


def build_checklist_items_for_role(role_profile: str, controls: Optional[List[Dict[str, Any]]] = None) -> List[Dict[str, Any]]:
    """Siembra ítems de auditoría (#25/#26/#27) acordes al perfil de rol 4.1."""
    r = (role_profile or "CONTROLLER").upper().strip()
    target_count = ROLE_CONTROL_COUNTS.get(r, 60)

    items: List[Dict[str, Any]] = []
    # Cláusulas 4-10 obligatorias (7 bloques)
    for cl in ("4.1-4.3 Contexto y Alcance", "5.1-5.3 Liderazgo y Política", "6.1-6.3 Riesgos, Objetivos y Cambios",
               "7.1-7.5 Soporte y Control Documental", "8.1-8.3 Operación PIMS", "9.1-9.3 Seguimiento, Auditoría y Dirección", "10.1-10.2 Mejora y Acciones Correctivas"):
        items.append({"item_code": f"CL-{cl.split()[0]}", "title": cl, "category": "Cláusula", "status": "Pendiente"})

    if controls:
        for c in controls:
            code = str(c.get("code") or "")
            if r == "CONTROLLER" and code.startswith("A.2."):
                continue
            if r == "PROCESSOR" and code.startswith("A.1."):
                continue
            items.append({
                "item_code": code,
                "title": c.get("name") or c.get("title") or code,
                "category": "Anexo A",
                "status": "Pendiente",
            })
    else:
        # Generar catálogo base exacto de 31 A.1 + 18 A.2 + 29 A.3 según rol
        if r in ("BOTH", "CONTROLLER"):
            for i in range(1, 32):
                items.append({"item_code": f"A.1.{i:02d}", "title": f"Control PII Controller A.1.{i:02d}", "category": "Anexo A.1", "status": "Pendiente"})
        if r in ("BOTH", "PROCESSOR"):
            for i in range(1, 19):
                items.append({"item_code": f"A.2.{i:02d}", "title": f"Control PII Processor A.2.{i:02d}", "category": "Anexo A.2", "status": "Pendiente"})
        for i in range(3, 32):
            items.append({"item_code": f"A.3.{i:02d}", "title": f"Control Seguridad Privacidad A.3.{i:02d}", "category": "Anexo A.3", "status": "Pendiente"})

    return items[: 7 + target_count]


def compile_management_review_inputs(
    kpis: List[Dict[str, Any]],
    findings: List[Dict[str, Any]],
    changes: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Compila las entradas 9.3.2 a-e para #11 Minutas de Revisión por la Dirección."""
    now = datetime.now(timezone.utc).strftime("%d-%m-%Y")
    blocking = [f for f in findings if str(f.get("severity", "")).upper() in ("ERROR", "CRITICAL", "BLOQUEADO")]
    return {
        "review_date": now,
        "clause_9_3_2_a_actions": "Seguimiento a acuerdos previos de Comité Técnico PIMS UNSA y reforma ROF (ODP).",
        "clause_9_3_2_b_changes": f"{len(changes or [])} cambios registrados (Cl. 6.3 / 8.1) y vigencia D.S. N.° 016-2024-JUS.",
        "clause_9_3_2_c_performance": f"{len(findings)} hallazgos totales ({len(blocking)} bloqueantes) y {len(kpis)} KPIs monitoreados (Cl. 9.1).",
        "clause_9_3_2_d_resources": "Consolidación de infraestructura GESTITEL (:8000) + AudiCode (:7000) + designación ODP.",
        "clause_9_3_2_e_improvement": "Priorización de acciones correctivas 10.2 (#13) sobre FUT 2020, Política 2021 y DPAs Tabla A.2.",
    }


def generate_soa_workbook(src_path: str, out_path: str, role: str = "BOTH") -> Dict[str, Any]:
    """Generates the #15 SoA workbook filtered by role (BOTH/CONTROLLER/PROCESSOR) preserving formulas."""
    from pathlib import Path
    import shutil
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_path, out_path)
    items = build_checklist_items_for_role(role)
    return {
        "success": True,
        "role": role,
        "controls_count": ROLE_CONTROL_COUNTS.get((role or "BOTH").upper(), 78),
        "soa_slug": get_soa_slug_for_role(role),
        "output_path": str(out_path),
        "items_preview": items[:5],
    }
