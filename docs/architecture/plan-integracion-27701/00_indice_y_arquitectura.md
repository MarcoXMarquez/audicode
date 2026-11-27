# Índice Maestro y Arquitectura Objetivo: Integración de 39 Plantillas ISO/IEC 27701:2025

**Plan Maestro Padre:** [`06_plan_integracion_plantillas_iso27701_pims_audicode.md`](../06_plan_integracion_plantillas_iso27701_pims_audicode.md)  
**Estándar Normativo:** ISO/IEC 27701:2025 (2.ª edición, Cláusulas `4–10`, Anexo A `78 controles` [`31 A.1 + 18 A.2 + 29 A.3`] y Anexo B) · Ley N.° 29733 · `D.S. N.° 016-2024-JUS`  
**Servicios Objetivo:** GESTITEL (`apps/gestitel`, `:8000`) · PostgreSQL (`gestitel_db`, esquema `demo`, `:5433`) · AudiCode (`apps/audicode`, `:7000`)

---

## 1. Mapa de Documentos Modulares y Dependencias

```mermaid
flowchart LR
    F0["Fase 0\nManifiesto 39/39 y\nReglas R-001..R-018\n(Gate G-01)"]
    F1["Fase 1\nSQL demo.*, Motor OOXML\nGESTITEL :8000 y 9 UNSA\n(Gates G-01, G-04)"]
    F2["Fase 2\n10 Plantillas T1, Auditor v2,\n3 RAG, 6 MCP, Workbench\n(Gates G-02, G-05, G-06)"]
    F3["Fase 3\n17 Plantillas T2, PG Módulos,\npims_excel_sync, SoA, R-019..R-026\n(Gates G-02, G-03, G-04)"]
    F4["Fase 4\n12 Plantillas T3, PDCA,\n30 Borradores UNSA y E2E\n(Gates G-01..G-07)"]

    F0 --> F1 --> F2 --> F3 --> F4
```

| Archivo Modular | Foco Técnico | Plantillas Cubiertas | Hard Gates | Enlace |
| :--- | :--- | :---: | :---: | :--- |
| **Índice y Arquitectura** | Visión TO-BE, anatomía OOXML `iso-27001-2013` y DoD Global | `39/39` | `G-01..G-07` | [`00_indice_y_arquitectura.md`](00_indice_y_arquitectura.md) |
| **Fase 0** | `template_manifest.json`, `rules_catalog.py` (`R-001`–`R-018`) y `PIMS_TEMPLATES_ROOT` | Catálogo `39/39` | `G-01` | [`fase_0_manifiesto_y_alineamiento_normativo.md`](fase_0_manifiesto_y_alineamiento_normativo.md) |
| **Fase 1** | Migración `02_pims_templates_iso27701.sql`, `pims_template_engine` OOXML, `pims_templates_routes.py` | Infra `39/39` + `9` UNSA | `G-01`, `G-04` | [`fase_1_infraestructura_gestitel_y_motor_plantillas.md`](fase_1_infraestructura_gestitel_y_motor_plantillas.md) |
| **Fase 2** | `document_auditor.py` v2, 3 namespaces RAG, 6 tools MCP, skills y UI `:7000` | `10` T1 (`#09, #18/#19, #28–#35`) | `G-02`, `G-05`, `G-06` | [`fase_2_audicode_nucleo_consentimiento_rag_mcp.md`](fase_2_audicode_nucleo_consentimiento_rag_mcp.md) |
| **Fase 3** | Migración PG de módulos GESTITEL, `pims_excel_sync` (6 `.xlsx`), SoA/Checklists, `R-019`–`R-026` | `17` T2 (`#05–#08, #14–#17, #20–#27, #36–#39`) | `G-02`, `G-03`, `G-04` | [`fase_3_riesgos_soa_brechas_kpis_y_auditoria.md`](fase_3_riesgos_soa_brechas_kpis_y_auditoria.md) |
| **Fase 4** | Mapa 15 pasos `#02`, PDCA (`#10`–`#13`), 30 borradores UNSA y Playwright E2E | `12` T3 (`#01–#04, #10–#13` + var.) | `G-01..G-07` | [`fase_4_cierre_pdca_unsa_y_validacion_e2e.md`](fase_4_cierre_pdca_unsa_y_validacion_e2e.md) |

