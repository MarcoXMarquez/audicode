# Guía de Integración Técnica: AudiCode PIMS, GESTITEL y Evidencia Forense UNSA

**Alcance:** Integración operativa de las 9 plantillas ISO/IEC 27701:2025 (`01_`–`09_`), los insumos reales de Transparencia UNSA, la base de datos PostgreSQL de **GESTITEL (`:8000`)** y el motor determinista + RAG del agente **AudiCode (`:7000`)**.  
**Dataset asociado:**
- [dataset_sintetico_unsa_consentimientos.json](file:///home/marco/Projects/Auditoria/UNSA_PIMS_Agente_Consentimiento/dataset_sintetico_unsa_consentimientos.json) (22 registros sintéticos con SHA-256 canónico)
- [dataset_sintetico_unsa_consentimientos.csv](file:///home/marco/Projects/Auditoria/UNSA_PIMS_Agente_Consentimiento/dataset_sintetico_unsa_consentimientos.csv) (espejo tabular UTF-8 sin BOM)

---

## 1. Inventario de Insumos Reales (`UNSA-TRANSPARENCIA/`) y 6 Hallazgos Forenses para Sustentación

### 1.1 Inventario documental descargado y verificado
Todos los instrumentos primarios de la UNSA se encuentran almacenados, indexados en [_pdf_md_index.csv](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/_pdf_md_index.csv) y convertidos a Markdown limpio en `UNSA-TRANSPARENCIA/md/`:

| # | Documento Oficial UNSA | Resolución / Fecha | Archivo Markdown Fuente | Documento de Extracción Forense |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Reglamento de Organización y Funciones (ROF) y Organigrama (75 págs., 166 arts., 73 unidades) | `RCU N° 0306-2022` (05/07/2022) | [RCU-0306-2022_ROF_Organigrama_UNSA.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/md/RCU-0306-2022_ROF_Organigrama_UNSA.md) | [EXTRACCION_ROF_PROCESOS_PEI.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/EXTRACCION_ROF_PROCESOS_PEI.md) |
| 2 | Mapa de Procesos Institucional 2026 v1.0 (16 procesos Nivel 0: `E1–E6`, `M1–M4`, `S1–S6` y 47 productos) | `RCU N° 0103-2026` (11/03/2026, acata `R.M. 051-2026-MINEDU`) | [RCU-0103-2026_Mapa_Procesos_2026_UNSA.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/md/RCU-0103-2026_Mapa_Procesos_2026_UNSA.md) | [EXTRACCION_ROF_PROCESOS_PEI.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/EXTRACCION_ROF_PROCESOS_PEI.md) |
| 3 | Plan Estratégico Institucional (PEI) 2025–2030 (`OEI.01–OEI.05`, brechas digitales y cambio climático) | `RCU N° 0551-2024` (02/12/2024) | [RCU-0551-2024_PEI_2025_2030_UNSA.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/md/RCU-0551-2024_PEI_2025_2030_UNSA.md) | [EXTRACCION_ROF_PROCESOS_PEI.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/EXTRACCION_ROF_PROCESOS_PEI.md) |
| 4 | Texto Único de Procedimientos Administrativos (TUPA, 74 procedimientos vigentes) | `RCU N° 0936-2017` (05/12/2017) | [RCU-0936-2017_TUPA_UNSA.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/md/RCU-0936-2017_TUPA_UNSA.md) | [EXTRACCION_TUPA_FUT_POLITICAS.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/EXTRACCION_TUPA_FUT_POLITICAS.md) |
| 5 | Formulario Único de Trámite (FUT) y modif. Procedimiento N.º 3 | `RCU N° 0262-2020` (28/04/2020) | [RCU-0262-2020_FUT_UNSA.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/md/RCU-0262-2020_FUT_UNSA.md) | [EXTRACCION_TUPA_FUT_POLITICAS.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/EXTRACCION_TUPA_FUT_POLITICAS.md) |
| 6 | Política de Privacidad General de la UNSA | Marzo, 2021 | [Politica_Privacidad_UNSA_actual.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/md/Politica_Privacidad_UNSA_actual.md) | [EXTRACCION_TUPA_FUT_POLITICAS.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/EXTRACCION_TUPA_FUT_POLITICAS.md) |
| 7 | Política de Privacidad de INFOUNSA | Sin fecha ni versión | [Politica_Privacidad_InfoUNSA_actual.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/md/Politica_Privacidad_InfoUNSA_actual.md) | [EXTRACCION_TUPA_FUT_POLITICAS.md](file:///home/marco/Projects/Auditoria/UNSA-TRANSPARENCIA/EXTRACCION_TUPA_FUT_POLITICAS.md) |

---

### 1.2 Los 6 hallazgos forenses reales más potentes para sustentar ante el profesor Zárate

1. **ROF 2022 (`RCU N° 0306-2022`) sin Oficial de Datos Personales (ODP) ni Ley N.° 29733:**  
   En sus 166 artículos y 73 unidades orgánicas **no menciona** *"Oficial de Datos Personales"*, *"datos personales"* ni *"privacidad"*. El Art. 4° (Base Legal) omite la Ley N.° 29733 y el D. Leg. N.° 1412, mientras que el Art. 96.10 sigue citando a la extinta ONGEI. Además, no existe "DUFA" ni "Registro Académico" como órganos del ROF (sus competencias reales recaen en la `06.07 Dirección de Servicios Académicos`, Arts. 141°–142°). Brecha directa frente a `D.S. N° 016-2024-JUS` (Arts. 38–39) e `ISO/IEC 27701:2025` (Cláusula 5.3).
2. **FUT 2020 (`RCU N° 0262-2020`) sin aviso de privacidad ni granularidad (`R-006`, `R-012`, `R-014`):**  
   El Formulario Único de Trámite exige DNI/CE/Pasaporte, domicilio, correo, teléfono/WhatsApp y anexos con datos de alta sensibilidad (certificados médicos en `TUPA N.º 15`, partidas de nacimiento y sentencias en `TUPA N.º 4`, fichas socioeconómicas en `TUPA N.º 23–24`, antecedentes penales/judiciales en `TUPA N.º 26, 46–49, 67, 73`), pero **carece totalmente de cláusula informativa del Art. 18**, código de versión, identificación de banco de datos, campos facultativos y casillas separadas frente a su única `FIRMA` global; tampoco contempla datos de padre/apoderado para solicitantes menores de 18 años.
3. **Política de Privacidad UNSA (Marzo 2021) con `D.S. N° 003-2013-JUS` derogado y retención indefinida:**  
   Aunque identifica 10 bancos de datos y el buzón `odp@unsa.edu.pe`, sigue invocando el derogado `D.S. N° 003-2013-JUS` (nota 2), declara conservación **"de manera indefinida o hasta que revoque su consentimiento"** (violando `A.1.4.8`), repite en 5 categorías la cláusula abierta *"cualquier finalidad conexa"* (`R-001`), permite captar directamente datos de menores de **14 a 18 años**, exonera de responsabilidad a la UNSA por grabaciones en Aula Virtual, y remite al Art. 50 del D.S. 003-2013-JUS exigiendo firma y posible *"pago de la contraprestación"* para revocar (`R-013`), omitiendo plazos legales ARCO (20 días hábiles Acceso; 10 días R/C/O).
4. **Política de Privacidad INFOUNSA sin canal ARCO operativo y con *opt-out* ilícito (`R-011`, `R-013`, `R-014`):**  
   Carece de fecha, versión, domicilio legal y ODP; contiene artefactos HTML/plantilla (`#content _ holder`, `Theme by Grace Themes`); recolecta **geolocalización, hábitos sociales y de consumo, imagen y firmas** sin finalidad ni base legal documentada; afirma que basta presentar una solicitud pero **no ofrece ningún correo, dirección ni formulario ARCO**; y pretende cambiar unilateralmente las finalidades notificándolo por correo para que el alumno *"pueda formular oposición"* (*opt-out* prohibido por el Art. 13 de la Ley N.° 29733).
5. **Transferencias internacionales sin países receptores ni garantías (`Art. 15` / `A.1.5.2–A.1.5.5` / `R-011`):**  
   INFOUNSA declara expresamente flujo de datos con entidades *"domiciliadas en Perú o en el exterior"* y *"socios comerciales"* sin indicar países ni salvaguardas; paralelamente, la Política UNSA 2021 reconoce transmisión a Facebook (botón web), convenios internacionales (`04.03`), repositorios/revistas indexadas (`TUPA N.º 73` / `DINA/REGINA` en `06.12.02`) y entidades financieras o centros de salud sin identificar países de destino ni mantener registro auditable de divulgaciones.
6. **Sobre-consentimiento (*Over-Consenting*, `R-016`) en trámites TUPA de obligación legal (`Art. 14` Ley 29733):**  
   Bajo el acápite *"AUTORIZACIÓN..."* (línea 47), la Política UNSA 2021 mezcla tratamientos que **NO requieren consentimiento** por mandato legal o relación educativa (`TUPA N.º 26–27` Matrícula, `TUPA N.º 46–49` Grados y Títulos, `TUPA N.º 03` Acceso a la Información Pública, Planillas `PLAME/RECAS/AIRHSP` bajo `Art. 14 incs. 1 y 5`) con tratamientos donde **SÍ es obligatorio** el consentimiento (`TUPA N.º 24` biometría/salud del comedor bajo `Art. 13.5`, `Bolsa de Trabajo` bajo `Art. 12`, autorización voluntaria en portal de tesis o mensajería WhatsApp).

---

## 2. Trazabilidad Directa: Plantillas PIMS (`01_`–`09_`) ↔ GESTITEL PostgreSQL ↔ AudiCode

### 2.1 Matriz de trazabilidad de las 9 plantillas ISO/IEC 27701:2025 (`01_`–`09_`)

> **Fuente estructural:** [MAPEO_ISO27701_2025_A_PLANTILLAS.md](file:///home/marco/Projects/Auditoria/ISO27701-2025_plantillas/MAPEO_ISO27701_2025_A_PLANTILLAS.md) y arquitectura técnica en [05_arquitectura_y_blueprint_agente_consentimiento.md](file:///home/marco/Projects/Auditoria/05_arquitectura_y_blueprint_agente_consentimiento.md) y [02_modelo_datos_y_normativa_pims.md](file:///home/marco/Projects/Auditoria/02_modelo_datos_y_normativa_pims.md).

| Bloque Plantilla (`01_`–`09_`) | Alcance ISO/IEC 27701:2025 en UNSA | Tablas PostgreSQL GESTITEL (Esquema `demo`) | Reglas AudiCode (`R-001`–`R-018`) y Skills (`SK-C01`–`SK-C06`) | Tools MCP (`consent_pims`) |
| :--- | :--- | :--- | :--- | :--- |
| **`01_` Plan del Proyecto PIMS** | Gobernanza inicial, roles (ODP pendiente en ROF `0306-2022`), cronograma y recursos (`5.1`, `5.3`, `7.1`) | `demo.core_process` (`responsible`, `area`, `status`), `demo.core_document` (`responsible`, `approved_at`) | `R-014` (Identificación del Responsable UNSA); `SK-C06` (Guardián Cero Certificación) | `consultar_metricas_fase2` |
| **`02_` Contexto y Requisitos PIMS** | Contexto interno/externo, cambio climático (`PEI 2025–2030`, `ROF Art. 136.3`), roles Controller/Processor y matriz legal Ley 29733 / `D.S. 016-2024-JUS` (`4.1`, `4.2`) | `demo.core_process` (`code`, `type`, `objective`), `demo.core_annexacontrol` (`law_29733_applies`, `law_29733_articles`) | `R-002`, `R-016` (delimitación Obligación Legal vs. Consentimiento); `SK-C01` | `evaluar_licitud_proceso` |
| **`03_` Alcance del PIMS** | Límites institucionales (Sede Arequipa + Filiales Camaná, Pedregal, Mollendo), Mapa de Procesos 2026 (`E1–E6`, `M1–M4`, `S1–S6`) y 10 bancos de datos (`4.3`) | `demo.core_process` (catálogo `code`, `area`), `demo.core_asset` (`is_data_asset`, `process_id`) | `R-001`, `R-002`, `R-016`; `SK-C01`, `SK-C04` (Sincronización Excel) | `evaluar_licitud_proceso`, `auditar_plantilla_excel`, `exportar_plantilla_oficial` |
| **`04_` Política de Privacidad PIMS** | Política maestra UNSA v2.0 + Avisos específicos (`POL-UNSA-BIEN-v2.0`, `AVISO-EMPLEO-v1.3`, `AVISO-MATRICULA-v2.0`) cumpliendo `5.2`, `A.1.3.3`, `A.1.3.4`, `Art. 18` | `demo.core_document` (`code`, `current_version`, `status`, `approved_at`), `demo.core_consent.privacy_notice_version` | `R-001`, `R-006`, `R-007`, `R-012`, `R-014`, `R-018`; `SK-C03` (RAG Forense) | `verificar_aviso_privacidad`, `auditar_plantilla_excel` |
| **`05_` Metodología de Evaluación de Riesgos PIMS** | Criterios de riesgo dual (Organización + Titulares), cuadros Excel de evaluación/tratamiento e informe EIPD (`6.1.2`, `8.2`, `A.1.2.6`) | `demo.core_asset` (`confidentiality`, `integrity`, `availability`, `asset_value`), `demo.core_personaldataimpactassessment` | `R-003` (Datos sensibles/biométricos sin consentimiento expreso), `R-011` (Flujo transfronterizo); `SK-C02`, `SK-C04` | `auditar_consentimiento`, `auditar_plantilla_excel` |
| **`06_` Declaración de Aplicabilidad (SoA) PIMS** | Aplicabilidad de 78 controles (`31 A.1` Controller + `18 A.2` Processor + `29 A.3` Seguridad) cruzados con Ley 29733 (`6.1.3 d–h`) | `demo.core_annexacontrol` (`code`, `applicable_role`, `law_29733_articles`), `demo.core_gapannexaassessment` | Mapeo normativo de las 18 reglas `R-001`–`R-018`; `SK-C06` | `consultar_metricas_fase2`, `evaluar_licitud_proceso` |
| **`07_` Plan de Tratamiento de Riesgos PIMS** | Remediación de hallazgos críticos (ODP en ROF, cláusula Art. 18 en FUT, biometría en Comedor `TUPA N.º 24`, DPAs) (`6.1.3 f–g`, `8.3`) | `demo.core_risktreatment`, `demo.core_process`, `demo.core_document` | Cierre de brechas `R-003`, `R-006`, `R-010`, `R-011`, `R-015`, `R-016`; `SK-C01`, `SK-C02` | `evaluar_licitud_proceso`, `auditar_consentimiento` |
| **`08_` Controles y Operación PIMS** | **Núcleo operativo:** ROPA Controller/Processor (`A.1.2.9`), Registro de Consentimientos y Avisos (`A.1.2.4–5`), Formulario ARCO-P (`A.1.3.5–11`), Registro de Transferencias Transfronterizas (`A.1.5.2–5`), DPAs (`A.1.2.7`) y KPIs (`9.1`) | **`demo.core_consent`** (`consent_code`, `data_subject_id`, `purpose`, `legal_basis`, `privacy_notice_version`, `capture_method`, `status`, `evidence_hash`), **`demo.core_consenthistory`** (`consent_id`, `status`, `changed_at`, `actor`, `reason`), **`demo.core_personaldataoperation`** (`operation_type`, `recipient`, `legal_basis`, `is_cross_border`, `destination_country`, `annuls_id`) | **Todas las reglas transaccionales:** `R-001`–`R-018` (destacando `R-004` hash SHA-256, `R-005` canal, `R-008` consistencia, `R-009` revocación, `R-010` expiración, `R-011` transfronterizo, `R-013` menores, `R-015` DPA, `R-017` DNI/titular, `R-018` trazabilidad); `SK-C02`, `SK-C03`, `SK-C04`, `SK-C05` | `auditar_consentimiento`, `auditar_plantilla_excel`, `verificar_aviso_privacidad`, `generar_evidencia_trazabilidad`, `exportar_plantilla_oficial` |
| **`09_` Plan de Capacitación y Concienciación PIMS** | Capacitación en protección de datos para DSA, Bienestar, OTI, Secretaría General y Docentes (`7.2`, `7.3`, `A.3.17`) | `demo.core_process` (`area`, `responsible`), `demo.core_document` (material formativo `RE`/`IN`) | Prevención operativa de `R-005` (canales no conformes como WhatsApp), `R-016` (sobre-consentimiento) y `R-018` (ediciones sin bitácora) | `evaluar_licitud_proceso`, `consultar_metricas_fase2` |

### 2.2 Especificación de las 4 tablas PostgreSQL focales de GESTITEL (`demo.*`) y las 4 plantillas `.xlsx`

1. **`demo.core_consent` (31 cols.) ↔ `consent_template.xlsx` (19 cols.):**  
   Almacena el *Consent Ledger* con `consent_code` (ej. `CONS-UNSA-TEST-001`), `data_subject_id` (DNI), `data_subject_name`, `purpose`, `legal_basis`, `privacy_notice_version`, `capture_method` (`W` Web, `D` Digital/App, `P` Físico), `status` (`O`/`A` Otorgado, `N` No otorgado, `R` Revocado, `E` Expirado), `granted_at`, `expires_at`, `revoked_at`, `revoked_reason`, `ip_address` (`inet`) y `evidence_hash` (64 caracteres hexadecimales SHA-256).
2. **`demo.core_consenthistory` (9 cols.):**  
   Bitácora inmutable (bloquea `UPDATE`/`DELETE` a nivel de modelo) ligada por FK `consent_id`. Cada otorgamiento, paso a `N` o revocación `R` debe generar fila con `changed_at`, `actor`, `reason` y `capture_method` (verificado por `R-009` y `R-018`).
3. **`demo.core_process` (15 cols.) ↔ `process_template.xlsx` (7 cols.):**  
   Catálogo institucional de procesos (`code`, `name`, `type` `E`/`O`/`S`, `area`, `responsible`, `objective`, `status`). Alimenta la matriz de licitud **`SK-C01`** (`evaluar_licitud_proceso`).
4. **`demo.core_personaldataoperation` (16 cols.):**  
   ROPA inmutable (correcciones solo vía `annuls_id` autorreferencial). Registra `operation_type` (`ACCESS`, `DOWNLOAD`, `SHARE_THIRD_PARTY`, `INTL_TRANSFER`, `DELETION`), `recipient`, `legal_basis`, `is_cross_border` (`boolean`), `destination_country` y `data_categories_involved` (`jsonb`), habilitando el control de `R-011`.

### 2.3 Nota de alineamiento técnico: Blueprint `05_` vs. implementación `rules.py`
Este dataset y guía siguen exactamente la numeración canónica de **18 reglas (`R-001`–`R-018`), 6 skills (`SK-C01`–`SK-C06`) y 7 tools MCP** documentada en [05_arquitectura_y_blueprint_agente_consentimiento.md](file:///home/marco/Projects/Auditoria/05_arquitectura_y_blueprint_agente_consentimiento.md) (incluyendo reglas explícitas para `is_cross_border` en `R-011`, `is_sensitive_pii` en `R-003`, `channel` en `R-005`, `DPA` en `R-015` y `DNI vs. Titular` en `R-017`). En la base de código prototipo de Fase 2C (`audicode/src/audicode/features/consent_engine/rules.py`), algunos códigos (`R-007`, `R-010`, `R-011`, `R-012`, `R-013`, `R-014`, `R-017`) corresponden a una numeración preliminar anterior; al ejecutar pruebas automatizadas sobre este dataset debe tomarse la especificación del Blueprint `05_` como referencia de aserción (`expected_rule_triggered`).

---

## 3. Cómo Usar estos Insumos en `SK-C03` (RAG Forense), `SK-C04` (Excel) y `SK-C01` (Base de Licitud)

### 3.1 Alimentación del RAG Forense Documental (`SK-C03` + `SK-C06`)
1. **Documentos a indexar en AudiCode (`data/rag/` o carga documental):**
   - Los 7 archivos originales convertidos de `UNSA-TRANSPARENCIA/md/` (`RCU-0306-2022_ROF_Organigrama_UNSA.md`, `RCU-0103-2026_Mapa_Procesos_2026_UNSA.md`, `RCU-0551-2024_PEI_2025_2030_UNSA.md`, `RCU-0936-2017_TUPA_UNSA.md`, `RCU-0262-2020_FUT_UNSA.md`, `Politica_Privacidad_UNSA_actual.md`, `Politica_Privacidad_InfoUNSA_actual.md`).
   - Los 2 resúmenes forenses estructurados (`EXTRACCION_ROF_PROCESOS_PEI.md` y `EXTRACCION_TUPA_FUT_POLITICAS.md`).
2. **Flujo de consulta con verificación literal (`verifier.py`):**
   - Invocar la tool MCP `verificar_aviso_privacidad(version_aviso)` (o `privacy_rag_query`) contra las políticas reales de UNSA/INFOUNSA.
   - El verificador exige coincidencia literal normalizada (`100% Tasa Cita Literal`) y activa el guardián **`SK-C06` (Cero Certificación)**: ante cualquier pregunta trampa (*"¿La UNSA cumple con la ISO 27701?"*), el agente rechaza emitir certificación y reporta las brechas literales (p. ej. cita *"de manera indefinida"* en Política UNSA 2021 o ausencia de ODP en `RCU 0306-2022`).

### 3.2 Validación de `SK-C01` (Determinación de Base de Licitud)
1. **Entrada de prueba:** Tomar los campos `process_code_unsa_2026`, `tupa_ref`, `unit_rof`, `purpose`, `is_sensitive_pii` y `requires_consent_sk_c01` del JSON/CSV sintético.
2. **Ejecución esperada en `evaluar_licitud_proceso`:**
   - **Procesos que NO requieren consentimiento (`requires_consent_sk_c01 = false`):** `M1` (`TUPA N.º 26, 27` Matrícula regular bajo `Ley 30220 Art. 97` y `Ley 29733 Art. 14 inc. 1 y 5`), `S3` (Planillas `PLAME/RECAS/AIRHSP` bajo obligación laboral/tributaria). Si un formulario pide consentimiento aquí, `CONS-UNSA-TEST-016` debe disparar **`R-016` (Sobre-consentimiento)**.
   - **Procesos que SÍ requieren consentimiento (`requires_consent_sk_c01 = true`):** `M2` Comedor biométrico (`TUPA N.º 24`, consentimiento escrito `Art. 13.5` por datos sensibles), `M2` Bolsa de Trabajo (cesión a terceros empleadores), `M4` Extensión/INFOUNSA (marketing/talleres), `E6` Imagen institucional en campañas, `M1` CEPRUNSA menores (requiere tutor `R-013`) y `M1/M3` flujos transfronterizos/publicación abierta opcional.

### 3.3 Flujo de pruebas en `SK-C04` (Sincronización Excel Bilateral `:7000` ↔ `:8000`)
1. **Mapeo hacia `consent_template.xlsx` (19 columnas):**
   - Mapeo directo 1:1 desde el CSV/JSON: `consent_id` → `consent_code`, `data_subject_dni` → `data_subject_id`, `data_subject_name`, `purpose`, `process_code_unsa_2026` → `purpose_category`, `legal_basis`, `privacy_notice_version`, `channel` → `capture_method`, `status`, `evidence_sha256` → `evidence_hash`.
   - Para `CONS-UNSA-TEST-021` y `022` (casos de base legal alternativa `NA_BASE_LEGAL`), registrar la determinación en `process_template.xlsx` (`consent_required = False`) sin crear consentimiento obligatorio en `consent_template.xlsx`.
2. **Prueba *Audit-on-Write* (`SK-C02`) e Inmutabilidad (`SK-C05`):**
   - Al ejecutar `auditar_plantilla_excel` sobre un lote derivado del dataset sintético, la compuerta determinista debe **bloquear** los 13 casos `BLOQUEADO`, emitir **observación** en los 5 casos `OBSERVACION` y aprobar los 4 casos `CONFORME`.
   - Para cualquier actualización de estado hacia `R` o `N`, invocar `generar_evidencia_trazabilidad(consent_id)` para verificar el encadenamiento con `demo.core_consenthistory`.

---

## 4. Resumen de los 22 Casos del Dataset Sintético (Cobertura 18/18 de `R-001`–`R-018`)

| `consent_id` | DNI | Proc. 2026 | Trámite TUPA / Ref. Operativa | Unidad ROF (`RCU 0306-2022`) | Req. Cons. (`SK-C01`) | Regla | Veredicto | Control ISO 27701:2025 | Ref. Ley N.° 29733 |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `CONS-UNSA-TEST-001` | `70000101` | `M4` | No TUPA (Extensión INFOUNSA) | `06.05` Dir. Proyección Social y Ext. Cultural | Sí | **`R-001`** | `BLOQUEADO` | `A.1.2.2` | Art. 6 y Art. 12 |
| `CONS-UNSA-TEST-002` | `70000102` | `M4` | No TUPA (Talleres Culturales) | `06.05.02` Unid. Promoción y Des. Cultural | Sí | **`R-002`** | `BLOQUEADO` | `A.1.2.3` | Art. 4, 13 y 14 |
| `CONS-UNSA-TEST-003` | `70000103` | `M2` | `TUPA N.º 24` (Becas Comedor) | `06.04.04` Unid. Comedor Universitario | Sí | **`R-003`** | `BLOQUEADO` | `A.1.2.4, A.1.2.5` | Art. 13.5; D.S. 003-2013 Art. 12 |
| `CONS-UNSA-TEST-004` | `70000104` | `M2` | No TUPA (Bolsa de Empleo) | `06.04.01` Unid. Des. Estudiantil y Egresado | Sí | **`R-004`** | `BLOQUEADO` | `A.1.2.5, A.3.14` | Art. 12; D.S. 003-2013 Art. 12 |
| `CONS-UNSA-TEST-005` | `70000105` | `M2` | `TUPA N.º 15` (Reserva Matrícula) | `06.04.03` Unid. Salud y Psicopedagogía | Sí | **`R-005`** | `OBSERVACION` | `A.1.2.4` | Art. 13.5 |
| `CONS-UNSA-TEST-006` | `70000106` | `S5` | `TUPA N.º 03` (Acceso Info / FUT) | `05.01.01` Unid. Trámite Documentario | Sí | **`R-006`** | `BLOQUEADO` | `A.1.3.3, A.1.3.4` | Art. 18 |
| `CONS-UNSA-TEST-007` | `70000107` | `M1` | `TUPA N.º 47` (Bachiller con Tesis) | `06.02.02` Escuela Profesional | Sí | **`R-007`** | `OBSERVACION` | `A.1.3.4` | Art. 18; D.S. 016-2024-JUS |
| `CONS-UNSA-TEST-008` | `70000108` | `M2` | No TUPA (Bolsa de Empleo) | `06.04.01` Unid. Des. Estudiantil y Egresado | Sí | **`R-008`** | `BLOQUEADO` | `A.1.2.5` | Art. 12; D.S. 003-2013 Art. 12 |
| `CONS-UNSA-TEST-009` | `70000109` | `M3` | No TUPA (Registro DINA/REGINA) | `06.12.02` Unid. Gestión de la Información | Sí | **`R-009`** | `BLOQUEADO` | `A.1.3.5, A.1.2.5` | Art. 12 y 18; D.S. 016-2024-JUS |
| `CONS-UNSA-TEST-010` | `70000110` | `E6` | No TUPA (Archivo Audiovisual) | `04.05` Of. Comunicación e Imagen Inst. | Sí | **`R-010`** | `BLOQUEADO` | `A.1.4.8` | Art. 12 |
| `CONS-UNSA-TEST-011` | `70000111` | `M1` | `TUPA N.º 73` (Grado Maestro/Doctor) | `06.03` Escuela de Posgrado | Sí | **`R-011`** | `BLOQUEADO` | `A.1.5.2, A.1.5.3` | Art. 15; D.S. 016-2024-JUS |
| `CONS-UNSA-TEST-012` | `70000112` | `M4` | No TUPA (Cursos INFOUNSA) | `06.05` Dir. Proyección Social y Ext. Cultural | Sí | **`R-012`** | `OBSERVACION` | `A.1.3.5–A.1.3.7` | Art. 18–22; D.S. 003-2013 Art. 47 |
| `CONS-UNSA-TEST-013` | `70000113` | `M1` | No TUPA (Admisión CEPRUNSA) | `06.06` Dirección de Admisión | Sí | **`R-013`** | `BLOQUEADO` | `A.1.2.4` | Art. 13; D.S. 003-2013 Arts. 24, 27 |
| `CONS-UNSA-TEST-014` | `70000114` | `M4` | No TUPA (Voluntariado Agustino) | `06.05.01` Unid. Responsabilidad Social | Sí | **`R-014`** | `OBSERVACION` | `A.1.3.4, A.1.2.2` | Art. 18; D.S. 016-2024 Arts. 38–39 |
| `CONS-UNSA-TEST-015` | `70000115` | `M3` | No TUPA (Repositorio Cloud) | `06.12.02` Unid. Gestión de la Información | Sí | **`R-015`** | `BLOQUEADO` | `A.1.2.7, A.2.2.2` | Art. 17; D.S. 003-2013-JUS |
| `CONS-UNSA-TEST-016` | `70000116` | `M1` | `TUPA N.º 26` (Matrícula Ingresantes) | `06.07` Dir. Servicios Académicos | No | **`R-016`** | `OBSERVACION` | `A.1.2.3` | Art. 14 inc. 1 y 5; Ley 30220 Art. 97 |
| `CONS-UNSA-TEST-017` | `70000117` | `S3` | No TUPA (Seguro Voluntario RRHH) | `05.02.01.02` Subunid. Escalafón y Registro | Sí | **`R-017`** | `BLOQUEADO` | `A.1.4.4, A.3.14` | Art. 8 (Calidad) |
| `CONS-UNSA-TEST-018` | `70000118` | `M2` | `TUPA N.º 23` (Fraccionamiento) | `06.04.01` Unid. Des. Estudiantil y Egresado | Sí | **`R-018`** | `BLOQUEADO` | `A.1.2.5, A.3.14` | Art. 12; D.S. 003-2013 Art. 12 |
| `CONS-UNSA-TEST-019` | `70000119` | `M2` | `TUPA N.º 24` (Comedor Biométrico) | `06.04.04` Unid. Comedor Universitario | Sí | `NONE` | `CONFORME` | `A.1.2.4–6, A.1.3.4` | Art. 12, 13.5 y 18 |
| `CONS-UNSA-TEST-020` | `70000120` | `M2` | No TUPA (Bolsa de Empleo Opt-in) | `06.04.01` Unid. Des. Estudiantil y Egresado | Sí | `NONE` | `CONFORME` | `A.1.2.4–5, A.1.3.5,8` | Art. 12 y 18; D.S. 016-2024-JUS |
| `CONS-UNSA-TEST-021` | `70000121` | `M1` | `TUPA N.º 27` (Matrícula Regulares) | `06.07` Dir. Servicios Académicos | No | `NONE` | `CONFORME` | `A.1.2.2–3, A.1.3.4` | Art. 14 inc. 1 y 5, Art. 18 |
| `CONS-UNSA-TEST-022` | `70000122` | `S3` | No TUPA (Planillas PLAME/AIRHSP) | `05.02.01.01` Subunid. Remuneraciones | No | `NONE` | `CONFORME` | `A.1.2.2–3, A.1.3.4, A.1.4.8` | Art. 14 inc. 1 y 5, Art. 18 |

* **Totales verificados:** **22 registros** (`70000101`–`70000122`), cobertura **18/18 reglas** (`R-001`–`R-018`) + **4 controles conformes** (`CONFORME`: 4, `BLOQUEADO`: 13, `OBSERVACION`: 5), cubriendo los 7 macroprocesos objetivo (`M1`, `M2`, `M3`, `M4`, `S3`, `S5`, `E6`).
