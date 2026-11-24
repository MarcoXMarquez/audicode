"""
Validador del Dataset Sintético UNSA
Comprueba estructura de 4 plantillas oficiales .xlsx, sheet 'Plantilla',
filas canónicas obligatorias y detección de anomalías mediante el motor de reglas.
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC_DIR = os.path.join(BASE_DIR, "src")
for _p in (SRC_DIR, BASE_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from audicode.features.consent_engine.gestitel_templates import parse_template_xlsx
from audicode.features.consent_engine.backends import LocalSQLiteBackend
from audicode.features.consent_engine.audit_gate import execute_audit_gate

XLSX_DIR = os.path.join(BASE_DIR, "resource", "seeders", "unsa", "xlsx")

def validate():
    print("=== VALIDANDO DATASET SINTÉTICO UNSA ===")

    # 1. Validar documentos
    doc_path = os.path.join(XLSX_DIR, "unsa_documents.xlsx")
    docs = parse_template_xlsx(doc_path, "document")
    print(f"✓ Documentos parseados: {len(docs)} (esperados >= 8)")
    assert len(docs) >= 8, f"Documentos insuficientes: {len(docs)}"

    # 2. Validar procesos
    proc_path = os.path.join(XLSX_DIR, "unsa_processes.xlsx")
    procs = parse_template_xlsx(proc_path, "process")
    print(f"✓ Procesos parseados: {len(procs)} (esperados >= 6)")
    assert len(procs) >= 6, f"Procesos insuficientes: {len(procs)}"

    # 3. Validar activos
    asset_path = os.path.join(XLSX_DIR, "unsa_assets.xlsx")
    assets = parse_template_xlsx(asset_path, "asset")
    print(f"✓ Activos parseados: {len(assets)} (esperados >= 5)")
    assert len(assets) >= 5, f"Activos insuficientes: {len(assets)}"

    # 4. Validar consentimientos
    consent_path = os.path.join(XLSX_DIR, "unsa_consents.xlsx")
    consents = parse_template_xlsx(consent_path, "consent")
    print(f"✓ Consentimientos parseados: {len(consents)} (esperados == 60)")
    assert len(consents) == 60, f"Debe haber exactamente 60 consentimientos, hay {len(consents)}"

    # Validar Fila 1 y Fila 2
    row1 = consents[0]
    print(f"Fila 1: {row1.get('consent_code')} | {row1.get('data_subject_name')} | {row1.get('data_subject_id')} | {row1.get('privacy_notice_version')}")
    assert row1.get("data_subject_id") == "72849102"
    assert "Valeria" in row1.get("data_subject_name")
    assert row1.get("privacy_notice_version") == "POL-UNSA-BIEN-v2.0"

    row2 = consents[1]
    print(f"Fila 2: {row2.get('consent_code')} | {row2.get('data_subject_name')} | {row2.get('data_subject_id')} | {row2.get('privacy_notice_version')}")
    assert row2.get("data_subject_id") == "45192834"
    assert "Carlos Eduardo Mendoza" in row2.get("data_subject_name")
    assert row2.get("privacy_notice_version") == "AVISO-EMPLEO-v1.3"

    # 5. Comprobar compuerta de auditoría y anomalías sembradas
    print("\n=== EVALUANDO COMPUERTA DE AUDITORÍA SOBRE EL DATASET ===")
    backend = LocalSQLiteBackend()

    anomalies_detected = 0
    conforme_count = 0
    for c in consents:
        verdict, _ = execute_audit_gate(c, backend, persist_history=False)
        if verdict.status in ("BLOQUEADO", "OBSERVADO"):
            anomalies_detected += 1
        elif verdict.status == "CONFORME":
            conforme_count += 1

    print(f"✓ Evaluados 60 consentimientos: {conforme_count} Conformes, {anomalies_detected} con Hallazgos/Anomalías.")
    assert anomalies_detected >= 10, f"Se esperaban al menos 10 anomalías detectadas, se hallaron {anomalies_detected}"
    assert conforme_count >= 30, f"Se esperaban al menos 30 conformes, se hallaron {conforme_count}"

    print("\n✓ VALIDACIÓN DEL DATASET SINTÉTICO EXITOSA AL 100%.")

if __name__ == "__main__":
    validate()
