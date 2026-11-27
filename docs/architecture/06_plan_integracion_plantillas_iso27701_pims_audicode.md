# Plan Técnico de Integración: Paquete de 39 Plantillas ISO/IEC 27701:2025 en el PIMS (GESTITEL) y en el Agente de Consentimiento (AudiCode)

**Documento:** `06_plan_integracion_plantillas_iso27701_pims_audicode.md`  
**Estándar Normativo:** ISO/IEC 27701:2025 (2.ª edición, Cláusulas `4–10`, Anexo A [78 controles: `31 A.1 + 18 A.2 + 29 A.3`] y Anexo B) · ISO/IEC 27001:2022 · Ley N.° 29733 (LPDP Perú) y su Reglamento vigente (`D.S. N.° 016-2024-JUS`)  
**Alcance del Sistema:** Monorepo UNSA PIMS — **GESTITEL (`apps/gestitel`, puerto `:8000`)**, **PostgreSQL Unificado (`gestitel_db`, esquema `demo`, puerto `:5433`)** y **AudiCode Workbench / Agente de Consentimiento (`apps/audicode`, puerto `:7000`)**  
**Insumo Base:** [`docs/templates/iso-27701-2025/`](../templates/iso-27701-2025/MAPEO_ISO27701_2025_A_PLANTILLAS.md) (39 plantillas en blanco homologadas al diseño corporativo `iso-27001-2013` + comentarios nativos OOXML de `Marco Marquez` [`MM`]: `33 .docx` + `6 .xlsx` con fórmulas + `39 .md` espejo) y [`docs/pims-unsa/`](../pims-unsa/README_INTEGRACION_AUDICODE_GESTITEL.md) (9 instancias UNSA homologadas al mismo estándar visual y de comentarios OOXML)  
**Estado:** Plan Maestro de Arquitectura e Implementación v1.1 (Actualizado tras homologación OOXML `iso-27001-2013` y modularizado por fases con DoD — Sin Modificaciones de Código)  
**Fecha:** 26 de noviembre de 2026

---

## Planes Modulares por Fase (Con Definition of Done — DoD)

Para facilitar la ejecución incremental y auditoría por hitos, este plan maestro se encuentra desglosado en **6 documentos modulares** autocontenidos bajo [`docs/architecture/plan-integracion-27701/`](plan-integracion-27701/00_indice_y_arquitectura.md):

| Módulo / Fase | Alcance | Hard Gates | Documento |
| :--- | :--- | :---: | :--- |
| **Índice y Arquitectura** | Visión TO-BE, anatomía OOXML, matriz por Tiers y DoD global | `G-01..G-07` | [`00_indice_y_arquitectura.md`](plan-integracion-27701/00_indice_y_arquitectura.md) |
| **Fase 0** | Manifiesto `template_manifest.json` (39/39), `rules_catalog.py` (`R-001`–`R-018`) y `PIMS_TEMPLATES_ROOT` | `G-01` | [`fase_0_manifiesto_y_alineamiento_normativo.md`](plan-integracion-27701/fase_0_manifiesto_y_alineamiento_normativo.md) |
| **Fase 1** | Migración SQL `demo.*`, motor OOXML `pims_template_engine`, router `/api/pims-templates/*`, sin `limit=20` | `G-01`, `G-04` | [`fase_1_infraestructura_gestitel_y_motor_plantillas.md`](plan-integracion-27701/fase_1_infraestructura_gestitel_y_motor_plantillas.md) |
| **Fase 2** | 10 plantillas T1, `document_auditor.py` v2, 3 namespaces RAG, 6 tools MCP y Workbench `:7000` | `G-02`, `G-05`, `G-06` | [`fase_2_audicode_nucleo_consentimiento_rag_mcp.md`](plan-integracion-27701/fase_2_audicode_nucleo_consentimiento_rag_mcp.md) |
| **Fase 3** | 17 plantillas T2, migración PG de módulos GESTITEL, `pims_excel_sync` (6 `.xlsx`), SoA/Checklists y `R-019`–`R-026` | `G-02`, `G-03`, `G-04` | [`fase_3_riesgos_soa_brechas_kpis_y_auditoria.md`](plan-integracion-27701/fase_3_riesgos_soa_brechas_kpis_y_auditoria.md) |
| **Fase 4** | 12 plantillas T3, mapa 15 pasos `#02`, PDCA (`#10`–`#13`), 30 borradores UNSA y suite E2E Playwright | `G-01..G-07` | [`fase_4_cierre_pdca_unsa_y_validacion_e2e.md`](plan-integracion-27701/fase_4_cierre_pdca_unsa_y_validacion_e2e.md) |

---

## Índice de Contenidos

