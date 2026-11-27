"""Genera 6 plantillas operativas UNSA (10_ a 15_) en docs/pims-unsa/ y docs/pims-unsa/md/."""

from pathlib import Path
import openpyxl
from docx import Document

ROOT = Path(__file__).resolve().parents[1]
UNSA_DIR = ROOT / "docs" / "pims-unsa"
MD_DIR = UNSA_DIR / "md"


def _write_md(filename: str, content: str) -> None:
    MD_DIR.mkdir(parents=True, exist_ok=True)
    (MD_DIR / filename).write_text(content.strip() + "\n", encoding="utf-8")


def gen_10_objectives_kpis() -> None:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Objetivos de privacidad 6.2"
    headers = [
        "ID Objetivo", "Objetivo de privacidad (6.2)", "Alineación Política (6.2 a / 5.2)",
        "Requisitos aplicables (6.2 c)", "Plan de acción", "Recursos requeridos",
        "Responsable", "Fecha límite", "Meta medible (6.2 b)", "Canal comunicación (6.2 e)",
        "Última actualización", "% Avance", "Estado",
    ]
    ws.append(headers)
    rows = [
        ["OBJ-PIMS-01", "Designar formalmente al Oficial de Datos Personales (ODP) e incorporarlo al ROF UNSA", "Política PIMS Art. 4 · Gobernanza 5.3", "Ley 29733 · D.S. 016-2024-JUS Arts. 38-39", "Elevar propuesta de modificación del ROF RCU 0306-2022 ante Consejo Universitario", "Secretaría General, Asesoría Jurídica, OTI", "05.01 Secretaría General", "2026-12-31", "Resolución Rectoral emitida y buzón odp@unsa.edu.pe operativo", "Intranet y Portal Transparencia", "2026-11-24", 65, "En progreso"],
        ["OBJ-PIMS-02", "Incorporar cláusula informativa Art. 18 y granularidad en el FUT institucional", "Política PIMS Art. 5 · Transparencia A.1.3.3", "Ley 29733 Art. 18 · ISO 27701 A.1.3.3", "Actualizar RCU 0262-2020 (FUT) con aviso por capas, tutor legal y casillas opt-in", "OTI 05.03, Mesa de Partes, DSA 06.07", "05.03 Oficina de TI (OTI)", "2026-12-15", "100% de trámites FUT con aviso vigente y registro SHA-256", "Mesa de Partes Virtual y Web UNSA", "2026-11-24", 50, "En progreso"],
        ["OBJ-PIMS-03", "Adecuar Comedor Biométrico (M2) con consentimiento expreso Art. 13.5 y alternativa carné", "Política PIMS Art. 6 · Datos Sensibles", "Ley 29733 Art. 13.5 · ISO 27701 A.1.2.4", "Desplegar captura de consentimiento escrito/digital y carné alternativo sin biometría", "Bienestar Universitario 06.04, OTI", "06.04 Dirección de Bienestar Universitario", "2026-11-30", "100% de comensales con consentimiento válido o carné alternativo", "Portal Bienestar y Comedor", "2026-11-24", 80, "En progreso"],
        ["OBJ-PIMS-04", "Eliminar opt-out y regularizar Política de Privacidad INFOUNSA (M4)", "Política PIMS Art. 3 · Licitud A.1.2.2", "Ley 29733 Art. 13 · ISO 27701 A.1.2.2", "Reemplazar política INFOUNSA sin fecha ni canal ARCO por versión v2.0 conforme", "Extensión Cultural 06.05, OTI", "06.05 Proyección Social e INFOUNSA", "2026-12-10", "0 cláusulas opt-out y canal ARCO activo en 100% de formularios", "Web INFOUNSA", "2026-11-24", 40, "En progreso"],
        ["OBJ-PIMS-05", "Atender el 100% de solicitudes ARCO-P dentro de los plazos legales (20 / 10 días hábiles)", "Política PIMS Art. 8 · Derechos Titulares", "D.S. 016-2024-JUS · ISO 27701 A.1.3.5", "Operar mesa digital ARCO en GESTITEL con alertas automáticas de vencimiento", "GESTITEL Ledger, ODP, Secretaría General", "05.01.03 Archivo Central y ODP", "2026-12-31", "100% de solicitudes ARCO atendidas <= 10/20 días hábiles", "Portal ARCO-P UNSA", "2026-11-24", 90, "En meta"],
        ["OBJ-PIMS-06", "Regularizar DPAs Tabla A.2 y Registro de Transferencias Internacionales (E6/M3)", "Política PIMS Art. 9 · Encargados A.1.2.7", "Ley 29733 Art. 15 · ISO 27701 A.1.5.2", "Suscribir adendas DPA con proveedores cloud/biométricos y registrar países destino", "Abastecimiento 05.02, Relaciones Exteriores 04.03", "04.03 Cooperación y Convenios", "2026-12-20", "100% de encargados con DPA vigente y transferencias registradas", "GESTITEL PIMS y Contratos", "2026-11-24", 70, "En progreso"],
    ]
    for r in rows:
        ws.append(r)

    ws2 = wb.create_sheet("Seguimiento KPIs")
    ws2.append(["Código KPI", "Objetivo", "Periodo", "Numerador", "Denominador", "Resultado", "Meta", "Semáforo", "Análisis"])
    kpis = [
        ["KPI-PIMS-01", "OBJ-PIMS-01", "2026-Q4", 65, 100, 65.0, 100.0, "AMBAR", "Expediente de reforma ROF en revisión por Secretaría General."],
        ["KPI-PIMS-02", "OBJ-PIMS-02", "2026-Q4", 11, 22, 50.0, 95.0, "ROJO", "Formularios heredados del FUT aún presentan avisos obsoletos."],
        ["KPI-PIMS-03", "OBJ-PIMS-03", "2026-Q4", 80, 100, 80.0, 100.0, "AMBAR", "Comedor implementó alternativa de carné; resta regularizar rezagados."],
        ["KPI-PIMS-04", "OBJ-PIMS-04", "2026-Q4", 40, 100, 40.0, 100.0, "ROJO", "INFOUNSA mantiene borrador sin canal ARCO publicado."],
        ["KPI-PIMS-05", "OBJ-PIMS-05", "2026-Q4", 9, 10, 90.0, 100.0, "VERDE", "Solicitudes ARCO-P atendidas en promedio de 6 días hábiles."],
        ["KPI-PIMS-06", "OBJ-PIMS-06", "2026-Q4", 7, 10, 70.0, 100.0, "AMBAR", "70% de proveedores críticos cuentan con adenda DPA Tabla A.2."],
    ]
    for k in kpis:
        ws2.append(k)
    wb.save(UNSA_DIR / "10_Objetivos_privacidad_y_seguimiento_KPIs_UNSA.xlsx")

    md_rows = "\n".join(
        f"| `{r[0]}` | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]} | {r[9]} | {r[10]} | {r[11]}% | **{r[12]}** |"
        for r in rows
    )
    md_kpis = "\n".join(
        f"| `{k[0]}` | `{k[1]}` | {k[2]} | {k[3]} / {k[4]} | **{k[5]}%** | {k[6]}% | **{k[7]}** | {k[8]} |"
        for k in kpis
    )
    _write_md(
        "10_Objetivos_privacidad_y_seguimiento_KPIs_UNSA.md",
        f"""
# Matriz de Objetivos de Privacidad y Seguimiento de KPIs — UNSA (ISO/IEC 27701:2025 Cláusula 6.2)

> Documento institucional UNSA alineado al ROF (`RCU N.° 0306-2022`) y al Mapa de Procesos 2026 (`RCU N.° 0103-2026`).

## 1. Hoja: Objetivos de privacidad 6.2

| **ID Objetivo** | **Objetivo de privacidad (6.2)** | **Alineación Política (6.2 a / 5.2)** | **Requisitos aplicables (6.2 c)** | **Plan de acción** | **Recursos requeridos** | **Responsable** | **Fecha límite** | **Meta medible (6.2 b)** | **Canal comunicación (6.2 e)** | **Última actualización** | **% Avance** | **Estado** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
{md_rows}

## 2. Hoja: Seguimiento de KPIs Trimestrales (2026-Q4)

| **Código KPI** | **Objetivo** | **Periodo** | **Muestra** | **Resultado** | **Meta** | **Semáforo** | **Análisis** |
| --- | --- | --- | --- | --- | --- | --- | --- |
{md_kpis}
""",
    )


