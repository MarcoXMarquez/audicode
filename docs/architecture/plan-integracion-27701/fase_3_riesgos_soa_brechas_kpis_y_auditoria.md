# Fase 3: Nivel 2 — Riesgos, SoA, Brechas, KPIs, Excel Sync y Reglas Cruzadas (`R-019`–`R-026`)

**Plan Padre:** [`06_plan_integracion_plantillas_iso27701_pims_audicode.md`](../06_plan_integracion_plantillas_iso27701_pims_audicode.md)  
**Dependencias:** [`fase_2_audicode_nucleo_consentimiento_rag_mcp.md`](fase_2_audicode_nucleo_consentimiento_rag_mcp.md)  
**Alcance (17 Plantillas Tier 2):** `#05–#08`, `#14–#17`, `#20–#27`, `#36–#39`  
**Hard Gates Asociados:** **`G-02`**, **`G-03`**, **`G-04`**

---

## 1. Objetivo

Conectar los módulos operativos de GESTITEL actualmente en memoria a PostgreSQL `demo.*`, habilitar la sincronización bilateral de los **6 libros `.xlsx` normativos** preservando el 100 % de sus fórmulas, automatizar la generación de SoA y checklists por perfil de rol (`78/60/47`), y activar las **8 reglas deterministas cruzadas `R-019`–`R-026`**.

---

## 2. Entregables Técnicos Exactos

1. **Migración de Módulos GESTITEL a PostgreSQL (`demo.*`):**
   - Sustituir listas en memoria (`state.*_db`) por consultas/escrituras reales en `arcop_routes.py` (`core_arcorequest`), `audits_routes.py` (`core_audit*`), `incidents_routes.py` (`core_incident*`), `risks_routes.py` (`core_riskevaluation`, `core_risktreatment`) y `trainings_routes.py` (`core_training*`).
   - Extender `_pull_from_postgres_if_available()` en `apps/audicode/.../sqlite_backend.py` para sincronizar `core_pimstemplate`, `core_templateinstance` y `core_organizationprofile`.

2. **Sincronización Excel Bilateral (`pims_excel_sync`) para los 6 Libros `.xlsx`:**
   - Soportar exportación e importación de `#15` (200 fórm.), `#16` (100 fórm.), `#28` (9 fórm. en UNSA), `#32`, `#33` y `#38`.
   - Escribir exclusivamente desde `first_data_row` (`4` en `#15/#28/#32/#33/#38`; `5` en `#16`), emitir nuevas fórmulas siempre en sintaxis OOXML inglesa (`COUNTA`, `COUNTIF`, `VLOOKUP`, `IFERROR`, `MAX`, `AVERAGE`) y validar recálculo con LibreOffice headless (`0 #REF! / #NAME? / #VALUE!`).

3. **Generación Automática por Rol (`4.1`) de SoA y Checklists:**
   - Generar `#18` (78 controles), `#19` (60) o `#20` (47) desde `core_annexacontrol` + `core_gapannexaassessment` manteniendo cabecera `#0070C0` y bloque de aceptación de riesgos residuales (`6.1.3 g`).
   - Sembrar automáticamente `core_auditchecklistitem` desde `#25` (78), `#26` (60) o `#27` (47) al crear una auditoría y exportar corridas `RUN-*` de AudiCode a `#24 Informe de Auditoría Interna`.

4. **Reglas Deterministas Cruzadas (`R-019`–`R-026`) y 2 Nuevas Skills:**
   - Implementar `R-019` (ROPA vs. Consentimiento), `R-020` (Sensibles sin EIPD `'V'`), `R-021` (Flujo transfronterizo ausente en `#32`), `R-022` (Encargado sin DPA vigente), `R-023` (Vigente `'V'` con `[placeholders]`, `[^cN]` o **comentarios OOXML residuales `word/comments.xml` / `xl/comments1.xml`**), `R-024` (Riesgos sin doble impacto Org+Titulares), `R-025` (Rol `4.1` vs. SoA) y `R-026` (Brecha/NC > 10d sin `#13`) en `< 5 ms`.
   - Crear `apps/audicode/skills/pims-soa-risk-auditor/` y `apps/audicode/skills/pims-internal-audit-companion/`.

---

## 3. Definition of Done (DoD — Fase 3)

- [ ] `arcop_routes.py`, `audits_routes.py`, `incidents_routes.py`, `risks_routes.py` y `trainings_routes.py` persisten 100 % en PostgreSQL `demo.*` (reiniciar backend no pierde datos).
- [ ] Roundtrip export/import de los **6 libros `.xlsx`** (`#15, #16, #28, #32, #33, #38`) verificado con LibreOffice headless: **100 % de fórmulas intactas** y `0` errores de fórmula (`G-03`).
- [ ] Reglas `R-019`–`R-026` ejecutadas en `< 5 ms` por registro (`G-02`), y `R-023` logra **100 % Recall** detectando `[placeholders]`, `[^cN]` y comentarios OOXML residuales en `'V'` (`G-04`).
- [ ] SoA (`78`/`60`/`47`) y checklists de auditoría se generan dinámicamente según `core_organizationprofile.pims_role_profile`.
- [ ] Skills `pims-soa-risk-auditor` y `pims-internal-audit-companion` publicadas y operativas en `apps/audicode/skills/`.