---

## 2. Línea Base OOXML Homologada (Insumo Verificado)

Tanto las **39 plantillas maestras** en [`docs/templates/iso-27701-2025/`](../../templates/iso-27701-2025/MAPEO_ISO27701_2025_A_PLANTILLAS.md) como las **9 instancias UNSA** en [`docs/pims-unsa/`](../../pims-unsa/README_INTEGRACION_AUDICODE_GESTITEL.md) comparten el estándar visual `iso-27001-2013` y comentarios nativos OOXML:

1. **`.docx`:** Tipografía `Calibri`, márgenes `2.5 cm` (`1417 dxa`), `<w:titlePg/>` con `footer2.xml` en portada (salvo 6 apéndices tabulares puros), ficha de portada `tbl[0]` sin fila `'Campo | Valor'`, `Historial de modificaciones` (`tbl[1]`) de 8 filas, `TOC \o "1-3" \h \z \u` nativo, tablas `#D9D9D9` (`#0070C0` en SoA `#18–#20`, `#F2F2F2` en Gestión de registros) y comentarios nativos en `word/comments.xml` (`Marco Marquez` / `MM`).
2. **`.xlsx`:** Tipografía `Calibri`, cabeceras `#D9D9D9` en `header_row = 3` (`first_data_row = 4`) para `#15, #28, #32, #33, #38` y `header_row = 4` (`first_data_row = 5`) para `#16`, bordes `#000000`, fórmulas OOXML en inglés intactas y comentarios nativos en `xl/comments1.xml` + `xl/drawings/vmlDrawing1.vml` (`Marco Marquez`).
3. **`.md`:** Espejo sincronizado con sección `## Notas y comentarios de la plantilla` (`[^cN]: **Marco Marquez:** ...`).

---

## 3. Hard Gates Globales (`G-01`–`G-07`)

| Gate | Métrica | Umbral Obligatorio | Fase de Cierre |
| :---: | :--- | :---: | :---: |
| **G-01** | Cobertura de catálogo ISO/IEC 27701:2025 en `template_manifest.json` | **39/39** con SHA-256 válido | Fase 0 / Fase 1 |
| **G-02** | Latencia de compuerta determinista (`R-001`–`R-026`) | **< 5 ms** por registro (`0 tokens`) | Fase 2 / Fase 3 |
| **G-03** | Integridad de fórmulas en los 6 `.xlsx` exportados | **100 %** intactas (`0 #REF!/#NAME?`) | Fase 3 |
| **G-04** | Detección de `[placeholders]` y comentarios OOXML residuales (`R-023`) | **100 % Recall** en estado `'V'` | Fase 1 / Fase 3 |
| **G-05** | Tasa de Cita Literal y Cero Contaminación RAG | **100 %** literal; **0 %** citas de plantillas | Fase 2 |
| **G-06** | Falsos Conforme Críticos en auditoría (`#30, #34, #29, #37`) | **0** falsos conformes críticos | Fase 2 |
| **G-07** | Roundtrip bilateral GESTITEL (`:8000`) ↔ AudiCode (`:7000`) | **100 %** persistencia + Deep Links | Fase 4 |

---

## 4. Definition of Done (DoD) Global del Proyecto

- [ ] Las 5 fases (`Fase 0` a `Fase 4`) cumplen el 100 % de sus respectivos **DoD** individuales.
- [ ] Todos los **Hard Gates (`G-01` a `G-07`)** pasan en ejecución automatizada (`pytest` + LibreOffice headless + Playwright E2E).
- [ ] Cero modificaciones destructivas sobre `docs/templates/iso-27701-2025/` ni `docs/templates/iso-27001-2013/`.
- [ ] Toda instancia generada automáticamente nace en `'B'` o `'R'` con banner visible y `SK-C06` activo (cero promesas de certificación ISO).