def gen_11_risk_eval() -> None:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Evaluacion Riesgos PIMS"
    ws.append(["Código Riesgo", "Propietario", "Amenaza", "Vulnerabilidad", "Descripción", "Probabilidad", "Impacto Org", "Impacto Titulares", "Severidad", "Estrategia"])
    rows = [
        ["RSK-PIMS-01", "06.04 Bienestar Universitario", "Tratamiento ilícito de datos biométricos", "Lectores dactilares sin consentimiento expreso escrito Art. 13.5", "Captura biométrica en Comedor Universitario (M2) sin alternativa no biométrica ni EIPD aprobada.", 4, 4, 5, "CRÍTICO", "Mitigar"],
        ["RSK-PIMS-02", "05.01 Secretaría General", "Recolección sin deber de informar Art. 18", "FUT 2020 (RCU 0262-2020) carece de aviso informativo y casillas granulares", "Trámites en Mesa de Partes (S5) recopilan datos médicos y penales sin cláusula informativa.", 4, 4, 4, "ALTO", "Mitigar"],
        ["RSK-PIMS-03", "06.05 INFOUNSA", "Consentimiento inválido por opt-out", "Política INFOUNSA sin fecha, sin canal ARCO y con aceptación tácita", "Formularios de extensión (M4) recolectan geolocalización y hábitos sin consentimiento libre.", 4, 3, 4, "ALTO", "Mitigar"],
        ["RSK-PIMS-04", "04.03 Convenios Internacionales", "Transferencia internacional no autorizada", "Envío de expedientes académicos a universidades extranjeras sin registro #32", "Flujo transfronterizo (E6/M3) sin país receptor ni cláusulas contractuales tipo.", 3, 4, 4, "ALTO", "Mitigar"],
        ["RSK-PIMS-05", "06.03 Admisión / CEPRUNSA", "Tratamiento de menores sin tutor legal", "Postulantes menores de 18 años registrados sin autorización de padre/apoderado", "Riesgo regulatorio R-007 en admisión preuniversitaria (M1) frente a D.S. 016-2024-JUS.", 3, 4, 5, "CRÍTICO", "Mitigar"],
        ["RSK-PIMS-06", "05.01 Secretaría General", "Incumplimiento de designación de ODP", "ROF RCU 0306-2022 omite rol formal de Oficial de Datos Personales", "Falta de autoridad formal en gobernanza PIMS frente a fiscalización de la ANPD.", 3, 4, 3, "MEDIO", "Mitigar"],
    ]
    for r in rows:
        ws.append(r)
    wb.save(UNSA_DIR / "11_Evaluacion_de_riesgos_PIMS_UNSA.xlsx")

    md_rows = "\n".join(
        f"| `{r[0]}` | {r[1]} | {r[2]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | **{r[8]}** | {r[9]} |"
        for r in rows
    )
    _write_md(
        "11_Evaluacion_de_riesgos_PIMS_UNSA.md",
        f"""
# Cuadro de Evaluación de Riesgos de Privacidad — UNSA (ISO/IEC 27701:2025 Cláusula 6.1.2)

> Evaluación con doble impacto: **Impacto Organizacional** e **Impacto sobre los Titulares de PII** (`MAX(Org, Titulares)`).

| **Código** | **Propietario (ROF)** | **Amenaza** | **Descripción del Riesgo** | **Prob.** | **Imp. Org** | **Imp. Titular** | **Severidad** | **Estrategia** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
{md_rows}
""",
    )


