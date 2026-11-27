"""Generador determinista de docs/templates/iso-27701-2025/template_manifest.json."""

import hashlib
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TPL_ROOT = ROOT / "docs" / "templates" / "iso-27701-2025"
OUT_PATH = TPL_ROOT / "template_manifest.json"

NS_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS_S = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"

# 39 plantillas en el orden canónico de 06_plan_integracion_plantillas_iso27701_pims_audicode.md §2.3
TEMPLATES_SPEC = [
    (1, "T3", "tpl-blank-pims", "Plantilla en Blanco PIMS", "root", "Plantilla_en_blanco_PIMS_ES.docx", "docx", "A", False, "documents", ["7.5.2", "7.5.3", "A.3.14"], ["A.3.14"], ["Ley 29733"], ["pims-template-architect"], ["R-023"], "rubric_pims_generic_doc"),
    (2, "T3", "tpl-impl-diagram", "Diagrama del Proceso de Implementación ISO/IEC 27701:2025", "root", "Diagram_of_ISO_27701_2025_Implementation_Process_ES.docx", "docx", "A", False, "dashboard", ["0.1", "4-10"], ["A.1", "A.2", "A.3"], ["Ley 29733", "D.S. 016-2024-JUS"], ["pims-template-architect"], ["R-023"], "rubric_pims_generic_doc"),
    (3, "T3", "tpl-doc-control-proc", "Procedimiento para el Control de Documentos y Registros PIMS", "00_", "00_Procedimiento_para_control_de_documentos_y_registros_PIMS/Procedimiento_para_control_de_documentos_y_registros_PIMS_ES.docx", "docx", "A", False, "documents", ["7.5.1", "7.5.2", "7.5.3"], ["A.3.5", "A.3.6", "A.3.14"], ["Ley 25323", "D.S. 016-2024-JUS"], ["pims-template-architect"], ["R-018", "R-023"], "rubric_pims_generic_doc"),
    (4, "T3", "tpl-project-plan", "Plan del Proyecto de Implementación del PIMS", "01_", "01_Plan_del_proyecto_PIMS/Plan_del_proyecto_PIMS_ES.docx", "docx", "A", False, "documents", ["5.1", "5.3", "7.1"], [], ["D.S. 016-2024-JUS Arts. 38-39"], ["pims-template-architect"], ["R-014", "R-023"], "rubric_pims_generic_doc"),
    (5, "T2", "tpl-context-proc", "Procedimiento para el Contexto e Identificación de Requisitos PIMS", "02_", "02_Contexto_y_identificacion_de_requisitos_PIMS/Procedimiento_para_contexto_y_identificacion_de_requisitos_PIMS_ES.docx", "docx", "A", False, "gap-requirements", ["4.1", "4.2"], ["A.3.13"], ["Ley 29733", "D.S. 016-2024-JUS"], ["pims-template-architect"], ["R-023"], "rubric_pims_generic_doc"),
    (6, "T2", "tpl-context-roles-matrix", "Apéndice 1: Matriz de Contexto, Roles PIMS y Cambio Climático", "02_", "02_Contexto_y_identificacion_de_requisitos_PIMS/Apendice_1_Matriz_contexto_roles_y_cambio_climatico_PIMS_ES.docx", "docx", "A", True, "processes", ["4.1"], [], ["Ley 29733", "D.S. 016-2024-JUS"], ["consent-process-determination"], ["R-023", "R-025"], "rubric_pims_generic_doc"),
    (7, "T2", "tpl-legal-reqs-list", "Apéndice 2: Lista de Requisitos Legales de Privacidad y Partes Interesadas", "02_", "02_Contexto_y_identificacion_de_requisitos_PIMS/Apendice_2_Lista_de_requisitos_legales_privacidad_y_partes_interesadas_ES.docx", "docx", "A", True, "gap-requirements", ["4.2"], ["A.3.13"], ["Ley 29733", "D.S. 016-2024-JUS", "Ley 30220"], ["consent-process-determination"], ["R-023"], "rubric_pims_generic_doc"),
    (8, "T2", "tpl-pims-scope", "Documento sobre el Alcance del PIMS", "03_", "03_Documento_sobre_el_alcance_del_PIMS/Documento_sobre_el_alcance_del_PIMS_ES.docx", "docx", "A", True, "processes", ["4.3"], [], ["Ley 29733"], ["pims-template-architect"], ["R-023"], "rubric_pims_generic_doc"),
    (9, "T1", "tpl-privacy-policy", "Política de Privacidad del PIMS", "04_", "04_Politica_de_privacidad/Politica_de_privacidad_PIMS_ES.docx", "docx", "A", True, "documents", ["5.2", "5.1", "5.3", "10.1"], ["A.3.3", "A.3.4"], ["Ley 29733 Art. 18", "D.S. 016-2024-JUS"], ["privacy-policy-reviewer"], ["R-014", "R-023"], "rubric_privacy_policy_52"),
    (10, "T3", "tpl-training-plan", "Plan de Capacitación y Concienciación PIMS", "09_", "09_Plan_de_capacitacion_y_concienciacion_PIMS/Plan_de_capacitacion_y_concienciacion_PIMS_ES.docx", "docx", "A", True, "trainings", ["7.2", "7.3"], ["A.3.17"], ["Ley 29733"], ["pims-template-architect"], ["R-023"], "rubric_pims_generic_doc"),
    (11, "T3", "tpl-mgmt-review-minutes", "Minutas de Revisión por parte de la Dirección PIMS", "11_", "11_Minutas_de_revision_por_parte_de_la_direccion_PIMS/Minutas_de_revision_por_parte_de_la_direccion_PIMS_ES.docx", "docx", "A", True, "audits", ["9.3.1", "9.3.2", "9.3.3"], [], ["D.S. 016-2024-JUS"], ["pims-internal-audit-companion"], ["R-023"], "rubric_pims_generic_doc"),
    (12, "T3", "tpl-corrective-proc", "Procedimiento para Medidas Correctivas PIMS", "12_", "12_Procedimiento_para_medidas_correctivas_PIMS/Procedimiento_para_medidas_correctivas_PIMS_ES.docx", "docx", "A", False, "audits", ["10.1", "10.2"], [], ["Ley 29733"], ["pims-internal-audit-companion"], ["R-023", "R-026"], "rubric_pims_generic_doc"),
    (13, "T3", "tpl-corrective-form", "Apéndice: Formulario para Medidas Correctivas PIMS", "12_", "12_Procedimiento_para_medidas_correctivas_PIMS/Apendice_Formulario_para_medidas_correctivas_PIMS_ES.docx", "docx", "A", True, "audits", ["10.2"], [], ["D.S. 016-2024-JUS"], ["pims-internal-audit-companion"], ["R-023", "R-026"], "rubric_pims_generic_doc"),
    (14, "T2", "tpl-risk-methodology", "Metodología de Evaluación y Tratamiento de Riesgos PIMS", "05_", "05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos_PIMS/Metodologia_de_evaluacion_y_tratamiento_de_riesgos_PIMS_ES.docx", "docx", "A", True, "methodology", ["6.1.2", "6.1.3", "8.2", "8.3"], [], ["Ley 29733", "D.S. 016-2024-JUS"], ["pims-soa-risk-auditor"], ["R-023", "R-024"], "rubric_pims_generic_doc"),
    (15, "T2", "tpl-risk-eval-xlsx", "Apéndice 1: Cuadro de Evaluación de Riesgos PIMS", "05_", "05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos_PIMS/Apendice_1_Cuadro_de_evaluacion_de_riesgos_PIMS_ES.xlsx", "xlsx", "A", True, "risks", ["6.1.2", "8.2"], [], ["D.S. 016-2024-JUS"], ["pims-soa-risk-auditor", "pia-reviewer"], ["R-024"], "rubric_risks_eval_xlsx"),
    (16, "T2", "tpl-risk-treat-xlsx", "Apéndice 2: Cuadro de Tratamiento de Riesgos PIMS", "05_", "05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos_PIMS/Apendice_2_Cuadro_de_tratamiento_de_riesgos_PIMS_ES.xlsx", "xlsx", "A", True, "risks", ["6.1.3", "8.3"], ["A.1", "A.2", "A.3"], ["D.S. 016-2024-JUS"], ["pims-soa-risk-auditor"], ["R-024", "R-025"], "rubric_risks_treat_xlsx"),
    (17, "T2", "tpl-risk-report", "Apéndice 3: Informe sobre Evaluación y Tratamiento de Riesgos PIMS", "05_", "05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos_PIMS/Apendice_3_Informe_sobre_evaluacion_y_tratamiento_PIMS_ES.docx", "docx", "A", True, "risks", ["8.2", "8.3"], [], ["D.S. 016-2024-JUS"], ["pims-soa-risk-auditor"], ["R-023", "R-024"], "rubric_pims_generic_doc"),
    (18, "T1", "tpl-soa-full", "Declaración de Aplicabilidad (SoA) PIMS Completo (78 Controles)", "06_", "06_Declaracion_de_aplicabilidad_PIMS/Declaracion_de_aplicabilidad_PIMS_Completo_ES.docx", "docx", "A", True, "gap-requirements", ["6.1.3"], ["A.1", "A.2", "A.3"], ["Ley 29733", "D.S. 016-2024-JUS"], ["pims-soa-risk-auditor"], ["R-023", "R-025"], "rubric_soa_pims"),
    (19, "T1", "tpl-soa-controller", "Declaración de Aplicabilidad (SoA) — PII Controller (60 Controles)", "06_", "06_Declaracion_de_aplicabilidad_PIMS/Declaracion_de_aplicabilidad_PII_Controller_ES.docx", "docx", "C", True, "gap-requirements", ["6.1.3"], ["A.1", "A.3"], ["Ley 29733", "D.S. 016-2024-JUS"], ["pims-soa-risk-auditor"], ["R-023", "R-025"], "rubric_soa_pims"),
    (20, "T2", "tpl-soa-processor", "Declaración de Aplicabilidad (SoA) — PII Processor (47 Controles)", "06_", "06_Declaracion_de_aplicabilidad_PIMS/Declaracion_de_aplicabilidad_PII_Processor_ES.docx", "docx", "P", True, "gap-requirements", ["6.1.3"], ["A.2", "A.3"], ["Ley 29733 Art. 21", "D.S. 016-2024-JUS"], ["pims-soa-risk-auditor"], ["R-015", "R-022", "R-023", "R-025"], "rubric_soa_pims"),
    (21, "T2", "tpl-risk-treat-plan", "Plan de Tratamiento de Riesgos PIMS", "07_", "07_Plan_de_tratamiento_de_riesgos_de_privacidad/Plan_de_tratamiento_de_riesgos_PIMS_ES.docx", "docx", "A", True, "risks", ["6.1.3", "6.2", "8.3"], [], ["D.S. 016-2024-JUS"], ["pims-soa-risk-auditor"], ["R-023", "R-024"], "rubric_pims_generic_doc"),
    (22, "T2", "tpl-audit-proc", "Procedimiento para Auditoría Interna PIMS", "10_", "10_Procedimiento_para_Auditoria_interna_PIMS/Procedimiento_para_auditoria_interna_PIMS_ES.docx", "docx", "A", False, "audits", ["9.2.1", "9.2.2"], ["A.3.15"], ["Ley 29733"], ["pims-internal-audit-companion"], ["R-023"], "rubric_pims_generic_doc"),
    (23, "T2", "tpl-audit-program", "Apéndice 1: Programa Anual de Auditoría Interna PIMS", "10_", "10_Procedimiento_para_Auditoria_interna_PIMS/Apendice_1_Programa_anual_de_auditoria_interna_PIMS_ES.docx", "docx", "A", True, "audits", ["9.2.2"], [], ["D.S. 016-2024-JUS"], ["pims-internal-audit-companion"], ["R-023"], "rubric_pims_generic_doc"),
    (24, "T2", "tpl-audit-report", "Apéndice 2: Informe de Auditoría Interna PIMS", "10_", "10_Procedimiento_para_Auditoria_interna_PIMS/Apendice_2_Informe_de_auditoria_interna_PIMS_ES.docx", "docx", "A", True, "audits", ["9.2.2", "10.2"], [], ["D.S. 016-2024-JUS"], ["pims-internal-audit-companion"], ["R-023", "R-026"], "rubric_pims_generic_doc"),
    (25, "T2", "tpl-audit-check-full", "Apéndice 3: Lista de Apoyo Auditoría PIMS Completo (78 Controles)", "10_", "10_Procedimiento_para_Auditoria_interna_PIMS/Apendice_3_Lista_de_apoyo_auditoria_PIMS_Completo_ES.docx", "docx", "A", False, "audits", ["9.2.1", "4-10"], ["A.1", "A.2", "A.3"], ["Ley 29733"], ["pims-internal-audit-companion"], ["R-023", "R-025"], "rubric_pims_generic_doc"),
    (26, "T2", "tpl-audit-check-ctrl", "Apéndice 3a: Lista de Apoyo Auditoría — PII Controller (60 Controles)", "10_", "10_Procedimiento_para_Auditoria_interna_PIMS/Apendice_3a_Lista_de_apoyo_auditoria_PII_Controller_ES.docx", "docx", "C", False, "audits", ["9.2.1", "4-10"], ["A.1", "A.3"], ["Ley 29733"], ["pims-internal-audit-companion"], ["R-023", "R-025"], "rubric_pims_generic_doc"),
    (27, "T2", "tpl-audit-check-proc", "Apéndice 3b: Lista de Apoyo Auditoría — PII Processor (47 Controles)", "10_", "10_Procedimiento_para_Auditoria_interna_PIMS/Apendice_3b_Lista_de_apoyo_auditoria_PII_Processor_ES.docx", "docx", "P", False, "audits", ["9.2.1", "4-10"], ["A.2", "A.3"], ["Ley 29733 Art. 21"], ["pims-internal-audit-companion"], ["R-023", "R-025"], "rubric_pims_generic_doc"),
    (28, "T1", "tpl-ropa-controller", "Registro de Actividades de Tratamiento (ROPA) — PII Controller", "08_", "08_Controles_y_operacion_PIMS/PII_Controller/Registro_de_actividades_de_tratamiento_ROPA_Controller_ES.xlsx", "xlsx", "C", True, "processes", ["8.1"], ["A.1.2.9", "A.1.2.2", "A.1.2.3", "A.1.2.8", "A.1.4.8", "A.1.5.2", "A.1.5.3"], ["Ley 29733 Arts. 6, 12, 14, 15"], ["consent-process-determination", "data-minimization-checker"], ["R-001", "R-016", "R-019"], "rubric_ropa_controller_xlsx"),
    (29, "T1", "tpl-eipd-dpia", "Procedimiento y Formulario de Evaluación de Impacto (EIPD / DPIA)", "08_", "08_Controles_y_operacion_PIMS/PII_Controller/Procedimiento_y_Formulario_EIPD_DPIA_ES.docx", "docx", "C", True, "risks", ["6.1.2", "8.2"], ["A.1.2.6", "A.1.4.2"], ["D.S. 016-2024-JUS", "Ley 29733 Art. 13.5"], ["pia-reviewer", "data-minimization-checker"], ["R-010", "R-020", "R-023"], "rubric_eipd_dpia"),
    (30, "T1", "tpl-consent-notice", "Procedimiento y Registro de Consentimiento y Aviso de Privacidad", "08_", "08_Controles_y_operacion_PIMS/PII_Controller/Procedimiento_y_Registro_de_consentimiento_y_aviso_privacidad_ES.docx", "docx", "C", True, "consents", ["7.5.2", "8.1"], ["A.1.2.4", "A.1.2.5", "A.1.3.3", "A.1.3.4", "A.1.3.5", "A.1.3.8"], ["Ley 29733 Arts. 12, 13, 18", "D.S. 016-2024-JUS"], ["consent-validity-checker", "consent-validator", "consent-ledger-auditor", "privacy-notice-reviewer", "consent-audit-on-write"], ["R-001", "R-004", "R-005", "R-006", "R-007", "R-008", "R-009", "R-010", "R-011", "R-012", "R-013", "R-014", "R-017", "R-018", "R-023"], "rubric_privacy_notice_b133_art18"),
    (31, "T1", "tpl-arco-dsar", "Procedimiento y Formulario de Derechos de Titulares (ARCO / DSAR)", "08_", "08_Controles_y_operacion_PIMS/PII_Controller/Procedimiento_y_Formulario_derechos_titulares_ARCO_DSAR_ES.docx", "docx", "C", True, "arcop-requests", ["8.1"], ["A.1.3.2", "A.1.3.6", "A.1.3.7", "A.1.3.8", "A.1.3.9", "A.1.3.10", "A.1.3.11"], ["Ley 29733 Arts. 18-22", "D.S. 016-2024-JUS"], ["pii-rights-manager"], ["R-003", "R-013", "R-018", "R-023"], "rubric_arco_dsar"),
    (32, "T1", "tpl-transfers-disclosures", "Registro de Transferencias Transfronterizas y Divulgaciones", "08_", "08_Controles_y_operacion_PIMS/PII_Controller/Registro_de_transferencias_transfronterizas_y_divulgaciones_ES.xlsx", "xlsx", "C", True, "consents", ["8.1"], ["A.1.2.7", "A.1.5.2", "A.1.5.3", "A.1.5.4", "A.1.5.5"], ["Ley 29733 Art. 15", "D.S. 016-2024-JUS"], ["pii-transfer-auditor"], ["R-015", "R-021", "R-022"], "rubric_transfers_xlsx"),
    (33, "T1", "tpl-ropa-processor", "Registro de Actividades de Tratamiento (ROPA) — PII Processor", "08_", "08_Controles_y_operacion_PIMS/PII_Processor/Registro_de_actividades_de_tratamiento_ROPA_Processor_ES.xlsx", "xlsx", "P", True, "processes", ["8.1"], ["A.2.2.7", "A.2.2.2", "A.2.2.3", "A.2.4.3", "A.2.5.3", "A.2.5.7"], ["Ley 29733 Art. 21", "D.S. 016-2024-JUS"], ["processor-contract-validator"], ["R-015", "R-022"], "rubric_ropa_processor_xlsx"),
    (34, "T1", "tpl-dpa-subprocessors", "Acuerdo de Encargo (DPA) y Control de Subencargados", "08_", "08_Controles_y_operacion_PIMS/PII_Processor/Acuerdo_de_encargo_DPA_y_control_de_subencargados_ES.docx", "docx", "P", True, "documents", ["8.1"], ["A.2.2.2", "A.2.2.3", "A.2.2.4", "A.2.2.5", "A.2.2.6", "A.2.4.2", "A.2.4.3", "A.2.5.7", "A.2.5.8", "A.2.5.9"], ["Ley 29733 Art. 21", "D.S. 016-2024-JUS"], ["processor-contract-validator", "processor-terms-reviewer"], ["R-015", "R-022", "R-023"], "rubric_processor_dpa_10"),
    (35, "T1", "tpl-processor-assist", "Registro de Asistencia a Clientes y Notificaciones de Divulgación", "08_", "08_Controles_y_operacion_PIMS/PII_Processor/Registro_asistencia_clientes_y_notificaciones_divulgacion_ES.docx", "docx", "P", True, "arcop-requests", ["8.1"], ["A.2.3.2", "A.2.5.2", "A.2.5.4", "A.2.5.5", "A.2.5.6"], ["Ley 29733 Art. 21"], ["processor-contract-validator", "pii-rights-manager"], ["R-022", "R-023"], "rubric_pims_generic_doc"),
    (36, "T2", "tpl-infosec-program", "Programa de Seguridad de la Información del PIMS", "08_", "08_Controles_y_operacion_PIMS/Comunes_Seguridad_y_Operacion/Programa_de_seguridad_de_la_informacion_PIMS_ES.docx", "docx", "A", True, "assets", ["6.1.3"], [f"A.3.{i}" for i in range(3, 32)], ["D.L. 1412", "D.S. 016-2024-JUS"], ["data-minimization-checker"], ["R-023"], "rubric_pims_generic_doc"),
    (37, "T2", "tpl-pii-breach", "Procedimiento y Formulario de Brechas de Datos Personales (PII)", "08_", "08_Controles_y_operacion_PIMS/Comunes_Seguridad_y_Operacion/Procedimiento_y_Formulario_brechas_datos_personales_PII_ES.docx", "docx", "A", True, "incidents", ["8.1", "10.2"], ["A.3.11", "A.3.12"], ["D.S. 016-2024-JUS (48h ANPDP)"], ["incident-response-planner"], ["R-023", "R-026"], "rubric_pii_breach"),
    (38, "T2", "tpl-objectives-kpis", "Matriz de Objetivos de Privacidad y Seguimiento de KPIs PIMS", "08_", "08_Controles_y_operacion_PIMS/Comunes_Seguridad_y_Operacion/Matriz_objetivos_privacidad_y_seguimiento_KPIs_PIMS_ES.xlsx", "xlsx", "A", True, "dashboard", ["6.2", "9.1"], [], ["D.S. 016-2024-JUS"], ["pims-internal-audit-companion"], ["R-025"], "rubric_kpis_xlsx"),
    (39, "T2", "tpl-comm-changes", "Plan de Comunicación y Gestión de Cambios del PIMS", "08_", "08_Controles_y_operacion_PIMS/Comunes_Seguridad_y_Operacion/Plan_de_comunicacion_y_gestion_cambios_PIMS_ES.docx", "docx", "A", True, "processes", ["6.3", "7.4", "8.1"], [], ["D.S. 016-2024-JUS"], ["pims-template-architect"], ["R-023"], "rubric_pims_generic_doc"),
]