1. [Resumen Ejecutivo y Diagnóstico AS-IS vs. TO-BE](#1-resumen-ejecutivo-y-diagnóstico-as-is-vs-to-be)
2. [Inventario Estructural y Taxonomía de las 39 Plantillas ISO/IEC 27701:2025](#2-inventario-estructural-y-taxonomía-de-las-39-plantillas-isoiec-277012025)
3. [Cómo Incluir las 39 Plantillas en el PIMS (GESTITEL `:8000` + PostgreSQL `demo.*`)](#3-cómo-incluir-las-39-plantillas-en-el-pims-gestitel-8000--postgresql-demo)
4. [Cómo Usará AudiCode y el Agente de Consentimiento las Plantillas (`:7000`)](#4-cómo-usará-audicode-y-el-agente-de-consentimiento-las-plantillas-7000)
5. [Flujos Operativos End-to-End (Casos de Uso UNSA)](#5-flujos-operativos-end-to-end-casos-de-uso-unsa)
6. [Hoja de Ruta de Implementación por Fases (Roadmap)](#6-hoja-de-ruta-de-implementación-por-fases-roadmap)
7. [Riesgos Técnicos, Normativos y Contramedidas](#7-riesgos-técnicos-normativos-y-contramedidas)
8. [Anexo Técnico: Manifiesto Declarativo, Contratos API/MCP y Hard Gates](#8-anexo-técnico-manifiesto-declarativo-contratos-apimcp-y-hard-gates)

---

## 1. Resumen Ejecutivo y Diagnóstico AS-IS vs. TO-BE

El repositorio dispone actualmente en `docs/templates/iso-27701-2025/` de un paquete documental completo y auditado de **39 plantillas PIMS** alineadas al 100 % con la **2.ª edición autónoma de ISO/IEC 27701:2025** (Cláusulas `4.1–10.2` y los **78 controles** del Anexo A diferenciados por rol: **Responsable / *PII Controller*** [`31`], **Encargado / *PII Processor*** [`18`] y **Comunes de Seguridad de Privacidad** [`29`]). Cada plantilla existe simultáneamente en formato ofimático editable (`33 .docx` y `6 .xlsx` con validaciones y fórmulas) y en un espejo estructurado Markdown (`39 .md` en subcarpetas `md/`) con marcadores explícitos `[corchetes]` y notas de guía (`[^c1]`–`[^c15]`).

Sin embargo, el análisis directo del código fuente de **GESTITEL (`apps/gestitel`)** y **AudiCode (`apps/audicode`)** revela que dichas 39 plantillas **aún no están integradas operativamente en la plataforma**: permanecen como documentación estática en `docs/templates/`, y solo **9 de ellas** han sido instanciadas manualmente para la UNSA en `docs/pims-unsa/`.

### 1.1 Diagnóstico Técnico del Estado Actual (AS-IS)

| Dimensión | Estado Actual Verificado en Código (`AS-IS`) | Brecha frente al Paquete de 39 Plantillas (`TO-BE`) |
| :--- | :--- | :--- |
| **GESTITEL — Plantillas y Gestión Documental** (`apps/gestitel/server/app/routes/documents_routes.py`, `resource/template/`, `public/media/documents/`) | Solo gestiona **4 plantillas `.xlsx` transaccionales** (`document`, `process`, `asset`, `consent`) y **6 `.docx` estáticos** (`POL-SGSI-UNSA-001.docx`, `POL-PIMS-UNSA-002.docx`, `MAN-CONSENT-UNSA-003.docx`, `PRO-ARCO-UNSA-001.docx`, `SOA-UNSA-001.docx`, `Declaracion_de_aplicabilidad_ES.docx`). Además, `documents_routes.py` impone un límite fijo `document_limit: 20` y devuelve versiones simuladas (*hardcoded*) en `GET /api/documents/{id}/versions/`. | No existe catálogo ni ciclo de instanciación para las 39 plantillas ISO/IEC 27701:2025; no existe selección por **perfil de rol PIMS** (`4.1`: Completo / Controller / Processor); el tope de 20 documentos bloquea alojar el paquete mínimo de 39 documentos; `demo.core_documentversion` existe en PostgreSQL pero no se consulta. |
| **GESTITEL — Exportaciones de Módulos PIMS** (`arcop_routes.py`, `audits_routes.py`, `incidents_routes.py`, `risks_routes.py`, `trainings_routes.py`, `gap_annex_routes.py`) | Cada módulo genera hojas `.xlsx` planas al vuelo con `openpyxl.Workbook()` sin formato normativo, sin fórmulas de doble impacto ni pestañas de catálogos, y la mayoría de estos módulos operan sobre listas en memoria (`state.*_db`) pese a que existen 59 tablas reales en `demo.*` (`01_init_gestitel_db.sql`). | No se reutilizan los 6 libros `.xlsx` normativos (ROPA Controller `#28`, ROPA Processor `#33`, Transferencias `#32`, Evaluación de Riesgos `#15` con 200 fórmulas, Tratamiento `#16` con 100 fórmulas, Matriz Objetivos/KPIs `#38`) ni los formularios `.docx` oficiales (EIPD `#29`, Consentimiento `#30`, ARCO `#31`, Brechas `#37`, Auditoría `#23–#27`, NC `#13`). |
| **AudiCode — Motor de Plantillas** (`apps/audicode/src/audicode/features/consent_engine/gestitel_templates.py`) | Solo reconoce los 4 `.xlsx` transaccionales de GESTITEL (`DOCUMENT_COLS`, `PROCESS_COLS`, `ASSET_COLS`, `CONSENT_COLS`). | Desconoce la existencia de las 39 plantillas ISO/IEC 27701:2025, sus 40+ marcadores `[corchetes]` compartidos, sus esquemas de secciones/tablas y sus 6 libros Excel multi-pestaña. |
| **AudiCode — Auditor Forense Documental** (`document_auditor.py`, `deterministic_handlers.py`, `web/js/features/consent/views/documents.js`) | Solo audita **2 tipos documentales** (`privacy_notice` contra 6 elementos del Art. 18 Ley 29733 y `processor_dpa` contra 8 cláusulas citadas como `§7.2.7` de la edición 2019). Las cláusulas modelo de subsanación (`MODEL_CLAUSES_ART18`, `MODEL_CLAUSES_DPA`) están hardcodeadas en Python y JavaScript. | La plantilla `#30` de ISO/IEC 27701:2025 exige **13 elementos (`B.1.3.3`)** en el Aviso de Privacidad (no solo 6); la plantilla `#34` cubre **10 controles de Tabla A.2** (incluidos `A.2.2.4` marketing, `A.2.2.5` instrucciones infractoras, `A.2.4.2` archivos temporales y `A.2.5.9` cambios de subencargados). Ninguna de las otras 37 plantillas (EIPD, ROPA, ARCO, Brechas, SoA, Riesgos, Auditoría, NC) tiene rúbrica de auditoría. |
| **AudiCode — Reglas y Normativa** (`rules.py` vs. `deterministic_handlers.py` vs. Blueprint `05_`) | Existen **3 numeraciones parcialmente desalineadas** entre `rules.py` (`R-002` expirado, `R-007` menor, `R-010` sensibles, `R-011` casilla premarcada), `deterministic_handlers.py` (`R-004` menor, `R-006` biométrico, `R-009` hash) y Blueprint `05_` (`R-003` sensibles, `R-011` transfronterizo, `R-013` menores). Además persisten referencias a `ISO 27701 §7.2.x` (2019) y al derogado `D.S. 003-2013-JUS`. | Se requiere reconciliación canónica `R-001`–`R-018` + extensión `R-019`–`R-026` vinculada directamente a códigos ISO/IEC 27701:2025 (`A.1.x`, `A.2.x`, `A.3.x`, Cl. `4–10`) y `D.S. N.° 016-2024-JUS`. |
| **AudiCode — RAG, Skills y MCP** (`sqlite_backend.py`, `rag_manager.py`, `skills/`, `mcp/servers/consent_pims_server.py`) | Posee FTS5 (`ce_doc_fragments_fts`) + `VectorRAG` (ChromaDB), **14 skills publicadas** en `apps/audicode/skills/` (6 de consentimiento + 8 de privacidad general ISO 27701:2025) y **7 tools MCP** en `consent_pims_server.py`. | Las 14 skills no referencian ni instancian las 39 plantillas; no hay separación de *namespaces* RAG entre plantillas maestras en blanco y documentos reales aprobados (riesgo de alucinación/falsa evidencia en `verifier.py`); faltan tools MCP para catálogo, instanciación, auditoría y remediación de plantillas. |
| **Adaptación UNSA** (`docs/pims-unsa/`) | Ya existen **9 documentos UNSA** (`01_`–`09_`) en `.docx`/`.xlsx`/`.md` homologados al diseño `iso-27001-2013` + comentarios nativos OOXML (`Marco Marquez`), más el dataset sintético de 22 registros. | Quedan **30 plantillas** sin instancia UNSA y las 9 ya elaboradas no se sincronizan automáticamente con las tablas PostgreSQL de GESTITEL ni con el catálogo documental de AudiCode. |

### 1.2 Visión Arquitectónica Objetivo (TO-BE)

La integración seguirá el principio rector de **Single Source of Truth (SSOT)** preservando la arquitectura híbrida de dos capas de AudiCode (`< 5 ms` determinista + RAG/LLM local/cloud) y la convergencia sobre PostgreSQL `demo.*`:

```mermaid
flowchart TB
    subgraph SSOT["1. Repositorio Maestro de Plantillas (Solo Lectura)"]
        TPL_DIR["docs/templates/iso-27701-2025/\n33 .docx + 6 .xlsx + 39 .md"]
        MANIFEST["template_manifest.json\nCatálogo declarativo (39 IDs,\nCláusulas 4-10, Anexo A, Roles C/P/A,\nPlaceholders, Rúbricas, SHA-256)"]
        TPL_DIR --> MANIFEST
    end

    subgraph ENGINE["2. Motor Compartido PIMS Template Engine (Python)"]
        RENDER["Renderizador OOXML Multi-formato\n- .docx (run-safe & comment-aware)\n- .xlsx (fórmulas intactas, row 3/4)\n- strip comentarios OOXML al pasar a 'V'"]
        RUBRIC["Motor de Rúbricas Deterministas\n- Validador estructural por plantilla\n- Detector [placeholders] residuales\n- Reglas R-001..R-026 (< 5 ms)"]
        RESOLVER["Resolvedor de Contexto\nPerfil Org + Datos vivos DB\n(ROPA, SoA, Consent Ledger, ARCO)"]
        MANIFEST --> RENDER
        MANIFEST --> RUBRIC
        RESOLVER --> RENDER
    end

    subgraph GESTITEL["3. PIMS Operativo — GESTITEL (:8000)"]
        G_API["FastAPI Routers\n/api/pims-templates/*\n+ 11 Módulos PIMS"]
        G_UI["React SPA\nBiblioteca ISO 27701:2025\nSelector Rol 4.1 (C/P/Ambos)\nAsistente de Instanciación"]
        G_FS["Media Storage Versionado\ninstances/{tenant}/{code}/v{ver}/"]
        G_UI <--> G_API
        G_API <--> G_FS
    end

    subgraph DB["4. Capa de Persistencia Unificada"]
        PG[("PostgreSQL 16 (:5433) — gestitel_db (demo.*)\ncore_pimstemplate | core_templateinstance\ncore_organizationprofile | core_document*\ncore_consent* | core_process | core_arcorequest\ncore_incident | core_audit* | core_risk*")]
        SQLITE[("SQLite AudiCode + FTS5\n3 Namespaces RAG:\n- ns:normativa_plantillas\n- ns:evidencia_institucional\n- ns:instancias_borrador")]
    end

    subgraph AUDICODE["5. Agente de Consentimiento y Auditor — AudiCode (:7000)"]
        A_API["FastAPI /api/ce/*\n+ /api/ce/pims-templates/*"]
        A_MCP["MCP Server consent_pims\n13 Tools (7 actuales + 6 plantillas)"]
        A_SKILLS["17 Skills ISO 27701:2025\n(14 existentes + 3 nuevas)"]
        A_RAG["RAG Forense + verifier.py\n+ Guardián SK-C06 (Cero Certificación)"]
        A_LLM["LLM Híbrido\nOllama (qwen2.5-coder:7b) / Gemini"]
        A_UI["Workbench UI (:7000)\nVisor Comparativo + Matriz 39 Plantillas\n+ Copiloto PIMS"]
        A_UI <--> A_API
        A_API <--> A_MCP
        A_API <--> A_SKILLS
        A_API <--> A_RAG
        A_RAG <--> A_LLM
    end

    G_API <--> RENDER
    G_API <--> PG
    RESOLVER <--> PG
    A_API <--> RUBRIC
    A_API <--> RENDER
    A_API <--> PG
    A_API <--> SQLITE
    G_UI -. "Deep Link (?view=templates&tpl=)" .-> A_UI
    A_UI -. "Deep Link (?tab=documents&instance=)" .-> G_UI
```

---

## 2. Inventario Estructural y Taxonomía de las 39 Plantillas ISO/IEC 27701:2025

### 2.1 Anatomía Técnica Verificada de las 39 Plantillas

El análisis automatizado de las 39 plantillas (`33 .docx` + `6 .xlsx` + `39 .md`) tras su homologación visual al estándar `iso-27001-2013` confirmó una estructura altamente homogénea y apta para automatización:

1. **Encabezado, Portada y Metadatos Normalizados (`39/39` plantillas):** Todas contienen cabecera (`[nombre de la organización] | [nivel de confidencialidad]`, Calibri `10 pt` con borde negro `0.5 pt`), logotipo (`[logo de la organización]`), ficha tabular de control sin fila cabecera `'Campo | Valor'` (fila `0` inicia directamente en `Código:`, bordes horizontales `0.5 pt` negros con `Versión`, `Fecha de la versión`, `Creado por`, `Aprobado por`, `Nivel de confidencialidad`, `Rol PIMS aplicable`) y pie de página (`ver. [versión] del [fecha]` + `Página X de Y`). En `.docx`, las portadas activan `<w:titlePg/>` (con `footer2.xml` en pág. 1; excepción en los 6 apéndices tabulares puros `#07`, `#13`, `#23`, `#25–#27`) y márgenes de `2.5 cm` (`1417 dxa`).
2. **Bloques Comunes de Control Documental (`7.5` y `A.3.14`) y Comentarios Nativos OOXML:** Tabla `Historial de modificaciones` pre-estructurada a 8 filas (`fila 0` cabecera, `fila 1` guía `0.1 | Marco Marquez`, `filas 2–7` vacías), campo complejo nativo `TOC \o "1-3" \h \z \u` (`updateFields=true`), sección `Gestión de registros guardados en base a este documento` (cabecera `#F2F2F2` negrita+cursiva), tablas operativas con cabecera `#D9D9D9` (`#0070C0` en tablas de controles SoA `#18–#20`) y bloque de `Aprobación / [firma]`. Las notas guía dejaron de ser texto plano al final del Word/Excel: ahora residen como **comentarios nativos OOXML** (`word/comments.xml`, `commentsExtended.xml`, `people.xml`, `w:commentRangeStart/End/Reference` en `.docx`; `xl/comments1.xml` + `xl/drawings/vmlDrawing1.vml` en `.xlsx`) firmados por **`Marco Marquez` (`MM`)**, mientras que los `39 .md` conservan `## Notas y comentarios de la plantilla` (`[^cN]: **Marco Marquez:** ...`) para previsualización e instrucciones LLM.
3. **40+ Marcadores `[corchetes]` Compartidos (Autocompletables desde un Perfil Institucional único):**
   - Presentes en 34–39 plantillas: `[fecha]`, `[versión]`, `[nivel de confidencialidad]`, `[nombre de la organización]`, `[firma]`, `[logo de la organización]`.
   - Presentes en 10–27 plantillas: `[cargo]`, `[nombre]`, `[nombre y cargo]`, `[DD-MM-AAAA]`, `[código del documento]`, `[cargo del aprobador]`, `[nombre del aprobador]`, `[alta dirección]`.
   - Presentes en 6–9 plantillas: `[Delegado de Protección de Datos / DPO]`, `[cargo / DPO]`, `[cargo del responsable]`, `[3 años / plazo legal aplicable]`.
4. **6 Libros Excel Especializados (`.xlsx`) con Fórmulas, Estilo `Calibri`/`#D9D9D9` y Desfase Real de Filas:**
   - Todos los libros usan tipografía `Calibri`, cabeceras `#D9D9D9` con texto negro negrita, bordes finos `#000000`, `<headerFooter>` corporativo de impresión y comentarios nativos de celda (`Marco Marquez`). La fila de cabecera tabular inicia en **`header_row = 3` (`first_data_row = 4`)** en `#15`, `#28`, `#32`, `#33`, `#38` y en **`header_row = 4` (`first_data_row = 5`)** en `#16`:
   - `#15` `Apendice_1_Cuadro_de_evaluacion_de_riesgos_PIMS_ES.xlsx` (4 pestañas, **200 fórmulas**, doble impacto `MAX(Org, Titulares)` + `Nivel = Consecuencia + Probabilidad`).
   - `#16` `Apendice_2_Cuadro_de_tratamiento_de_riesgos_PIMS_ES.xlsx` (5 pestañas con los **78 controles** `A.1/A.2/A.3`, **100 fórmulas** de riesgo residual).
   - `#28` `Registro_de_actividades_de_tratamiento_ROPA_Controller_ES.xlsx` (3 pestañas: `ROPA Controller` [14 cols], `Bases legales y categorías` [`BL-01..BL-06`, `TIT-01..04`, `PII-N/S`], `Resumen KPIs` con `CONTARA`/`CONTAR.SI`/`SI.ERROR`).
   - `#32` `Registro_de_transferencias_transfronterizas_y_divulgaciones_ES.xlsx` (4 pestañas: `Transferencias internacionales`, `Divulgaciones a terceros`, `Encargados y DPA`, `Catálogos` + alertas condicionales de vencimiento de DPA y exclusiones de Tabla A.2).
   - `#33` `Registro_de_actividades_de_tratamiento_ROPA_Processor_ES.xlsx` (3 pestañas: `ROPA Processor` [11 cols], `Subencargados autorizados` [10 cols], `Resumen KPIs`).
   - `#38` `Matriz_objetivos_privacidad_y_seguimiento_KPIs_PIMS_ES.xlsx` (3 pestañas: `Objetivos de privacidad 6.2`, `Seguimiento y KPIs 9.1`, `Resultados periódicos` con `BUSCARV`, `MIN`, `PROMEDIO`, semáforo `Cumple/Alerta/Incumple`).
5. **Soporte Nativo a los 3 Perfiles de Rol (`Cláusula 4.1`):**
   - **Ambos roles (Completo — 78 controles):** SoA `#18` + Carpeta `08_` completa + Checklist Auditoría `#25`.
   - **Solo *PII Controller* (60 controles: `31 A.1 + 29 A.3` — Perfil primario UNSA):** SoA `#19` + `08_/PII_Controller` + `08_/Comunes` + Checklist `#26`.
   - **Solo *PII Processor* (47 controles: `18 A.2 + 29 A.3` — Proveedores / servicios tercerizados UNSA):** SoA `#20` + `08_/PII_Processor` + `08_/Comunes` + Checklist `#27`.

### 2.2 Clasificación en 3 Niveles de Prioridad (Tiers)

Para ejecutar una integración incremental que entregue valor inmediato al **Agente de Consentimiento** sin fragmentar la arquitectura completa del **PIMS**, las 39 plantillas se agrupan en tres niveles:

- **Nivel 1 — Núcleo Crítico del Agente de Consentimiento (10 plantillas):** `#09`, `#18/#19`, `#28`, `#29`, `#30`, `#31`, `#32`, `#33`, `#34`, `#35`. Impactan directamente el ciclo de vida del consentimiento, avisos de privacidad, bases de licitud (`SK-C01`), EIPD de datos sensibles, derechos ARCO/revocación, transferencias internacionales y DPAs.
- **Nivel 2 — Gobierno, Riesgos, Seguridad, Incidentes y Auditoría PIMS (17 plantillas):** `#05`, `#06`, `#07`, `#08`, `#14`, `#15`, `#16`, `#17`, `#20`, `#21`, `#22`, `#23`, `#24`, `#25`, `#26`, `#27`, `#36`, `#37`, `#38`, `#39` *(nota: `#18` y `#19` cuentan en Nivel 1; total Nivel 2 = 17 plantillas diferenciadas: `#05–#08`, `#14–#17`, `#20–#27`, `#36–#39` → ajustado exactamente en la tabla maestra inferior)*.
- **Nivel 3 — Soporte Documental, Capacitación, Dirección y Mejora Continua (12 plantillas):** `#01`, `#02`, `#03`, `#04`, `#10`, `#11`, `#12`, `#13` (y las variantes no activas por rol).

### 2.3 Matriz Maestra de Mapeo de las 39 Plantillas (Plantilla ↔ ISO 27701:2025 ↔ GESTITEL ↔ AudiCode)

| # | Tier | ID Canónico (`slug`) | Archivo Base (`docs/templates/iso-27701-2025/...`) | Fmt | Cláusulas / Controles ISO 27701:2025 | Rol | Estado UNSA (`docs/pims-unsa/`) | Módulo GESTITEL + Tabla `demo.*` | Consumo en AudiCode (Reglas / Skills / MCP) |
| :---: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :--- | :--- |
| **01** | T3 | `tpl-blank-pims` | `Plantilla_en_blanco_PIMS_ES` | `.docx` | `7.5.2`, `7.5.3`, `A.3.14` | `A` | Pendiente | **Gestión Documental** (`core_document`) | Base para crear nuevos docs vía `pims_template_instantiate` |
| **02** | T3 | `tpl-impl-diagram` | `Diagram_of_ISO_27701_2025_Implementation_Process_ES` | `.docx` | `0.1`, `4–10`, Anexo A | `A` | Pendiente | **Inicio / Dashboard** (`core_dashboardsnapshot`) | Mapa interactivo de 15 pasos y avance (`pims_readiness_matrix`) |
| **03** | T3 | `tpl-doc-control-proc` | `00_/Procedimiento_para_control_de_documentos_y_registros_PIMS_ES` | `.docx` | `7.5.1–7.5.3`, `A.3.5`, `A.3.6`, `A.3.14` | `A` | Pendiente | **Gestión Documental** (`core_document`, `core_documentversion`) | Reglas `R-018`, `R-023` (vigencia, obsoletos, hashes) |
| **04** | T3 | `tpl-project-plan` | `01_/Plan_del_proyecto_PIMS_ES` | `.docx` | `5.1`, `5.3`, `7.1` | `A` | Pendiente | **Gestión Documental / Inicio** (`core_document`, `core_roleprofile`) | `SK-C06`, contexto de roles y ODP (`R-014`) |
| **05** | T2 | `tpl-context-proc` | `02_/Procedimiento_para_contexto_y_identificacion_de_requisitos_PIMS_ES` | `.docx` | `4.1`, `4.2`, `A.3.13` | `A` | Pendiente | **Gestión Documental / Brecha** (`core_document`, `core_gaprequirement`) | RAG contexto legal y `pims-template-architect` |
| **06** | T2 | `tpl-context-roles-matrix` | `02_/Apendice_1_Matriz_contexto_roles_y_cambio_climatico_PIMS_ES` | `.docx` | **`4.1`** (contexto, clima, roles C/P) | `A` | **Sí (`06_`)** | **Procesos / Perfil Org** (`core_organizationprofile`, `core_process`) | Determina rol Controller/Processor por proceso (`SK-C01`, `R-025`) |
| **07** | T2 | `tpl-legal-reqs-list` | `02_/Apendice_2_Lista_de_requisitos_legales_privacidad_y_partes_interesadas_ES` | `.docx` | **`4.2`**, **`A.3.13`** | `A` | **Sí (`05_`)** | **Análisis de Brecha** (`core_annexacontrol`, `core_gaprequirement`) | Base legal Ley 29733 / `D.S. 016-2024-JUS` / Ley 30220 (`SK-C01`) |
| **08** | T2 | `tpl-pims-scope` | `03_/Documento_sobre_el_alcance_del_PIMS_ES` | `.docx` | **`4.3`** (Obligatoria) | `A` | Pendiente | **Procesos / Gestión Documental** (`core_process`, `core_asset`) | Valida que todo consentimiento pertenezca a proceso en alcance |
| **09** | **T1** | `tpl-privacy-policy` | `04_/Politica_de_privacidad_PIMS_ES` | `.docx` | **`5.2`**, `5.1`, `5.3`, `A.3.3`, `A.3.4`, `10.1` (Obligatoria) | `A` | **Sí (`01_`)** | **Gestión Documental** (`core_document`) | `privacy-policy-reviewer`, `document_auditor.py`, `R-014` |
| **10** | T3 | `tpl-training-plan` | `09_/Plan_de_capacitacion_y_concienciacion_PIMS_ES` | `.docx` | **`7.2`**, `7.3`, `A.3.17` (Obligatoria) | `A` | Pendiente | **Capacitaciones** (`core_training`, `core_trainingassignment`) | Evidencia `7.2`, prevención de `R-005`/`R-016` |
| **11** | T3 | `tpl-mgmt-review-minutes` | `11_/Minutas_de_revision_por_parte_de_la_direccion_PIMS_ES` | `.docx` | **`9.3.1–9.3.3`** (Obligatoria) | `A` | Pendiente | **Auditorías / Dashboard** (`core_audit`, `core_dashboardsnapshot`) | Auto-generación de entradas `9.3.2 a–e` desde KPIs y hallazgos |
| **12** | T3 | `tpl-corrective-proc` | `12_/Procedimiento_para_medidas_correctivas_PIMS_ES` | `.docx` | **`10.1`**, **`10.2`** | `A` | Pendiente | **Auditorías** (`core_auditactionplan`) | Procedimiento de remediación para hallazgos `BLOQUEADO` |
| **13** | T3 | `tpl-corrective-form` | `12_/Apendice_Formulario_para_medidas_correctivas_PIMS_ES` | `.docx` | **`10.2`** (Obligatoria) | `A` | Pendiente | **Auditorías** (`core_auditfinding`, `core_auditactionplan`) | Instanciación automática desde hallazgo crítico (`R-026`) |
| **14** | T2 | `tpl-risk-methodology` | `05_/Metodologia_de_evaluacion_y_tratamiento_de_riesgos_PIMS_ES` | `.docx` | **`6.1.2`**, **`6.1.3 a–h`**, `8.2`, `8.3` (Obligatoria) | `A` | Pendiente | **Metodología** (`core_evaluationmatrix`, `core_appraisalrange`) | Valida doble impacto Org + Titulares (`R-024`) |
| **15** | T2 | `tpl-risk-eval-xlsx` | `05_/Apendice_1_Cuadro_de_evaluacion_de_riesgos_PIMS_ES` | `.xlsx` | **`6.1.2 c–e`**, **`8.2`** (Obligatoria, 200 fórm.) | `A` | Pendiente | **Riesgos / Activos** (`core_riskevaluation`, `core_asset`) | `pims_excel_sync`, `pia-reviewer`, `R-024` |
| **16** | T2 | `tpl-risk-treat-xlsx` | `05_/Apendice_2_Cuadro_de_tratamiento_de_riesgos_PIMS_ES` | `.xlsx` | **`6.1.3 a–d`**, **`8.3`**, `A.1/A.2/A.3` (100 fórm.) | `A` | Pendiente | **Riesgos** (`core_risktreatment`, `core_riskcontrol`) | `pims_excel_sync`, cruce con 78 controles SoA |
| **17** | T2 | `tpl-risk-report` | `05_/Apendice_3_Informe_sobre_evaluacion_y_tratamiento_PIMS_ES` | `.docx` | **`8.2`**, **`8.3`** (Obligatoria) | `A` | Pendiente | **Riesgos** (`core_riskperiod`, `core_riskevaluation`) | Síntesis ejecutiva asistida con LLM + datos reales DB |
| **18** | **T1** | `tpl-soa-full` | `06_/Declaracion_de_aplicabilidad_PIMS_Completo_ES` | `.docx` | **`6.1.3 d,e,g,h`** + **78 controles** (`A.1+A.2+A.3`) | `A` | Pendiente | **Análisis de Brecha** (`core_annexacontrol`, `core_gapannexaassessment`) | `pims-soa-risk-auditor`, `R-025`, `pims_readiness_matrix` |
| **19** | **T1** | `tpl-soa-controller` | `06_/Declaracion_de_aplicabilidad_PII_Controller_ES` | `.docx` | **`6.1.3 d,e,g,h`** + **60 controles** (`A.1+A.3`) | `C` | **Sí (`09_`)** | **Análisis de Brecha** (`core_annexacontrol`, `core_gapannexaassessment`) | Perfil UNSA Controller; mapeo directo a reglas `R-001..R-018` |
| **20** | T2 | `tpl-soa-processor` | `06_/Declaracion_de_aplicabilidad_PII_Processor_ES` | `.docx` | **`6.1.3 d,e,g,h`** + **47 controles** (`A.2+A.3`) | `P` | Pendiente | **Análisis de Brecha** (`core_annexacontrol`, `core_gapannexaassessment`) | Auditoría de encargados y perfil Processor (`R-015`, `R-022`) |
| **21** | T2 | `tpl-risk-treat-plan` | `07_/Plan_de_tratamiento_de_riesgos_PIMS_ES` | `.docx` | **`6.1.3 f–g`**, `6.2`, `8.3` (Obligatoria) | `A` | Pendiente | **Riesgos** (`core_risktreatment`, `core_risktreatmentactivity`) | Plan de cierre de brechas críticas (`R-003`, `R-006`, `R-011`) |
| **22** | T2 | `tpl-audit-proc` | `10_/Procedimiento_para_auditoria_interna_PIMS_ES` | `.docx` | `9.2.1`, `9.2.2 a–c`, `A.3.15` | `A` | Pendiente | **Auditorías** (`core_audit`) | Protocolo de `POST /api/ce/runs` y `pims-internal-audit-companion` |
| **23** | T2 | `tpl-audit-program` | `10_/Apendice_1_Programa_anual_de_auditoria_interna_PIMS_ES` | `.docx` | **`9.2.2`** (Obligatoria) | `A` | Pendiente | **Auditorías** (`core_audit`) | Planificación anual vinculada a `ce_findings` |
| **24** | T2 | `tpl-audit-report` | `10_/Apendice_2_Informe_de_auditoria_interna_PIMS_ES` | `.docx` | **`9.2.2`**, `10.2` (Obligatoria) | `A` | Pendiente | **Auditorías** (`core_audit`, `core_auditfinding`) | Exportación directa de corridas `RUN-*` de AudiCode a `.docx` |
| **25** | T2 | `tpl-audit-check-full` | `10_/Apendice_3_Lista_de_apoyo_auditoria_PIMS_Completo_ES` | `.docx` | `9.2.1`, `4.1–10.2` + **78 controles** | `A` | Pendiente | **Auditorías** (`core_auditchecklistitem`) | Siembra automática de checklist de auditoría (Ambos roles) |
| **26** | T2 | `tpl-audit-check-ctrl` | `10_/Apendice_3a_Lista_de_apoyo_auditoria_PII_Controller_ES` | `.docx` | `9.2.1`, `4.1–10.2` + **60 controles** | `C` | Pendiente | **Auditorías** (`core_auditchecklistitem`) | Checklist activo para auditorías UNSA Controller |
| **27** | T2 | `tpl-audit-check-proc` | `10_/Apendice_3b_Lista_de_apoyo_auditoria_PII_Processor_ES` | `.docx` | `9.2.1`, `4.1–10.2` + **47 controles** | `P` | Pendiente | **Auditorías** (`core_auditchecklistitem`) | Checklist para auditoría de proveedores/encargados |
| **28** | **T1** | `tpl-ropa-controller` | `08_/PII_Controller/Registro_de_actividades_de_tratamiento_ROPA_Controller_ES` | `.xlsx` | **`A.1.2.9`**, `A.1.2.2–3`, `A.1.2.8`, `A.1.4.8`, `A.1.5.2–3` | `C` | **Sí (`03_`)** | **Procesos** (`core_process`, `core_personaldataoperation`) | `SK-C01`, `data-minimization-checker`, `pims_excel_sync`, `R-019` |
| **29** | **T1** | `tpl-eipd-dpia` | `08_/PII_Controller/Procedimiento_y_Formulario_EIPD_DPIA_ES` | `.docx` | **`A.1.2.6`**, `6.1.2`, `8.2` | `C` | Pendiente | **Riesgos / Activos** (`core_personaldataimpactassessment`) | `pia-reviewer`, `R-003`/`R-010`, `R-020` (obligatoria en biometría) |
| **30** | **T1** | `tpl-consent-notice` | `08_/PII_Controller/Procedimiento_y_Registro_de_consentimiento_y_aviso_privacidad_ES` | `.docx` | **`A.1.2.4`**, **`A.1.2.5`**, **`A.1.3.3–A.1.3.5`** | `C` | **Sí (`02_`)** | **Consentimientos** (`core_consent`, `core_consenthistory`, `core_document`) | **PLANTILLA NÚCLEO**: `document_auditor.py` (13 ítems `B.1.3.3`), `consent-*` skills, `R-001..R-018` |
| **31** | **T1** | `tpl-arco-dsar` | `08_/PII_Controller/Procedimiento_y_Formulario_derechos_titulares_ARCO_DSAR_ES` | `.docx` | **`A.1.3.2`**, **`A.1.3.6–A.1.3.11`** | `C` | **Sí (`07_`)** | **Solicitudes ARCO-P** (`core_arcorequest`, `core_arcohistory`) | `pii-rights-manager`, `R-009`/`R-012`/`R-013`, plazos 20d/10d |
| **32** | **T1** | `tpl-transfers-disclosures` | `08_/PII_Controller/Registro_de_transferencias_transfronterizas_y_divulgaciones_ES` | `.xlsx` | **`A.1.2.7`**, **`A.1.5.2–A.1.5.5`** | `C` | **Sí (`08_`)** | **Procesos / Consentimientos** (`core_personaldataoperation`) | `pii-transfer-auditor`, `R-011`, `R-021`, `pims_excel_sync` |
| **33** | **T1** | `tpl-ropa-processor` | `08_/PII_Processor/Registro_de_actividades_de_tratamiento_ROPA_Processor_ES` | `.xlsx` | **`A.2.2.7`**, `A.2.2.2–3`, `A.2.4.3`, `A.2.5.3`, `A.2.5.7` | `P` | Pendiente | **Procesos** (`core_process`, `core_personaldataoperation`) | Auditoría de encargados/subencargados (`pims_excel_sync`) |
| **34** | **T1** | `tpl-dpa-subprocessors` | `08_/PII_Processor/Acuerdo_de_encargo_DPA_y_control_de_subencargados_ES` | `.docx` | **`A.2.2.2–A.2.2.6`**, `A.2.4.2–3`, `A.2.5.7–9` | `P` | **Sí (`04_`)** | **Gestión Documental / Consentimientos** (`core_document`) | `processor-contract-validator`, `processor-terms-reviewer`, `document_auditor.py` (10 cláusulas), `R-015`, `R-022` |
| **35** | **T1** | `tpl-processor-assist` | `08_/PII_Processor/Registro_asistencia_clientes_y_notificaciones_divulgacion_ES` | `.docx` | **`A.2.3.2`**, **`A.2.5.2`**, **`A.2.5.4–A.2.5.6`** | `P` | Pendiente | **ARCO-P / Procesos** (`core_arcorequest`, `core_personaldataoperation`) | Trazabilidad de divulgaciones vinculantes y apoyo ARCO |
| **36** | T2 | `tpl-infosec-program` | `08_/Comunes/Programa_de_seguridad_de_la_informacion_PIMS_ES` | `.docx` | **`6.1.3 c)`** (15 dominios) + **`A.3.3–A.3.31`** (29) | `A` | Pendiente | **Activos / Brecha** (`core_asset`, `core_annexacontrol`) | Verificación de 15 dominios mínimos `6.1.3 c)` y `A.3` |
| **37** | T2 | `tpl-pii-breach` | `08_/Comunes/Procedimiento_y_Formulario_brechas_datos_personales_PII_ES` | `.docx` | **`A.3.11`**, **`A.3.12`**, `B.3.11–B.3.12` | `A` | Pendiente | **Incidentes** (`core_incident`, `core_incidenthistory`, `core_incidentrecipient`) | `incident-response-planner`, SLA 72h/DPA, `R-026` |
| **38** | T2 | `tpl-objectives-kpis` | `08_/Comunes/Matriz_objetivos_privacidad_y_seguimiento_KPIs_PIMS_ES` | `.xlsx` | **`6.2`** + **`9.1`** (Obligatoria) | `A` | Pendiente | **Dashboard / Inicio** (`core_dashboardtarget`, `core_privacyobjective`, `core_kpiresult`) | Exporta métricas de `/api/ce/summary` y `pims_excel_sync` |
| **39** | T2 | `tpl-comm-changes` | `08_/Comunes/Plan_de_comunicacion_y_gestion_cambios_PIMS_ES` | `.docx` | **`6.3`** (nueva 2025), **`7.4`**, **`8.1`** | `A` | Pendiente | **Procesos / Gestión Documental** (`core_pimschange`) | Dispara re-evaluación `SK-C01`/EIPD ante cambios en procesos |

> **Observación clave de cobertura:** Las 9 plantillas ya instanciadas para UNSA en `docs/pims-unsa/` cubren `#06`, `#07`, `#09`, `#19`, `#28`, `#30`, `#31`, `#32` y `#34` — es decir, **7 de las 10 plantillas del Nivel 1** y 2 del Nivel 2. Las **3 plantillas críticas del Nivel 1 aún faltantes** para cerrar completamente el núcleo del Agente de Consentimiento son: **`#29` EIPD/DPIA** (crítica para Comedor Biométrico `TUPA N.º 24`), **`#33` ROPA Processor** y **`#35` Asistencia a Clientes Processor** (más `#18` SoA Completo si la organización activa ambos roles).

---

## 3. Cómo Incluir las 39 Plantillas en el PIMS (GESTITEL `:8000` + PostgreSQL `demo.*`)

### 3.1 Estrategia de Almacenamiento Canónico y Empaquetado

Para evitar duplicaciones inconsistentes entre `docs/templates/iso-27701-2025/`, `apps/gestitel/server/resource/template/` y `apps/audicode/resource/template/`, se establece una arquitectura de **dos capas de archivos**:

1. **Capa Maestra Inmutable (Solo Lectura):**
   - Mantener `docs/templates/iso-27701-2025/` como **única fuente canónica** de las 39 plantillas base (montada como volumen de solo lectura `/app/templates/iso-27701-2025:ro` en `docker-compose.yml` para ambos contenedores `gestitel` y `audicode`, y configurable vía variable de entorno `PIMS_TEMPLATES_ROOT`).
   - Añadir un archivo índice declarativo `docs/templates/iso-27701-2025/template_manifest.json` que describa los 39 registros (metadatos ISO 27701:2025, rol `C`/`P`/`A`, obligatoriedad para certificación, rutas relativas a `.docx`/`.xlsx`/`.md`, esquema de placeholders, pestañas/fórmulas Excel, módulo GESTITEL destino y hash SHA-256 de integridad).
   - Conservar intactas las **4 plantillas `.xlsx` transaccionales** de GESTITEL (`asset_template.xlsx`, `consent_template.xlsx`, `document_template.xlsx`, `process_template.xlsx`) diferenciándolas explícitamente como `kind = "transactional_io"` frente a las 39 plantillas ISO/IEC 27701:2025 (`kind = "iso27701_pims"`).
2. **Capa de Instancias Operativas Versionadas (Lectura/Escritura):**
   - Cada vez que una organización (ej. `unsa`) instancia una plantilla en GESTITEL, se crea un archivo versionado bajo:
     `apps/gestitel/server/public/media/documents/instances/{tenant_slug}/{document_code}/v{major}.{minor}/{document_code}_v{major}.{minor}.{docx|xlsx|md}`
   - Cada versión generada calcula y persiste su **SHA-256** (`A.3.14`), jamás sobrescribe una versión anterior y actualiza el registro real en `demo.core_document` y `demo.core_documentversion`.

### 3.2 Extensión del Modelo de Datos Relacional (`demo.*` en PostgreSQL)

El esquema `demo` ya dispone de **59 tablas** (`01_init_gestitel_db.sql`) que cubren la mayoría de entidades operativas (`core_document`, `core_documentversion`, `core_consent`, `core_consenthistory`, `core_process`, `core_asset`, `core_personaldataimpactassessment`, `core_personaldataoperation`, `core_annexacontrol`, `core_gapannexaassessment`, `core_gaprequirement`, `core_arcorequest`, `core_audit*`, `core_incident*`, `core_risk*`, `core_training*`). Para soportar integralmente las 39 plantillas se requiere una migración SQL aditiva (`02_pims_templates_iso27701.sql`) con **5 tablas nuevas** y **extensiones no destructivas** a 2 tablas existentes:

```mermaid
erDiagram
    core_organizationprofile ||--o{ core_templateinstance : "provee variables globales"
    core_pimstemplate ||--o{ core_templateinstance : "instancia (1:N)"
    core_document ||--o| core_templateinstance : "vincula documento controlado"
    core_document ||--o{ core_documentversion : "historial real (7.5.3)"
    core_templateinstance ||--o{ core_consent : "aviso/consentimiento aplicable"
    core_privacyobjective ||--o{ core_kpiresult : "mediciones periodicas (9.1)"
    core_process ||--o{ core_pimschange : "cambios planificados/no previstos (6.3/8.1)"

    core_organizationprofile {
        bigint id PK
        varchar tenant_slug UK
        varchar org_name
        varchar ruc_or_tax_id
        text legal_address
        varchar logo_path
        varchar pims_role_profile "BOTH | CONTROLLER | PROCESSOR"
        varchar dpo_name
        varchar dpo_title
        varchar dpo_email
        varchar dpo_formal_status "DESIGNADO | PENDIENTE_ROF"
        varchar top_management_title
        varchar top_management_name
        varchar supervisory_authority
        jsonb default_channels
        jsonb legal_framework_refs
        timestamptz updated_at
    }

    core_pimstemplate {
        bigint id PK
        varchar template_code UK "TPL-27701-01 .. TPL-27701-39"
        varchar slug UK "tpl-consent-notice"
        varchar title
        varchar folder_group "00_ .. 12_, root"
        varchar file_format "docx | xlsx"
        varchar pims_role "A | C | P"
        varchar tier "T1 | T2 | T3"
        boolean is_mandatory_iso
        varchar gestitel_module
        jsonb iso_clauses
        jsonb annex_a_controls
        jsonb law_29733_refs
        text source_office_path
        text source_md_path
        jsonb placeholder_schema
        jsonb audit_rubric_schema
        varchar master_sha256
    }

    core_templateinstance {
        bigint id PK
        bigint template_id FK
        bigint document_id FK
        bigint org_profile_id FK
        varchar instance_code UK "UNSA-PIMS-PRO-002"
        numeric version
        varchar status "B | R | V | O"
        varchar pims_role_applied
        jsonb resolved_variables
        jsonb unresolved_placeholders
        numeric completeness_pct
        text rendered_md_content
        varchar office_file_path
        varchar office_file_sha256
        numeric last_audit_score
        varchar last_audit_verdict "CONFORME | OBSERVADO | BLOQUEADO"
        timestamptz last_audited_at
        timestamptz created_at
        timestamptz updated_at
    }

    core_privacyobjective {
        bigint id PK
        varchar code UK "OBJ-PRIV-01"
        text objective_text
        varchar policy_alignment
        text action_plan
        text resources_required
        varchar responsible
        date due_date
        text measurable_target
        varchar comm_channel
        numeric progress_pct
        varchar status
    }

    core_kpiresult {
        bigint id PK
        bigint objective_id FK
        varchar kpi_code
        varchar period_label "2026-Q4"
        numeric numerator
        numeric denominator
        numeric result_value
        numeric target_value
        varchar traffic_light "Cumple | Alerta | Incumple"
        text trend_analysis
        varchar corrective_action_ref
    }

    core_pimschange {
        bigint id PK
        varchar change_code UK "CHG-PIMS-2026-001"
        varchar change_type "PLANIFICADO_6_3 | NO_PREVISTO_8_1"
        bigint process_id FK
        text description_pii_impact
        boolean requires_eipd
        boolean requires_risk_eval
        boolean requires_ropa_soa_update
        text mitigation_actions
        varchar approved_by
        date implemented_at
        varchar status
    }
```

#### Cambios Mínimos Requeridos en Tablas y Rutas Existentes de GESTITEL

1. **`demo.core_document`:** Añadir columnas opcionales `template_id` (`FK -> core_pimstemplate`), `pims_role` (`varchar(1)`), `iso_clauses` (`jsonb`), `content_md` (`text`) y `sha256_hash` (`varchar(64)`).
2. **`apps/gestitel/server/app/routes/documents_routes.py`:**
   - Eliminar el límite artificial `document_limit: 20` (reemplazarlo por lectura dinámica de `demo.core_systemsettings` o sin límite para el paquete de 39 documentos PIMS).
   - Sustituir el *mock* en `GET/POST /api/documents/{doc_id}/versions/` por consultas reales sobre `demo.core_documentversion` (creando versión con `file_path`, `sha256`, `change_summary`, `created_by`).
   - Persistir `POST /api/documents/{doc_id}/approve/` en PostgreSQL registrando `status = 'V'`, `approved_at = NOW()`, `approved_by_id` y ejecutando la **compuerta previa de publicación** (ver Sección 4.1: bloquea aprobar a `'V'` si quedan `[corchetes]` críticos sin llenar o si el dictamen de AudiCode es `BLOQUEADO`, salvo autorización expresa documentada).
3. **Migración progresiva de módulos en memoria (`state.*_db`) a PostgreSQL:** Conectar `arcop_routes.py`, `audits_routes.py`, `incidents_routes.py`, `risks_routes.py` y `trainings_routes.py` a sus tablas PostgreSQL existentes (`core_arcorequest`, `core_audit`, `core_incident`, `core_riskevaluation`, `core_training`) para que el motor de plantillas pueda autocompletar todas las tablas directamente desde la BD unificada.

### 3.3 Integración Funcional en los 11 Módulos de GESTITEL (`Sidebar.jsx`)

Cada módulo de GESTITEL incorpora un botón contextual **"Plantillas ISO 27701:2025"** que opera únicamente con las plantillas asignadas a ese dominio y filtradas por el perfil de rol activo (`core_organizationprofile.pims_role_profile`):

| Módulo GESTITEL (`Sidebar.jsx`) | Plantillas ISO 27701:2025 Embibidas | Funcionalidad Operativa en PIMS (`:8000`) | Datos Autocompletados desde `demo.*` |
| :--- | :--- | :--- | :--- |
| **Inicio / Dashboard** | `#02` Diagrama Implementación, `#38` Matriz Objetivos/KPIs (`.xlsx`) | Widget "Hoja de Ruta ISO 27701:2025 (15 pasos)" con semáforo real de cobertura de las 39 plantillas + selector de Perfil de Rol (`4.1`: Completo / Controller / Processor) + descarga en 1 clic de la Matriz `6.2/9.1` poblada con fórmulas vivas. | `core_templateinstance`, `core_privacyobjective`, `core_kpiresult`, `/api/ce/summary` |
| **Gestión Documental** | `#01`, `#03`, `#04`, `#05`, `#08`, `#09`, `#34` | **Biblioteca Maestra de 39 Plantillas**: filtros por Cláusula (`4–10`), Anexo A (`A.1`/`A.2`/`A.3`), Rol y Obligatoriedad. Asistente de instanciación paso a paso (pre-llena los 40 placeholders globales desde `core_organizationprofile`), vista previa Markdown/DOCX, control de versiones `00_` (`B → R → V → O`), marca de agua `OBSOLETO` al reemplazar versión y botón **"Auditar en AudiCode (:7000)"**. | `core_organizationprofile`, `core_document`, `core_documentversion` |
| **Procesos** | `#06` Matriz Contexto/Roles, `#28` ROPA Controller (`.xlsx`), `#33` ROPA Processor (`.xlsx`), `#39` Comunicación y Cambios | Exportación bidireccional a `#28` y `#33` (respetando las 3 pestañas, listas desplegables `BL-01..BL-06` y hoja `Resumen KPIs`); panel de cambios `6.3/8.1` que alerta si un cambio requiere actualizar ROPA, SoA o ejecutar EIPD. | `core_process`, `core_personaldataoperation`, `core_pimschange` |
| **Análisis de Brecha** | `#07` Lista Requisitos Legales, `#18`/`#19`/`#20` Declaración de Aplicabilidad (SoA) | Generación automática del `.docx` y `.md` oficial de la **SoA exacta para el rol activo** (78, 60 o 47 controles), incluyendo aplicabilidad (`SÍ/NO`), justificación, método Anexo B, estado de implementación y bloque de aceptación de riesgos residuales (`6.1.3 g`). | `core_annexacontrol`, `core_gapannexaassessment`, `core_gaprequirement` |
| **Metodología** | `#14` Metodología Riesgos PIMS | Publicación controlada de criterios de doble impacto (Organización `0–2` + Titulares PII `0–2`, umbral de aceptación `<= 2`) alineada con las escalas en `core_evaluationmatrix`. | `core_evaluationmatrix`, `core_appraisalrange`, `core_riskrange` |
| **Inventario de Activos** | `#36` Programa de Seguridad de la Información (`6.1.3 c`, 15 dominios) | Mapeo de activos `is_data_asset = true` con los 29 controles `A.3` y generación del anexo de inventario PII del Programa de Seguridad. | `core_asset`, `core_annexacontrol` (`A.3.*`) |
| **Riesgos** | `#15` Evaluación (`.xlsx`, 200 fórm.), `#16` Tratamiento (`.xlsx`, 100 fórm.), `#17` Informe, `#21` Plan Tratamiento, `#29` EIPD/DPIA | Asistente de **Tamizaje EIPD (`EIPD-01` a `EIPD-07`)**: si se marca biometría, menores o gran escala, instancia `#29` vinculada al activo/proceso en `core_personaldataimpactassessment`. Exportación/importación de `#15` y `#16` preservando fórmulas de doble impacto y riesgo residual. | `core_riskevaluation`, `core_risktreatment`, `core_personaldataimpactassessment` |
| **Consentimientos** | `#30` Procedimiento, Aviso (Sec. 5) y Consent Ledger (Sec. 6), `#32` Transferencias y Encargados (`.xlsx`) | **Generador de Aviso de Privacidad Conforme** desde `#30` Sec. 5 (pre-validado contra los 13 ítems `B.1.3.3` + Art. 18 Ley 29733); exportación del **Consent Ledger** en vivo desde `core_consent` + `core_consenthistory` (con hashes SHA-256) hacia `#30` Sec. 6; sincronización de transferencias y DPAs con `#32`. | `core_consent`, `core_consenthistory`, `core_personaldataoperation`, `core_document` |
| **Solicitudes ARCO-P** | `#31` Procedimiento y Formulario ARCO/DSAR, `#35` Asistencia a Clientes Processor | Descarga de formulario pre-llenado (Sección 7 de `#31`) por cada ticket `ARCO-2026-XXXX`, cálculo automático de plazos `D.S. 016-2024-JUS` (20 días hábiles Acceso / 10 días R/C/O/Revocación), registro consolidado (Sección 5) y registro de notificación a terceros (`A.1.3.8`). | `core_arcorequest`, `core_arcohistory`, `core_personaldataoperation` |
| **Auditorías** | `#22` Proc. Auditoría, `#23` Programa Anual, `#24` Informe Auditoría, `#25`/`#26`/`#27` Listas de Apoyo, `#11` Minutas Dirección, `#12–#13` Medidas Correctivas | Al crear una auditoría PIMS, siembra automáticamente los ítems de checklist desde `#25` (78), `#26` (60) o `#27` (47) en `core_auditchecklistitem`; importa hallazgos desde AudiCode (`ce_findings`) para generar `#24` Informe y `#13` Formularios de Medidas Correctivas (`10.2`), y compila `#11` Minutas de Revisión por la Dirección (`9.3.2 a–e`). | `core_audit`, `core_auditchecklistitem`, `core_auditfinding`, `core_auditactionplan` |
| **Incidentes** | `#37` Procedimiento y Formulario Brechas PII (`A.3.11`, `A.3.12`) | Al registrar un incidente con afectación PII, instancia el formulario de Sección 7 de `#37` con evaluación de riesgo para titulares, cronómetro de **72 horas (Controller)** o **SLA contractual DPA (Processor)**, control de notificaciones (ANPDP / Titulares / Cliente) y vínculo automático a Medida Correctiva `#13`. | `core_incident`, `core_incidenthistory`, `core_incidentrecipient` |
| **Capacitaciones** | `#10` Plan de Capacitación y Concienciación PIMS (`7.2`, `7.3`, `A.3.17`) | Generación del Plan anual y anexo de evidencias de competencia/asistencia y evaluaciones desde las tablas de capacitación. | `core_training`, `core_trainingassignment`, `core_trainingexamattempt` |

### 3.4 Motor de Renderizado, Autocompletado y Control Documental (`pims_template_engine`)

Se propone implementar un módulo Python compartido (o paquete interno importable por ambos servicios `apps/gestitel` y `apps/audicode` para evitar duplicación de lógica):

1. **Resolución de Variables en 3 Capas:**
   - **Capa Global (`core_organizationprofile`):** Resuelve automáticamente ~65 % de los `[corchetes]` (`[nombre de la organización]`, `[logo de la organización]`, `[nivel de confidencialidad]`, `[Delegado de Protección de Datos / DPO]`, `[alta dirección]`, domicilio, RUC, autoridad supervisora ANPDP).
   - **Capa de Instancia (formulario/metadatos):** Resuelve `[código del documento]`, `[versión]`, `[DD-MM-AAAA]`, `[nombre y cargo]`, `[nombre del aprobador]`, `[cargo del aprobador]`, y agrega automáticamente una fila en `Historial de modificaciones`.
   - **Capa Dinámica de Tablas (PostgreSQL `demo.*`):** Inyecta filas reales en las tablas estructuradas de cada plantilla (Consent Ledger en `#30`, ROPA en `#28`/`#33`, controles SoA en `#18–#20`, riesgos en `#15–#16`, transferencias/DPAs en `#32`, KPIs en `#38`, checklist de auditoría en `#25–#27`).
2. **Reglas de Integridad por Formato:**
   - **`.docx` (33 plantillas):** Reemplazo *run-safe* y *comment-aware* (vía motor OOXML stdlib `zipfile` + `xml.etree.ElementTree` o `python-docx`), consolidando `<w:r>` dentro de cada párrafo, celda, `word/header1.xml` y `word/footer1.xml` **preservando intactos `<w:commentRangeStart>`, `<w:commentRangeEnd>` y `<w:r>` con `rStyle="CommentReference"`** durante los estados `'B'`/`'R'`. El poblado tabular respeta la tabla de portada `tbl[0]` sin cabecera `'Campo | Valor'` (fila `0` = `Código:`), sobrescribe la fila guía `0.1` y las filas vacías de `Historial de modificaciones` (`tbl[1]`, 8 filas) antes de anexar, y consume filas vacías pre-formateadas en tablas operativas. Al pasar a estado `'V'` (`strip_template_notes=True`), elimina `<w:commentRangeStart>`, `<w:commentRangeEnd>`, `<w:commentReference>` y los archivos `word/comments*.xml` / `people.xml` junto con sus relaciones y `[Content_Types].xml`.
   - **`.xlsx` (6 plantillas):** Carga directa del libro maestro con `openpyxl.load_workbook(..., data_only=False)`, escribiendo **exclusivamente en celdas de entrada de datos desde `first_data_row` (`4` en `#15/#28/#32/#33/#38`; `5` en `#16`)** y **jamás sobrescribiendo celdas con fórmulas** (columnas `I` y `K` en `#15`, `P` en `#16`, hoja `Resumen KPIs` en `#28`/`#33`, `F–I` en `#38`), preservando listas desplegables (`DataValidation`), formato condicional y `<headerFooter>`. Con `strip_template_notes=True` (`'V'`), remueve `xl/comments1.xml`, `xl/drawings/vmlDrawing1.vml` y `<legacyDrawing>`.
   - **`.md` (espejo obligatorio):** Toda instancia genera simultáneamente su representación `.md` sincronizada y la guarda en `core_templateinstance.rendered_md_content` para indexación inmediata en FTS5/ChromaDB y renderizado instantáneo en el Visor Forense de AudiCode (manteniendo `[^cN]` en `'B'`/`'R'` y eliminando `## Notas y comentarios de la plantilla` en `'V'`).
3. **Cálculo de Completitud y Sellado (`A.3.14`):**
   - Tras el renderizado, el motor escanea la instancia con la expresión regular `r"\[[^\[\]\n]{2,80}\]"` (excluyendo checkboxes `[ ]` / `[x]` y referencias técnicas), registra los placeholders pendientes en `unresolved_placeholders`, calcula `completeness_pct` y sella el binario con `SHA-256`.

---

## 4. Cómo Usará AudiCode y el Agente de Consentimiento las Plantillas (`:7000`)

AudiCode no debe convertirse en un simple "generador de Word con LLM". Su valor diferencial es la **Arquitectura Híbrida de Dos Capas** (motor determinista `< 5 ms` + Copiloto RAG/LLM con verificación literal y Guardián de Cero Certificación). Las 39 plantillas potenciarán AudiCode a través de **6 modos de uso coordinados**.

### 4.1 Modo 1 — Evolución del Auditor Forense Documental (`document_auditor.py` v2)

Actualmente `apps/audicode/src/audicode/features/consent_engine/document_auditor.py` solo distingue dos documentos (`privacy_notice` de 6 ítems y `processor_dpa` de 8 ítems). Con el paquete ISO/IEC 27701:2025, se transforma en un **Auditor Estructural Multi-Plantilla dirigido por Rúbricas Declarativas (`template_rubrics`)** derivadas directamente de los `.md` maestros:

| Tipo Documental Detectable (`doc_type`) | Plantilla Maestra de Referencia | Rúbrica Determinista Verificada (`< 10 ms`, 0 tokens) |
| :--- | :--- | :--- |
| **`privacy_notice`** (Aviso de Privacidad) | `#30` Sec. 4 y 5 (`A.1.3.3–A.1.3.5`) | **Matriz Dual (13 + 6 + Trampas):** Verifica los **13 elementos `B.1.3.3`** + los **6 incisos Art. 18 Ley 29733** + detección negativa de **cláusulas ilícitas** (*"de manera indefinida"*, *"cualquier finalidad conexa"*, *"pago de contraprestación"* para revocar, *opt-out* unilateral, cita al derogado `D.S. 003-2013-JUS`, menores 14–18 sin tutor). |
| **`privacy_policy`** (Política PIMS) | `#09` (`5.2`, `5.3`, `A.3.3`, `A.3.4`) | Verifica los 4 requisitos obligatorios de Cláusula `5.2 a–d`, asignación de roles `5.3`, referencia a objetivos `6.2`, canal de incidentes `A.3.11–A.3.12`, aprobación por Alta Dirección y diferenciación explícita frente al Aviso externo. |
| **`processor_dpa`** (Acuerdo de Encargo DPA) | `#34` Sec. 2 (`A.2.2.2–A.2.5.9`) | Evoluciona de 8 a **10 cláusulas obligatorias de Tabla A.2**: añade verificación explícita de **prohibición de marketing sin consentimiento (`A.2.2.4`)**, **aviso de instrucciones infractoras (`A.2.2.5`)**, **purga de archivos temporales (`A.2.4.2`)** y **plazo de notificación/objeción por cambio de subencargados (`A.2.5.9`)**. |
| **`eipd_dpia`** (Evaluación de Impacto) | `#29` (`A.1.2.6`, `6.1.2`) | Verifica presencia de tamizaje `EIPD-01..07`, Secciones A–E completas, análisis de minimización (`A.1.4.2`), evaluación de riesgo **para titulares** (no solo corporativo), opinión formal del DPO y regla de consulta previa a autoridad si riesgo residual = Alto. |
| **`arco_dsar`** (Procedimiento/Formulario ARCO) | `#31` (`A.1.3.2`, `A.1.3.5–11`) | Verifica cobertura de los 7 derechos (incluyendo portabilidad `A.1.3.9` y revisión humana de decisiones automatizadas `A.1.3.11`), simetría de canal, gratuidad, plazos `D.S. 016-2024-JUS` (20d/10d) y notificación a terceros (`A.1.3.8`). |
| **`pii_breach`** (Procedimiento/Formulario Brechas) | `#37` (`A.3.11`, `A.3.12`, `B.3.12`) | Verifica campos obligatorios `B.3.12` (ocurrencia, detección, tipo de impacto, volumen titulares/registros, riesgo, contención), protocolo diferenciado Controller (72h) vs. Processor (SLA DPA) y enlace a acción correctiva `10.2`. |
| **`soa_pims`** (Declaración de Aplicabilidad) | `#18` / `#19` / `#20` (`6.1.3 e,g,h`) | Valida el recuento exacto de controles según rol (`78` Completo / `60` Controller / `47` Processor), ausencia de exclusiones sin justificación escrita y existencia de firma de aceptación de riesgos residuales (`6.1.3 g`). |
| **`ropa_xlsx`** / **`transfers_xlsx`** / **`risks_xlsx`** / **`kpis_xlsx`** | `#28`, `#33`, `#32`, `#15`, `#16`, `#38` | Valida estructura de pestañas obligatorias, columnas canónicas, integridad de fórmulas, ausencia de filas con `DPIA = "Sí - Pendiente"` sin EIPD o encargados sin fecha de firma de DPA, y presencia de **doble impacto** (`Consecuencia Org` + `Consecuencia Titulares`) en `#15`. |
| **`pims_generic_doc`** (Resto de plantillas `#01–#27`, `#35–#39`) | `template_manifest.json` | Valida bloque de control documental `7.5.2` (código, versión, fecha, aprobador, confidencialidad), tabla de gestión de registros `A.3.14` y **escaneo de `[placeholders]` sin completar**. |

### 4.2 Modo 2 — Reconciliación del Motor Determinista (`R-001`–`R-018`) y Reglas Cruzadas de Plantillas (`R-019`–`R-026`)

#### Paso Crítico Previo: Unificación Canónica de `R-001` a `R-018`
En la lectura del código se detectó que `apps/audicode/src/audicode/features/consent_engine/rules.py`, `deterministic_handlers.py` (`RULES_PIMS_CATALOG`) y `docs/architecture/05_arquitectura_y_blueprint_agente_consentimiento.md` asignan significados distintos a varios códigos (`R-002`, `R-003`, `R-007`, `R-009`, `R-010`, `R-011`, `R-012`, `R-013`, `R-017`). Antes de agregar reglas nuevas, se unificará una **única tabla fuente de verdad (`rules_catalog.py`)** consumida simultáneamente por `rules.py`, `deterministic_handlers.py`, `modals.js`/`state.js` y el dataset sintético, actualizando todas las citas normativas a **ISO/IEC 27701:2025 (`A.1.x`/`A.2.x`/`A.3.x`)** y **`D.S. N.° 016-2024-JUS`**.

#### 8 Nuevas Reglas Deterministas Cruzadas con Plantillas PIMS (`R-019`–`R-026`)

Ejecutadas en `< 5 ms` dentro de `audit_gate.py` y corridas por lotes (`/api/ce/runs`):

| Regla | Denominación | Plantillas Cruzadas | Control ISO 27701:2025 | Severidad | Condición Determinista de Disparo |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **`R-019`** | Consentimiento sin trazabilidad en ROPA Controller | `#28`, `#30` | `A.1.2.9`, `A.1.2.2` | `ERROR` | `consent.purpose_category` / `process_code` no figura como actividad `Activo` en el ROPA Controller (`#28`) o su base legal en ROPA contradice la del consentimiento. |
| **`R-020`** | Tratamiento de alto riesgo/sensible sin EIPD aprobada | `#29`, `#28`, `#30` | `A.1.2.6`, `6.1.2` | `ERROR` | Consentimiento involucra datos biométricos/salud/menores (`EIPD-02`/`04`) pero no existe instancia `#29` en estado `V` (`Aprobado`) vinculada al proceso en `core_personaldataimpactassessment`. |
| **`R-021`** | Flujo transfronterizo ausente en Registro de Transferencias | `#32`, `#30` | `A.1.5.2`, `A.1.5.3`, `A.1.5.4` | `ERROR` | Operación con `is_cross_border = true` o aviso que menciona transferencia exterior sin registro correspondiente (país + mecanismo legal) en la hoja `Transferencias internacionales` de `#32`. |
| **`R-022`** | Proveedor/Encargado sin DPA vigente o con Tabla A.2 incompleta | `#34`, `#32`, `#30` | `A.1.2.7`, `A.2.2.2–A.2.5.9` | `ERROR` | Proceso delega tratamiento a encargado sin instancia `#34` vigente (`status = 'V'`), con fecha vencida o con exclusiones de Tabla A.2 sin justificar. |
| **`R-023`** | Instrumento Vigente (`V`) con `[placeholders]` o comentarios guía residuales | Todas (`#01–#39`) | `7.5.2`, `7.5.3` | `ERROR` | Instancia en estado `V` aún contiene marcadores `[corchetes]` sin rellenar (ej. `[nombre de la organización]`, `[DD-MM-AAAA]`, `[X días]`), notas `[^c1]` en `.md` o comentarios nativos OOXML residuales (`word/comments.xml` en `.docx` / `xl/comments1.xml` en `.xlsx`). |
| **`R-024`** | Evaluación de riesgos PIMS sin doble impacto (Org + Titulares) | `#14`, `#15`, `#16` | `6.1.2 d.1)`, `8.2` | `ERROR` | Fila en matriz de riesgos (`#15`) omite valoración de `Consecuencia Titulares PII` o no calcula `Consecuencia Máxima = MAX(Org, Titulares)`. |
| **`R-025`** | Desalineación entre Rol PIMS (`4.1`) y SoA / Checklists | `#06`, `#18–#20`, `#25–#27` | `4.1`, `6.1.3 d–e)` | `WARNING` | El perfil en `core_organizationprofile` es `BOTH` o `CONTROLLER`, pero la SoA vigente omite controles obligatorios (`78` o `60`) o deja justificaciones vacías. |
| **`R-026`** | Brecha PII o Hallazgo Crítico sin Acción Correctiva `10.2` | `#37`, `#24`, `#13` | `10.2`, `A.3.12` | `WARNING` | Brecha confirmada en `#37` o no conformidad crítica abierta por más de 10 días hábiles sin instancia vinculada de `#13 Formulario de Medidas Correctivas`. |

### 4.3 Modo 3 — Remediación y Redacción Asistida (Zero-Token + LLM Híbrido Controlado)

Actualmente `deterministic_handlers.py` tiene cláusulas hardcodeadas (`MODEL_CLAUSES_ART18`, `MODEL_CLAUSES_DPA`). Con las 39 plantillas integradas, el Copiloto PIMS opera en dos carriles:

1. **Carril A — Subsanación y Autocompletado Determinista (`0 tokens`, `< 50 ms`):**
   - El manejador `handle_remediate_clause_intent()` deja de leer diccionarios fijos en Python y extrae el texto normativo directamente de las secciones modelo de `#30` (Sec. 5 Aviso de Privacidad), `#34` (Sec. 2 Cláusulas DPA), `#31` (Sec. 7 Formulario ARCO) y `#37` (Sec. 7 Formulario Brecha), inyectando las variables de `core_organizationprofile` (ej. RUC UNSA `20163646499`, Calle Santa Catalina N.º 117, `odp@unsa.edu.pe`, plazos `D.S. 016-2024-JUS`).
   - En el Visor Forense (`documents.js`), el clic derecho **"Subsanar con Copiloto"** ahora permite además **"Aplicar parche en Borrador vNext"**, creando una nueva versión `'B'` en `core_templateinstance` lista para revisión y aprobación en GESTITEL (`:8000`).
2. **Carril B — Redacción Narrativa Asistida por LLM Local (`Ollama qwen2.5-coder:7b` / fallback `Gemini`) con Post-Verificación:**
   - Para secciones que requieren redacción contextual (ej. análisis de necesidad y proporcionalidad de una EIPD `#29` Sec. B, resumen ejecutivo del Informe de Auditoría `#24`, análisis de causa raíz de una Medida Correctiva `#13`, contextualización de cambio climático en `#06` usando el `PEI 2025–2030`), AudiCode arma un *prompt* estructurado con:
     1. La sección exacta de la plantilla `.md` (incluyendo sus notas guía `[^cN]` como instrucciones al modelo).
     2. Los datos estructurados reales desde PostgreSQL (`demo.*`) y citas literales recuperadas del RAG institucional (`ns:evidencia_institucional`).
     3. Restricción explícita de salida: todo dato institucional que no conste en evidencia debe marcarse explícitamente como `[PENDIENTE DE CONFIRMACIÓN: ...]` (nunca inventarse).
   - **Post-verificación obligatoria (`verifier.py` + `SK-C06`):** Antes de devolver o guardar el borrador generado por LLM, `verifier.py` verifica que no existan expresiones prohibidas de certificación (`PROHIBIDAS`) y que toda cita normativa/institucional exista literalmente en `ns:evidencia_institucional`.

### 4.4 Modo 4 — Arquitectura RAG Forense con 3 Namespaces Aislados

Uno de los riesgos más graves al indexar 39 plantillas en blanco en AudiCode es **envenenar el RAG forense**: si un auditor pregunta *"¿La UNSA tiene política de retención o procedimiento de brechas?"* y el buscador recupera una plantilla en blanco de `docs/templates/iso-27701-2025/`, el agente podría afirmar falsamente que el control existe.

Para eliminarlo de raíz, se extiende `ce_doc_fragments` / `ce_doc_fragments_fts` (SQLite) y `VectorRAG` (`rag_manager.py`, ChromaDB) con un metadato obligatorio `rag_namespace` y `doc_kind`:

| Namespace RAG | Contenido Indexado | Permitido como Evidencia en `verifier.py` | Propósito Operativo |
| :--- | :--- | :---: | :--- |
| **`ns:normativa_plantillas`** | Los 39 `.md` maestros de `docs/templates/iso-27701-2025/` + `MAPEO_ISO27701_2025_A_PLANTILLAS.md` + extractos de ISO/IEC 27701:2025 y Ley 29733. | **NO** *(solo referencia normativa/estructural)* | Responder *"¿Qué debe contener una EIPD según ISO 27701:2025?"*, *"¿Qué plantilla cubre el control A.1.5.4?"*, generar rúbricas y guiar redacción. |
| **`ns:evidencia_institucional`** | Documentos oficiales reales (`docs/unsa-transparency/md/`: ROF, TUPA, FUT, PEI, Mapa Procesos 2026, Políticas vigentes) + instancias en `core_templateinstance` con **`status = 'V'` (Vigente y Aprobado)**. | **SÍ** *(única fuente válida de cita literal)* | Auditoría forense, verificación literal (`100% Tasa Cita Literal`), respuestas sobre cumplimiento real y detección de brechas. |
| **`ns:instancias_borrador`** | Instancias generadas en estado `'B'` (Borrador) o `'R'` (En revisión), incluidas las 9 instancias de `docs/pims-unsa/md/` mientras tengan `[Pendiente de firma]`. | **NO como evidencia vigente** *(citables explícitamente como `"BORRADOR NO APROBADO"`)* | Permitir al auditor revisar, comparar y depurar borradores antes de su aprobación formal sin confundirlos con controles vigentes (`R-018`). |

### 4.5 Modo 5 — Conexión con las 14 Skills Existentes + 3 Nuevas Skills en `apps/audicode/skills/`

AudiCode ya posee **14 skills publicadas** bajo `apps/audicode/skills/`. Cada skill incorporará una sección `## Plantillas ISO/IEC 27701:2025 Vinculadas` y scripts conectados al motor de plantillas:

| Skill en `apps/audicode/skills/` | Estado | Plantillas Vinculadas (`#01–#39`) | Acción Concreta de la Skill sobre la Plantilla |
| :--- | :---: | :--- | :--- |
| `consent-process-determination` (`SK-C01`) | Existente | `#06`, `#07`, `#28` | Evalúa SÍ/NO consentimiento por proceso, rellena columna `Base legal (BL-01..BL-06)` en `#28` ROPA Controller y cruza rol `4.1` en `#06`. |
| `consent-validity-checker` (`SK-C02`) | Existente | `#30` | Valida requisitos Art. 12–13, menores y prohibición de casillas premarcadas frente a reglas de `#30` Sec. 2. |
| `consent-validator` | Existente | `#30` | Audita flujos CMP/formularios web y simetría de revocación contra `#30` Sec. 2 y 3. |
| `consent-ledger-auditor` (`SK-C03`) | Existente | `#30` Sec. 6 | Audita integridad SHA-256, vencimientos, duplicados e historial del *Consent Ledger* exportado a `#30` Sec. 6. |
| `privacy-notice-reviewer` (`SK-C04`) | Existente | `#30` Sec. 4–5 | Audita avisos contra los **13 ítems `B.1.3.3` + 6 incisos Art. 18** de `#30` y propone cláusulas correctivas literales. |
| `privacy-policy-reviewer` | Existente | `#09`, `#30` | Contrasta Política interna `#09` (`5.2`) contra Avisos externos `#30` para verificar coherencia y vigencia (`A.3.3`). |
| `processor-terms-reviewer` (`SK-C05`) | Existente | `#34`, `#32` | Audita DPAs contra las 10 obligaciones de Tabla A.2 en `#34` y actualiza hoja `Encargados y DPA` de `#32`. |
| `processor-contract-validator` | Existente | `#34`, `#33`, `#35` | Valida cadena de subencargados (`A.2.5.7–9`), devolución/borrado (`A.2.4.3`) e instrucciones infractoras (`A.2.2.5`). |
| `consent-audit-on-write` (`SK-C06`) | Existente | `#30`, `#28`, `#29`, `#32`, `#34` | Ejecuta compuerta `< 5 ms` (`R-001`–`R-026`) al escribir consentimientos o aprobar instancias documentales. |
| `pia-reviewer` | Existente | `#29`, `#14`, `#15` | Ejecuta tamizaje `EIPD-01..07`, puntúa riesgos para titulares y genera borrador completo de `#29` (Secciones A–E). |
| `pii-rights-manager` | Existente | `#31`, `#35` | Calcula plazos legales (20d/10d `D.S. 016-2024-JUS`), instancia formulario `#31` Sec. 7 y verifica notificaciones `A.1.3.8`. |
| `pii-transfer-auditor` | Existente | `#32`, `#28`, `#33` | Audita mecanismos `A.1.5.2`, países `A.1.5.3` y mantiene actualizada la bitácora de `#32`. |
| `incident-response-planner` | Existente | `#37`, `#13` | Triaje evento vs. brecha `B.3.12`, cronómetro 72h/DPA, generación de `#37` Sec. 7 y apertura automática de `#13` (`10.2`). |
| `data-minimization-checker` | Existente | `#28`, `#29`, `#36` | Analiza esquemas SQL/formularios contra los campos declarados en `#28` ROPA y la Sección B de `#29` EIPD. |
| **`pims-template-architect`** | **Nueva** | `#01–#08`, `#10`, `#36`, `#39` | Orquesta selección de paquete por rol (`4.1`), instanciación masiva desde `core_organizationprofile` y control documental `7.5` (`R-023`). |
| **`pims-soa-risk-auditor`** | **Nueva** | `#14–#21` | Sincroniza y valida coherencia matemática/normativa entre Riesgos (`#15–#16`), SoA (`#18–#20`), Plan de Tratamiento (`#21`) y `demo.core_gapannexaassessment`. |
| **`pims-internal-audit-companion`** | **Nueva** | `#11–#13`, `#22–#27`, `#38` | Conduce auditorías internas (`#22–#27`), compila evidencia desde `ce_findings` y KPIs `#38`, y redacta borradores de Informe `#24`, NC `#13` y Minutas `#11`. |

### 4.6 Modo 6 — Extensión del Servidor MCP (`consent_pims_server.py`), API y UI del Workbench (`:7000`)

#### A) 6 Nuevas Tools en `consent_pims_server.py` (Total: 13 Tools MCP)
Se conservan las 7 tools existentes sin romper compatibilidad y se añaden 6 tools especializadas:
1. `pims_template_catalog(role_profile?, clause?, annex_control?, tier?, mandatory_only?)`: Lista y filtra las 39 plantillas con su estado de instanciación en la entidad.
2. `pims_template_instantiate(template_slug, target_code, custom_vars?, sync_from_db=true, export_formats=["md","docx"])`: Genera una instancia borrador (`status='B'`) autocompletada desde `core_organizationprofile` y `demo.*`, reportando `completeness_pct` y lista de `[placeholders]` pendientes.
3. `pims_template_audit(file_path_or_instance_code, expected_template_slug="auto")`: Ejecuta el auditor estructural determinista (rúbricas ISO 27701:2025 + detector de `[placeholders]` + reglas `R-014`/`R-015`/`R-023`..`R-026`) y devuelve score, hallazgos, citas literales y SHA-256.
4. `pims_template_remediate(instance_code, gap_ids, mode="deterministic"|"llm_assisted", create_draft_version=true)`: Genera cláusulas o secciones correctivas basadas en la plantilla maestra oficial (pasando por `verifier.py`) y opcionalmente crea una nueva versión borrador.
5. `pims_excel_sync(template_slug, direction="export"|"import", file_path?, run_audit=true)`: Importa o exporta cualquiera de los **6 libros `.xlsx` ISO/IEC 27701:2025** (`#15`, `#16`, `#28`, `#32`, `#33`, `#38`) preservando pestañas, fórmulas y validaciones.
6. `pims_readiness_matrix(role_profile="CONTROLLER")`: Calcula el tablero de preparación documental por Cláusula `4–10` y Anexo A (`A.1`/`A.2`/`A.3`), distinguiendo explícitamente `Sin Instanciar`, `Borrador (B)`, `En Revisión (R)` y `Vigente Aprobado (V)` — siempre encabezada por el descargo obligatorio de **`SK-C06` (No equivale a certificación ISO)**.

#### B) Evolución de la Interfaz de AudiCode Workbench (`apps/audicode/web/js/features/consent/`)
Aprovechando que `apps/audicode/web/lib/` **ya incluye** `mammoth.browser.min.js`, `docx.umd.min.js`, `xlsx.full.min.js` y `html2pdf.bundle.min.js`:
- **Nueva vista en Sidebar (`data-view="templates"`): "Plantillas ISO 27701:2025 (39)"** con selector de rol (`Completo 78` / `Controller 60` / `Processor 47`), filtros por Tier (`T1/T2/T3`) y por Cláusula `4–10`, indicadores de estado (`Sin Instanciar` / `Borrador %` / `Vigente`), y acciones rápidas por tarjeta:
  - *Previsualizar plantilla maestra* (renderiza el `.md` espejo con notas guía `[^cN]` resaltadas).
  - *Instanciar / Sincronizar con BD* (autocompleta y descarga `.docx`/`.xlsx`/`.md`).
  - *Auditar instancia* (abre vista comparativa Side-by-Side en `documents.js`).
  - *Abrir en GESTITEL (:8000)* (Deep Link `http://localhost:8000/?tab=documents&template={slug}`).
- **Extensión de `views/documents.js` (Visor Comparativo Forense):** Ampliar el selector de rúbricas de 2 tipos (`Art. 18` / `DPA`) a todos los tipos soportados (`Aviso 13 ítems B.1.3.3 + Art. 18`, `Política 5.2`, `DPA 10 cláusulas Tabla A.2`, `EIPD A–E`, `ARCO`, `Brecha PII`, `SoA`), añadiendo panel de `[placeholders]` pendientes y botón *"Guardar versión subsanada en GESTITEL"*.
- **Extensión de `views/auditor.js` (Drag-and-Drop):** Detección automática tanto de las 4 plantillas transaccionales GESTITEL como de cualquiera de las **39 plantillas ISO/IEC 27701:2025** (`.docx`, `.xlsx`, `.pdf`, `.md`), devolviendo dictamen forense estructurado con SHA-256.
- **Chips Contextuales en Copiloto PIMS (`consent_app.js`):** Al estar en la vista `templates`, sugerir prompts deterministas como *"¿Qué plantillas obligatorias faltan para PII Controller?"*, *"Generar EIPD borrador para Comedor Biométrico (`PROC-UNSA-02`)"* o *"Auditar `UNSA-PIMS-PRO-002` contra los 13 requisitos B.1.3.3"*.

---

## 5. Flujos Operativos End-to-End (Casos de Uso UNSA)

### 5.1 Flujo A: Alta de Nuevo Tratamiento de Alto Riesgo (Ej. Comedor Biométrico `TUPA N.º 24` — `PROC-UNSA-02`)

```mermaid
sequenceDiagram
    autonumber
    actor DPO as DPO / Propietario Proceso (UNSA)
    participant G as GESTITEL (:8000)
    participant PG as PostgreSQL (demo.*)
    participant A as AudiCode (:7000)
    participant TPL as Template Engine (39 Plantillas)

    DPO->>G: Registra/actualiza proceso PROC-UNSA-02 (Comedor Biométrico)
    G->>A: Consulta SK-C01 (evaluar_licitud_proceso)
    A-->>G: Dictamen: SÍ requiere consentimiento ESCRITO (Art. 13.5) + EIPD obligatoria (EIPD-02)
    G->>TPL: Actualiza fila en #28 ROPA Controller (.xlsx con fórmulas)
    G->>TPL: Instancia #29 Formulario EIPD/DPIA (pre-llenado con Perfil UNSA + Proceso)
    DPO->>A: Solicita revisión de borrador EIPD (#29) + DPA proveedor biométrico (#34)
    A->>A: Ejecuta pia-reviewer + processor-terms-reviewer (rúbrica 10 cláusulas Tabla A.2)
    A-->>DPO: Dictamen + cláusulas correctivas si hay brechas (R-015 / R-020)
    G->>TPL: Genera Aviso POL-UNSA-BIEN-v2.1 desde #30 Sec. 5 (13 elementos B.1.3.3)
    DPO->>G: Aprueba EIPD (#29), DPA (#34) y Aviso (#30) -> status='V' (SHA-256)
    G->>PG: Persiste core_documentversion + core_templateinstance (Vigente)
    PG-->>A: Re-indexa en ns:evidencia_institucional (habilita citas literales)
    Note over G,A: Captura operativa en producción: cada consentimiento pasa Audit-on-Write (< 5 ms, R-001..R-022)
    DPO->>G: Exporta #30 Sec. 6 (Consent Ledger) y #32 (Transferencias/DPAs) para auditoría ANPDP
```

### 5.2 Flujo B: Auditoría Forense y Remediación de Instrumentos Reales UNSA (Ej. FUT `RCU 0262-2020` / INFOUNSA)

1. El auditor arrastra `RCU-0262-2020_FUT_UNSA.md` o `Politica_Privacidad_InfoUNSA_actual.md` al módulo *Auditoría de Archivos* de AudiCode (`:7000`).
2. `document_auditor.py` clasifica el documento, ejecuta la rúbrica de `#30` (13 elementos `B.1.3.3` + 6 incisos Art. 18 + detector de cláusulas ilícitas) en `< 10 ms` y emite `BLOQUEADO` señalando: ausencia de aviso Art. 18, falta de casillas granulares, ausencia de canal ARCO, retención indefinida / opt-out ilícito y falta de datos de tutor para menores (`R-006`, `R-007`, `R-011`, `R-012`, `R-013`, `R-014`).
3. El auditor hace clic en **"Subsanar usando Plantilla #30 (`tpl-consent-notice`)"**.
4. AudiCode invoca `pims_template_remediate`, compone la **Sección VI Correctiva del FUT** y el **Aviso de Privacidad v2.0** con datos verificados de `core_organizationprofile` (UNSA), valida la redacción con `verifier.py` (cero citas inventadas, cero promesas de certificación) y crea una instancia Borrador (`status='B'`) en GESTITEL vía API, abriendo el Deep Link para revisión legal y aprobación formal.

### 5.3 Flujo C: Ciclo Completo de Auditoría Interna, No Conformidades y Revisión por la Dirección (`Cl. 9–10`)

1. En **GESTITEL (`:8000` — Módulo Auditorías)** se crea la auditoría anual `AUD-PIMS-2026-01` bajo el perfil `PII Controller`. El sistema siembra automáticamente los ítems de `#26 Apéndice 3a (Cl. 4.1–10.2 + 60 controles)` en `core_auditchecklistitem` y genera `#23 Programa Anual de Auditoría`.
2. Se ejecuta una corrida forense en AudiCode (`POST /api/ce/runs`) + `pims_readiness_matrix("CONTROLLER")`.
3. AudiCode cruza automáticamente los resultados de `ce_findings` (`R-001`–`R-026`) y el estado de instancias vigentes (`core_templateinstance`) con cada fila del checklist `#26`, marcando evidencias literales donde existan y señalando **No Conformidades** donde falten documentos obligatorios o existan registros `BLOQUEADO`.
4. Para cada No Conformidad crítica, el sistema pre-genera un borrador de **`#13 Formulario de Medidas Correctivas (10.2)`** vinculado a `core_auditactionplan` y compila **`#24 Informe de Auditoría Interna`**.
5. Al cierre del trimestre/año, AudiCode consolida los KPIs en **`#38 Matriz de Objetivos 6.2 y Seguimiento 9.1 (.xlsx)`** y pre-puebla las 5 entradas obligatorias (`9.3.2 a–e`) en **`#11 Minutas de Revisión por parte de la Dirección`** listas para la sesión del Consejo Universitario / Rectorado.

---

## 6. Hoja de Ruta de Implementación por Fases (Roadmap)

| Fase | Nombre y Objetivo | Alcance de Plantillas | Entregables Clave en Código y Datos | Dependencias |
| :---: | :--- | :--- | :--- | :--- |
| **Fase 0** | **Alineamiento Normativo y Manifiesto Canónico** | Catálogo 39/39 (metadata) | 1. Crear `docs/templates/iso-27701-2025/template_manifest.json` con metadatos, placeholders y hashes SHA-256 de las 39 plantillas.<br>2. Unificar tabla canónica `rules_catalog.py` resolviendo el desfase de `R-001`–`R-018` entre `rules.py`, `deterministic_handlers.py` y Blueprint `05_`.<br>3. Actualizar referencias normativas (`7.2.x` → `A.1.x`/`A.2.x`/`A.3.x` y `D.S. 003-2013-JUS` → `D.S. 016-2024-JUS`).<br>4. Configurar volumen de solo lectura `PIMS_TEMPLATES_ROOT` en `docker-compose.yml` y `settings.py`. | Ninguna (bloqueante para Fases 1–4) |
| **Fase 1** | **Infraestructura PIMS en GESTITEL y Motor de Renderizado** | Infraestructura 39/39 + carga inicial de 9 instancias UNSA (`docs/pims-unsa/`) | 1. Migración SQL `02_pims_templates_iso27701.sql` en `apps/gestitel/database/migrations/` (`core_pimstemplate`, `core_templateinstance`, `core_organizationprofile`, `core_privacyobjective`, `core_kpiresult`, `core_pimschange`).<br>2. Implementar paquete `pims_template_engine` (renderizador `.docx` run-safe, `.xlsx` formula-safe, `.md` + escáner `[placeholders]` + SHA-256).<br>3. Quitar `document_limit: 20` y mock de versiones en `documents_routes.py`; añadir `pims_templates_routes.py` (`/api/pims-templates/*`).<br>4. Seeder automático que cargue las 39 plantillas maestras y registre las 9 instancias UNSA existentes como instancias iniciales en estado `'R'` (En revisión, por firmas pendientes). | Fase 0 |
| **Fase 2** | **Integración Nivel 1 en AudiCode (Agente de Consentimiento)** | **10 plantillas T1:** `#09`, `#18/#19`, `#28`, `#29`, `#30`, `#31`, `#32`, `#33`, `#34`, `#35` | 1. Evolucionar `document_auditor.py` con rúbricas de `#30` (13 ítems `B.1.3.3` + Art. 18 + cláusulas ilícitas), `#34` (10 cláusulas Tabla A.2), `#09`, `#29` (EIPD) y `#31` (ARCO).<br>2. Reemplazar cláusulas hardcodeadas de `deterministic_handlers.py` por carga viva desde `#30`/`#34`/`#31`.<br>3. Implementar los **3 namespaces RAG** (`ns:normativa_plantillas`, `ns:evidencia_institucional`, `ns:instancias_borrador`) en `sqlite_backend.py`, `rag_manager.py` y `verifier.py`.<br>4. Añadir 6 tools MCP en `consent_pims_server.py` (total 13) y endpoints `/api/ce/pims-templates/*`.<br>5. Conectar las 14 skills existentes en `apps/audicode/skills/` y construir vista `templates` + mejora de `documents.js` en `:7000`. | Fase 1 |
| **Fase 3** | **Integración Nivel 2 (Riesgos, SoA, Brechas, KPIs y Auditoría)** | **17 plantillas T2:** `#05–#08`, `#14–#17`, `#20–#27`, `#36–#39` | 1. Conectar `arcop_routes.py`, `audits_routes.py`, `incidents_routes.py`, `risks_routes.py` y `trainings_routes.py` a PostgreSQL `demo.*`.<br>2. Sincronización Excel bilateral `pims_excel_sync` para los **6 libros `.xlsx` ISO 27701:2025** (`#15`, `#16`, `#28`, `#32`, `#33`, `#38`) verificando preservación del 100 % de fórmulas.<br>3. Generación automática de SoA por rol (`#18`/`#19`/`#20`) y checklists de auditoría (`#25`/`#26`/`#27`).<br>4. Activar reglas cruzadas **`R-019`–`R-026`** en `audit_gate.py` + crear skills `pims-soa-risk-auditor` y `pims-internal-audit-companion`. | Fase 2 |
| **Fase 4** | **Integración Nivel 3, Cierre PDCA y Validación E2E** | **12 plantillas T3:** `#01–#04`, `#10–#13` + variantes de rol y mapa de 15 pasos | 1. Integrar `#02` Mapa Visual de 15 pasos en Dashboard de GESTITEL y AudiCode.<br>2. Habilitar flujos completos de `#10` Capacitación (`7.2`), `#11` Minutas Revisión por la Dirección (`9.3`) y `#12–#13` Medidas Correctivas (`10.2`), más skill `pims-template-architect`.<br>3. Generar las instancias base UNSA para las 30 plantillas restantes en estado `'B'`/`'R'` (marcando explícitamente brechas reales como designación de ODP en ROF).<br>4. Ejecutar suite automatizada `pytest` + Playwright E2E + auditoría de **Hard Gates** (Sección 8.3). | Fase 3 |

---

## 7. Riesgos Técnicos, Normativos y Contramedidas

| # | Riesgo Identificado | Impacto | Contramedida Arquitectónica Obligatoria |
| :---: | :--- | :---: | :--- |
| **1** | **Contaminación del RAG Forense con plantillas en blanco** (el agente cita una plantilla maestra como si fuera política vigente de la UNSA). | **CRÍTICO** | Aislamiento estricto en 3 namespaces (`ns:normativa_plantillas`, `ns:evidencia_institucional`, `ns:instancias_borrador`). `verifier.py` solo acepta citas de `ns:evidencia_institucional` (`status='V'`). Pruebas de regresión con preguntas trampa en `SK-C06`. |
| **2** | **Corrupción de fórmulas Excel al leer/escribir con `openpyxl`** (las notas en `.md` muestran sintaxis en español `CONTARA`/`SI.ERROR`, mientras el estándar OOXML interno de Excel almacena siempre nombres de función en inglés `COUNTA`/`IFERROR`; además `openpyxl` no recalcula valores en caché). | **ALTO** | Escribir **únicamente** en celdas de datos respetando el mapa de columnas editables de `template_manifest.json`; cuando sea necesario insertar nuevas filas con fórmulas, emitir siempre sintaxis OOXML en inglés (`IFERROR`, `COUNTA`, `COUNTIF`, `COUNTIFS`, `VLOOKUP`, `MAX`, `AVERAGE`) y probar recálculo automático al abrir en LibreOffice/Excel (`soffice --headless --convert-to xlsx` en CI). |
| **3** | **Ruptura de placeholders `[corchetes]` fragmentados en múltiples `<w:r>` (*runs*) o corrupción de comentarios OOXML dentro de `.docx`** (Word suele partir `[nombre de la organización]` en 3 o 4 nodos XML distintos e intercalar `commentRangeStart`/`End`). | **ALTO** | Implementar reemplazo OOXML *paragraph/cell-level run-safe y comment-aware* (excluir `w:commentRangeStart/End` y `CommentReference` al concatenar texto, reemplazar en el primer `<w:r>` afectado y vaciar los restantes, aplicando lo mismo en `header1.xml`/`footer1.xml`), más depuración OOXML limpia (`strip_template_notes=True`) y escaneo `R-023` al publicar `'V'`. |
| **4** | **Desincronización entre estado en memoria de GESTITEL (`state.py`), PostgreSQL (`demo.*`) y SQLite de AudiCode (`app.db`)**. | **ALTO** | Designar a PostgreSQL `demo.*` como única fuente de verdad operativa; extender `_pull_from_postgres_if_available()` en `sqlite_backend.py` para sincronizar también `core_pimstemplate`, `core_templateinstance` y `core_organizationprofile`, reservando SQLite exclusivamente como caché FTS5 y respaldo *offline*. |
| **5** | **Ilusión de "cumplimiento automático" al instanciar 39 plantillas con IA** (riesgo legal/auditoría: tener 39 documentos generados no implica que los controles estén implantados ni aprobados). | **CRÍTICO** | Toda plantilla generada nace obligatoriamente en estado **`B` (Borrador)** con banner visible `"BORRADOR NO APROBADO — NO CONSTITUYE EVIDENCIA DE CUMPLIMIENTO"`. El paso a **`V` (Vigente)** exige `completeness_pct == 100%` (o excepciones justificadas), dictamen `!= BLOQUEADO` y aprobación humana registrada (`approved_by_id` + `approved_at`). `SK-C06` prohíbe emitir certificación en todo momento. |
| **6** | **Fuga de PII real al LLM Cloud (Gemini) al redactar o auditar plantillas operativas** (Consent Ledger `#30`, ARCO `#31`, Brechas `#37`). | **ALTO** | Toda auditoría sobre registros con PII nominal (DNI, nombres, salud, biometría) se ejecuta **100 % en la capa determinista local (`0 tokens`)** o sobre **Ollama local (`127.0.0.1:11434`)**. Antes de cualquier desborde opcional a Gemini, aplicar seudonimización automática de DNI, correos y nombres (`TITULAR_001`). |

---

## 8. Anexo Técnico: Manifiesto Declarativo, Contratos API/MCP y Hard Gates

### 8.1 Esquema Ejemplo de `template_manifest.json`

```json
{
  "manifest_version": "1.0.0",
  "standard": "ISO/IEC 27701:2025",
  "total_templates": 39,
  "role_profiles": {
    "BOTH":       { "controls_total": 78, "soa_slug": "tpl-soa-full",       "audit_check_slug": "tpl-audit-check-full" },
    "CONTROLLER": { "controls_total": 60, "soa_slug": "tpl-soa-controller", "audit_check_slug": "tpl-audit-check-ctrl" },
    "PROCESSOR":  { "controls_total": 47, "soa_slug": "tpl-soa-processor",  "audit_check_slug": "tpl-audit-check-proc" }
  },
  "templates": [
    {
      "id": 30,
      "template_code": "TPL-27701-30",
      "slug": "tpl-consent-notice",
      "title": "Procedimiento y Registro de Consentimiento y Aviso de Privacidad",
      "tier": "T1",
      "pims_role": "C",
      "is_mandatory_iso": true,
      "file_format": "docx",
      "gestitel_module": "consents",
      "iso_clauses": ["7.5.2", "8.1"],
      "annex_a_controls": ["A.1.2.4", "A.1.2.5", "A.1.3.3", "A.1.3.4", "A.1.3.5", "A.1.3.8"],
      "law_29733_refs": ["Art. 12", "Art. 13", "Art. 18", "D.S. 016-2024-JUS"],
      "source_office_path": "08_Controles_y_operacion_PIMS/PII_Controller/Procedimiento_y_Registro_de_consentimiento_y_aviso_privacidad_ES.docx",
      "source_md_path": "08_Controles_y_operacion_PIMS/PII_Controller/md/Procedimiento_y_Registro_de_consentimiento_y_aviso_privacidad_ES.md",
      "docx_spec": {
        "has_title_pg": true,
        "meta_table_headerless": true,
        "history_rows_preallocated": 8,
        "has_native_ooxml_comments": true
      },
      "audicode_skills": ["consent-validity-checker", "consent-validator", "consent-ledger-auditor", "privacy-notice-reviewer", "consent-audit-on-write"],
      "audicode_rules": ["R-001", "R-004", "R-005", "R-006", "R-007", "R-008", "R-009", "R-010", "R-011", "R-012", "R-013", "R-014", "R-017", "R-018", "R-023"],
      "dynamic_tables": [
        { "section": "6", "source_table": "demo.core_consent", "join_history": "demo.core_consenthistory" }
      ],
      "rubric_id": "rubric_privacy_notice_b133_art18"
    },
    {
      "id": 28,
      "template_code": "TPL-27701-28",
      "slug": "tpl-ropa-controller",
      "title": "Registro de Actividades de Tratamiento (ROPA) — PII Controller",
      "tier": "T1",
      "pims_role": "C",
      "is_mandatory_iso": true,
      "file_format": "xlsx",
      "gestitel_module": "processes",
      "iso_clauses": ["8.1"],
      "annex_a_controls": ["A.1.2.9", "A.1.2.2", "A.1.2.3", "A.1.2.8", "A.1.4.8", "A.1.5.2", "A.1.5.3"],
      "law_29733_refs": ["Art. 6", "Art. 12", "Art. 14", "Art. 15"],
      "source_office_path": "08_Controles_y_operacion_PIMS/PII_Controller/Registro_de_actividades_de_tratamiento_ROPA_Controller_ES.xlsx",
      "source_md_path": "08_Controles_y_operacion_PIMS/PII_Controller/md/Registro_de_actividades_de_tratamiento_ROPA_Controller_ES.md",
      "excel_spec": {
        "data_sheet": "ROPA Controller",
        "header_row": 3,
        "first_data_row": 4,
        "protected_formula_sheets": ["Resumen KPIs", "Bases legales y categorías"],
        "columns_count": 14,
        "has_native_ooxml_comments": true
      },
      "audicode_skills": ["consent-process-determination", "data-minimization-checker"],
      "audicode_rules": ["R-001", "R-002", "R-016", "R-019"],
      "rubric_id": "rubric_ropa_controller_xlsx"
    }
  ]
}
```

### 8.2 Contratos REST y MCP Propuestos

#### A) GESTITEL (`:8000`) — Nuevo Router `pims_templates_routes.py`
| Método y Ruta | Descripción |
| :--- | :--- |
| `GET /api/organization-profile/` · `PUT /api/organization-profile/` | Leer/actualizar perfil institucional (`org_name`, RUC, domicilio, ODP, rol `4.1`: `BOTH`/`CONTROLLER`/`PROCESSOR`). |
| `GET /api/pims-templates/` | Catálogo de las 39 plantillas filtrable por `role`, `tier`, `module`, `clause`, `control`, `mandatory_only`, con conteo de instancias activas. |
| `GET /api/pims-templates/{slug}/preview/` | Devuelve el `.md` espejo maestro, lista de placeholders requeridos y metadatos ISO. |
| `GET /api/pims-templates/{slug}/download-blank/` | Descarga la plantilla maestra original en blanco (`.docx` o `.xlsx`). |
| `POST /api/pims-templates/{slug}/instantiate/` | Crea una instancia en `core_templateinstance` + `core_document` (`status='B'`), autocompleta variables globales + tablas de `demo.*`, genera `.docx`/`.xlsx`/`.md` y devuelve `completeness_pct` + `unresolved_placeholders`. |
| `GET /api/pims-instances/` · `GET /api/pims-instances/{id}/` | Lista/detalle de instancias documentales con historial de versiones, dictamen de AudiCode y enlace de descarga. |
| `PATCH /api/pims-instances/{id}/` | Actualiza variables/contenido y regenera artefactos versionados + SHA-256. |
| `POST /api/pims-instances/{id}/sync-from-db/` | Re-sincroniza tablas vivas (Consent Ledger, ROPA, SoA, Riesgos, KPIs, Checklist) sin perder texto narrativo editado. |
| `POST /api/pims-instances/{id}/approve/` | Ejecuta compuerta previa contra AudiCode (`R-023` + rúbrica) y promueve a `'V'` (Vigente), archivando la versión anterior como `'O'` y disparando re-indexación en `ns:evidencia_institucional`. |

#### B) AudiCode (`:7000`) — Extensión de `consent_agent_routes.py`
| Método y Ruta | Descripción |
| :--- | :--- |
| `GET /api/ce/pims-templates` | Lista las 39 plantillas con métricas de cobertura, estado de instancia y reglas/skills asociadas. |
| `GET /api/ce/pims-templates/readiness` | Matriz de cobertura Cláusulas `4–10` + Anexo A (`78`/`60`/`47`) según rol activo, con aviso `SK-C06`. |
| `POST /api/ce/pims-templates/{slug}/instantiate` | Instancia borrador desde AudiCode (determinista o con redacción narrativa asistida verificada por `verifier.py`) y persiste en GESTITEL/PG. |
| `POST /api/ce/pims-templates/audit` | Audita un archivo subido (`.docx`/`.xlsx`/`.pdf`/`.md`) o `instance_code` contra la rúbrica de la plantilla ISO 27701:2025 correspondiente. |
| `POST /api/ce/pims-templates/remediate` | Genera cláusulas/secciones de subsanación basadas en la plantilla maestra oficial y crea parche borrador `vNext`. |
| `POST /api/ce/pims-templates/excel/{slug}/sync` | Importa o exporta uno de los 6 libros `.xlsx` ISO 27701:2025 ejecutando validación de fórmulas y reglas deterministas. |

### 8.3 Hard Gates de Verificación y Aceptación

Ninguna fase se considerará cerrada sin superar de forma automatizada los siguientes **Hard Gates**:

| Gate | Métrica | Umbral Obligatorio | Mecanismo de Verificación |
| :---: | :--- | :---: | :--- |
| **G-01** | Cobertura de catálogo ISO/IEC 27701:2025 | **39/39** plantillas registradas con SHA-256 válido | `pytest` sobre `template_manifest.json` vs. filesystem |
| **G-02** | Latencia de compuerta determinista `Audit-on-Write` (`R-001`–`R-026`) | **< 5 ms** por registro (`0 tokens`) | Benchmark automatizado sobre dataset UNSA |
| **G-03** | Integridad de fórmulas en los 6 `.xlsx` exportados | **100 %** fórmulas intactas (`0 #REF! / #NAME? / #VALUE!`) | Recálculo headless con LibreOffice + validación `openpyxl` |
| **G-04** | Detección de `[placeholders]` y comentarios OOXML residuales (`R-023`) | **100 % Recall** en documentos en estado `'V'` | Suite `pytest` con fixtures incompletos, con `[^cN]` y con `word/comments.xml` / `xl/comments1.xml` residuales |
| **G-05** | Tasa de Cita Literal y Cero Contaminación RAG | **100 %** literalidad; **0 %** citas de `ns:normativa_plantillas` presentadas como evidencia vigente | Suite de pruebas trampa `verifier.py` + `SK-C06` |
| **G-06** | Falsos Conforme Críticos en auditoría documental (`#30`, `#34`, `#29`, `#37`) | **0** falsos conformes críticos | Fixtures forenses UNSA reales (FUT 2020, Política 2021, INFOUNSA, DPA incompleto) |
| **G-07** | Roundtrip bilateral GESTITEL (`:8000`) ↔ AudiCode (`:7000`) | **100 %** persistencia íntegra + Deep Links operativos | Suite E2E Playwright sobre ambos puertos + PostgreSQL `:5433` |