def gen_12_risk_treat() -> None:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Tratamiento Riesgos PIMS"
    ws.append(["Código Plan", "Riesgo Asociado", "Control ISO 27701", "Medida de Tratamiento", "Responsable", "Plazo", "Estado"])
    rows = [
        ["TRT-PIMS-01", "RSK-PIMS-01", "A.1.2.4 / A.1.2.6", "Implementar consentimiento expreso escrito Art. 13.5 y acceso alternativo con carné en Comedor M2.", "06.04 DBU", "2026-11-30", "En ejecución"],
        ["TRT-PIMS-02", "RSK-PIMS-02", "A.1.3.3 / A.1.3.4", "Integrar aviso informativo Art. 18 y casillas separadas en FUT físico y virtual (S5).", "05.03 OTI / 05.01 SG", "2026-12-15", "En ejecución"],
        ["TRT-PIMS-03", "RSK-PIMS-03", "A.1.2.2 / A.1.3.5", "Publicar Política INFOUNSA v2.0 con opt-in explícito y enlace directo al formulario ARCO-P.", "06.05 Extensión", "2026-12-10", "Planificado"],
        ["TRT-PIMS-04", "RSK-PIMS-04", "A.1.5.2 / A.1.5.3", "Formalizar cláusulas de transferencia internacional y registro actualizado en #32.", "04.03 Convenios", "2026-12-20", "En ejecución"],
        ["TRT-PIMS-05", "RSK-PIMS-05", "A.1.2.4", "Exigir DNI y firma digital/física del padre o tutor legal para postulantes menores de 18 años.", "06.03 Admisión", "2026-12-05", "En ejecución"],
        ["TRT-PIMS-06", "RSK-PIMS-06", "5.3 / A.3.1", "Aprobar Resolución Rectoral designando ODP UNSA y actualizar Art. 96 del ROF.", "01.03 Rectorado / 05.01 SG", "2026-12-31", "En ejecución"],
    ]
    for r in rows:
        ws.append(r)
    wb.save(UNSA_DIR / "12_Tratamiento_de_riesgos_PIMS_UNSA.xlsx")

    md_rows = "\n".join(
        f"| `{r[0]}` | `{r[1]}` | `{r[2]}` | {r[3]} | {r[4]} | {r[5]} | **{r[6]}** |"
        for r in rows
    )
    _write_md(
        "12_Tratamiento_de_riesgos_PIMS_UNSA.md",
        f"""
# Plan de Tratamiento de Riesgos de Privacidad — UNSA (ISO/IEC 27701:2025 Cláusula 6.1.3)

| **Código Plan** | **Riesgo** | **Control ISO 27701** | **Medida de Tratamiento** | **Responsable** | **Plazo** | **Estado** |
| --- | --- | --- | --- | --- | --- | --- |
{md_rows}
""",
    )