EXCEL_SPECS = {
    15: {"data_sheet": "Evaluación de riesgos", "header_row": 3, "first_data_row": 4, "protected_formula_sheets": ["Resumen", "Escalas y criterios"], "columns_count": 14},
    16: {"data_sheet": "Tratamiento de riesgos", "header_row": 4, "first_data_row": 5, "protected_formula_sheets": ["Resumen", "Controles Anexo A"], "columns_count": 17},
    28: {"data_sheet": "ROPA Controller", "header_row": 3, "first_data_row": 4, "protected_formula_sheets": ["Resumen KPIs", "Bases legales y categorías"], "columns_count": 14},
    32: {"data_sheet": "Transferencias internacionales", "header_row": 3, "first_data_row": 4, "protected_formula_sheets": ["Catálogos"], "columns_count": 11},
    33: {"data_sheet": "ROPA Processor", "header_row": 3, "first_data_row": 4, "protected_formula_sheets": ["Resumen KPIs"], "columns_count": 11},
    38: {"data_sheet": "Seguimiento y KPIs 9.1", "header_row": 3, "first_data_row": 4, "protected_formula_sheets": ["Resultados periódicos"], "columns_count": 10},
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract_placeholders(md_text: str) -> list[str]:
    found = []
    seen = set()
    for m in re.finditer(r"\[([^\[\]\n]{2,80})\]", md_text):
        token = f"[{m.group(1).strip()}]"
        low = token.lower()
        if low in ("[ ]", "[x]") or re.match(r"^\[\^c\d+\]$", low):
            continue
        if token.startswith("[BLOQUE ") or re.match(r"^\[c\d+\]$", low):
            continue
        if token not in seen:
            seen.add(token)
            found.append(token)
    return found


def inspect_docx(path: Path) -> dict:
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        doc = ET.fromstring(z.read("word/document.xml"))
        has_title_pg = doc.find(f".//{{{NS_W}}}sectPr/{{{NS_W}}}titlePg") is not None
        tbls = doc.findall(f".//{{{NS_W}}}body/{{{NS_W}}}tbl")
        meta_headerless = False
        hist_rows = 0
        if tbls:
            r0 = tbls[0].find(f"{{{NS_W}}}tr")
            if r0 is not None:
                r0_txt = "".join(r0.itertext()).strip()
                meta_headerless = not r0_txt.startswith("CampoValor")
        if len(tbls) >= 2:
            hist_rows = len(tbls[1].findall(f"{{{NS_W}}}tr"))
        comm_cnt = 0
        if "word/comments.xml" in names:
            cxml = ET.fromstring(z.read("word/comments.xml"))
            comm_cnt = len(cxml.findall(f"{{{NS_W}}}comment"))
        return {
            "has_title_pg": has_title_pg,
            "meta_table_headerless": meta_headerless,
            "history_rows_preallocated": hist_rows,
            "has_native_ooxml_comments": "word/comments.xml" in names,
            "comment_count": comm_cnt,
        }


def inspect_xlsx(path: Path, tpl_id: int) -> dict:
    spec = dict(EXCEL_SPECS[tpl_id])
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        sheets = [sh.get("name") for sh in wb.findall(f".//{{{NS_S}}}sheet")]
        f_cnt = 0
        for n in names:
            if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"):
                ws = ET.fromstring(z.read(n))
                f_cnt += len(ws.findall(f".//{{{NS_S}}}f"))
        comm_cnt = 0
        if "xl/comments1.xml" in names:
            cx = ET.fromstring(z.read("xl/comments1.xml"))
            comm_cnt = len(cx.findall(f".//{{{NS_S}}}comment"))
        spec.update({
            "sheets": sheets,
            "formula_count": f_cnt,
            "has_native_ooxml_comments": "xl/comments1.xml" in names,
            "comment_count": comm_cnt,
        })
        return spec


def build_manifest() -> dict:
    templates = []
    for (
        tid, tier, slug, title, folder_group, rel_office, fmt, role,
        mandatory, module, clauses, controls, laws, skills, rules, rubric_id
    ) in TEMPLATES_SPEC:
        office_path = TPL_ROOT / rel_office
        if not office_path.exists():
            raise FileNotFoundError(f"Plantilla faltante: {office_path}")
        md_rel = str(Path(rel_office).parent / "md" / f"{office_path.stem}.md").replace("\\", "/")
        md_path = TPL_ROOT / md_rel
        if not md_path.exists():
            raise FileNotFoundError(f"Espejo MD faltante: {md_path}")

        md_text = md_path.read_text(encoding="utf-8")
        entry = {
            "id": tid,
            "template_code": f"TPL-27701-{tid:02d}",
            "slug": slug,
            "title": title,
            "kind": "iso27701_pims",
            "folder_group": folder_group,
            "tier": tier,
            "pims_role": role,
            "is_mandatory_iso": mandatory,
            "file_format": fmt,
            "gestitel_module": module,
            "iso_clauses": clauses,
            "annex_a_controls": controls,
            "law_29733_refs": laws,
            "source_office_path": rel_office.replace("\\", "/"),
            "source_md_path": md_rel,
            "master_sha256": sha256_file(office_path),
            "md_sha256": sha256_file(md_path),
            "placeholder_schema": extract_placeholders(md_text),
            "audicode_skills": skills,
            "audicode_rules": rules,
            "rubric_id": rubric_id,
        }
        if fmt == "docx":
            entry["docx_spec"] = inspect_docx(office_path)
        else:
            entry["excel_spec"] = inspect_xlsx(office_path, tid)
        templates.append(entry)

    return {
        "manifest_version": "1.0.0",
        "standard": "ISO/IEC 27701:2025",
        "total_templates": len(templates),
        "role_profiles": {
            "BOTH": {"controls_total": 78, "soa_slug": "tpl-soa-full", "audit_check_slug": "tpl-audit-check-full"},
            "CONTROLLER": {"controls_total": 60, "soa_slug": "tpl-soa-controller", "audit_check_slug": "tpl-audit-check-ctrl"},
            "PROCESSOR": {"controls_total": 47, "soa_slug": "tpl-soa-processor", "audit_check_slug": "tpl-audit-check-proc"},
        },
        "transactional_templates": [
            {"slug": "tx-document", "file": "document_template.xlsx", "kind": "transactional_io", "columns": 7},
            {"slug": "tx-process", "file": "process_template.xlsx", "kind": "transactional_io", "columns": 7},
            {"slug": "tx-asset", "file": "asset_template.xlsx", "kind": "transactional_io", "columns": 22},
            {"slug": "tx-consent", "file": "consent_template.xlsx", "kind": "transactional_io", "columns": 19},
        ],
        "templates": templates,
    }


if __name__ == "__main__":
    manifest = build_manifest()
    OUT_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Generated {OUT_PATH} with {manifest['total_templates']} templates.")