def _save_simple_docx(filename: str, title: str, sections: list[tuple[str, list[str]]]) -> None:
    doc = Document()
    doc.add_heading(title, level=1)
    for heading, paras in sections:
        doc.add_heading(heading, level=2)
        for p in paras:
            doc.add_paragraph(p)
    doc.save(UNSA_DIR / filename)


def gen_13_eipd() -> None:
    sections = [
        ("EIPD-01: Control Biométrico de Asistencia en Comedor Universitario (M2)", [
            "Activo PII: Base de Datos Biométrica del Comedor Universitario (06.04 DBU).",
            "Necesidad y proporcionalidad: La autenticación biométrica reduce suplantaciones en entrega de raciones subvencionadas, pero exige alternativa no biométrica (carné universitario) para garantizar libertad de consentimiento.",
            "Riesgos a titulares: Compromiso irreversible de plantillas dactilares/faciales y exclusión alimentaria ante rechazo biométrico.",
            "Mitigación: Consentimiento expreso por escrito (Ley 29733 Art. 13.5), cifrado AES-256 de plantillas, hash SHA-256 de evidencia y purga semestral.",
        ]),
        ("EIPD-02: Historias Clínicas y Evaluación Psicopedagógica en Bienestar (M2)", [
            "Activo PII: Sistema de Salud y Psicopedagogía Universitaria (06.04.03).",
            "Necesidad y proporcionalidad: Atención médica preventiva anual, seguimiento de discapacidad y prevención de hostigamiento sexual.",
            "Riesgos a titulares: Divulgación indebida de diagnósticos médicos sensibles.",
            "Mitigación: Secreto médico profesional, segregación lógica de historias clínicas (A.3.9), control de acceso RBAC y retención 15 años según NTS MINSA.",
        ]),
        ("EIPD-03: Inscripción de Postulantes Menores de Edad en CEPRUNSA / Admisión (M1)", [
            "Activo PII: Plataforma de Admisión y CEPRUNSA (06.03 Dirección de Admisión).",
            "Necesidad y proporcionalidad: Identificación del postulante menor de 18 años y verificación obligatoria de autorización de padre/tutor legal.",
            "Mitigación: Bloqueo automático R-007 si edad < 18 sin DNI del representante legal y aviso informativo claro.",
        ]),
    ]
    _save_simple_docx("13_EIPD_DPIA_Biometria_Comedor_y_Salud_UNSA.docx", "Evaluación de Impacto en la Protección de Datos (EIPD / DPIA) — UNSA", sections)
    md_body = "\n\n".join(f"## {h}\n\n" + "\n".join(f"- {p}" for p in ps) for h, ps in sections)
    _write_md("13_EIPD_DPIA_Biometria_Comedor_y_Salud_UNSA.md", f"# Evaluación de Impacto en la Protección de Datos (EIPD / DPIA) — UNSA\n\n> Cumplimiento de ISO/IEC 27701:2025 Cláusula A.1.2.6 y D.S. N.° 016-2024-JUS.\n\n{md_body}")


def gen_14_breaches() -> None:
    sections = [
        ("INC-PIMS-2026-01: Envío erróneo de padrón socioeconómico en Bienestar (M2)", [
            "Severidad: ALTA | Estado: Contenido | Afectados: 18 estudiantes becarios.",
            "Causa raíz: Adjunto equivocado en correo administrativo hacia unidad interna.",
            "Acción: Revocación de acceso en buzón receptor, cifrado obligatorio de padrones y notificación evaluada ante ODP.",
        ]),
        ("INC-PIMS-2026-02: Exposición temporal de enlace de CVs en Bolsa de Trabajo (M2)", [
            "Severidad: MEDIA | Estado: Resuelto | Afectados: 12 egresados.",
            "Causa raíz: Permiso público en carpeta de almacenamiento temporal.",
            "Acción: Restricción RBAC inmediata, auditoría de logs de descarga y notificación a titulares.",
        ]),
        ("INC-PIMS-2026-03: Formulario web INFOUNSA sin SSL estricto en subdominio legacy (M4)", [
            "Severidad: MEDIA | Estado: En remediación | Afectados: Tráfico de consultas.",
            "Acción: Renovación de certificado TLS y redirección HTTPS forzada por OTI (05.03).",
        ]),
    ]
    _save_simple_docx("14_Registro_brechas_datos_personales_PII_UNSA.docx", "Registro de Brechas e Incidentes de Datos Personales (PII) — UNSA", sections)
    md_body = "\n\n".join(f"## {h}\n\n" + "\n".join(f"- {p}" for p in ps) for h, ps in sections)
    _write_md("14_Registro_brechas_datos_personales_PII_UNSA.md", f"# Registro de Brechas e Incidentes de Datos Personales (PII) — UNSA\n\n> Gestión de incidentes dentro de las 48 horas según D.S. N.° 016-2024-JUS e ISO/IEC 27701:2025 A.3.12.\n\n{md_body}")


def gen_15_audit_program() -> None:
    sections = [
        ("AUD-PIMS-2026-01: Auditoría Interna de Consentimiento y Avisos Art. 18", [
            "Alcance: Macroprocesos M1, M2, M4, E6 y S5 (22 expedientes verificados con motor AudiCode).",
            "Hallazgos principales: Política 2021 obsoleta, opt-out en INFOUNSA y 2 registros biométricos sin hash SHA-256.",
        ]),
        ("AUD-PIMS-2026-02: Auditoría de Encargados DPA (Tabla A.2) y Derechos ARCO-P", [
            "Alcance: Contratos con Tecnologías Biométricas del Sur S.A.C. y Empleos Globales Perú S.A.",
            "Capacitaciones asociadas: Taller Ley N.° 29733 para OTI/DSA y Capacitación ARCO-P para Mesa de Partes.",
        ]),
    ]
    _save_simple_docx("15_Programa_anual_auditoria_interna_PIMS_UNSA.docx", "Programa Anual de Auditoría Interna PIMS — UNSA 2026", sections)
    md_body = "\n\n".join(f"## {h}\n\n" + "\n".join(f"- {p}" for p in ps) for h, ps in sections)
    _write_md("15_Programa_anual_auditoria_interna_PIMS_UNSA.md", f"# Programa Anual de Auditoría Interna PIMS — UNSA 2026\n\n> Planificación conforme a ISO/IEC 27701:2025 Cláusula 9.2.\n\n{md_body}")


def main() -> None:
    gen_10_objectives_kpis()
    gen_11_risk_eval()
    gen_12_risk_treat()
    gen_13_eipd()
    gen_14_breaches()
    gen_15_audit_program()
    print("Generated 6 operational UNSA templates (10_..15_) in docs/pims-unsa/ and docs/pims-unsa/md/")


if __name__ == "__main__":
    main()
