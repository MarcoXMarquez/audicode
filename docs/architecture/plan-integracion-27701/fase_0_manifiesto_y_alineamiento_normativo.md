# Fase 0: Manifiesto Canónico (39/39), Alineamiento Normativo y Contenedores

**Plan Padre:** [`06_plan_integracion_plantillas_iso27701_pims_audicode.md`](../06_plan_integracion_plantillas_iso27701_pims_audicode.md)  
**Dependencias:** Ninguna (fase bloqueante para Fases 1–4)  
**Hard Gate Asociado:** **`G-01`** (39/39 plantillas registradas con SHA-256 válido)

---

## 1. Objetivo

Establecer la única fuente de verdad (*Single Source of Truth*) tanto para el catálogo estructural de las **39 plantillas ISO/IEC 27701:2025** como para el catálogo canónico de **18 reglas deterministas (`R-001`–`R-018`)**, eliminando desfases entre código Python, JavaScript, documentación y dataset sintético antes de escribir infraestructura.

---

## 2. Entregables Técnicos Exactos

1. **Manifiesto Declarativo `docs/templates/iso-27701-2025/template_manifest.json`:**
   - Registrar los **39 ítems (`TPL-27701-01` .. `TPL-27701-39`)** con: `id`, `template_code`, `slug`, `title`, `tier` (`T1`/`T2`/`T3`), `pims_role` (`A`/`C`/`P`), `is_mandatory_iso`, `file_format` (`docx`/`xlsx`), `gestitel_module`, `iso_clauses`, `annex_a_controls`, `law_29733_refs`, `source_office_path`, `source_md_path`, `master_sha256` (calculado sobre los binarios homologados `iso-27001-2013`), `placeholder_schema` y `rubric_id`.
   - Para los **33 `.docx`**, incluir `docx_spec`: `has_title_pg`, `meta_table_headerless: true`, `history_rows_preallocated: 8`, `has_native_ooxml_comments: true`.
   - Para los **6 `.xlsx`**, incluir `excel_spec`:
     - `#15`, `#28`, `#32`, `#33`, `#38`: `header_row: 3`, `first_data_row: 4`.
     - `#16`: `header_row: 4`, `first_data_row: 5`.
     - `protected_formula_sheets` y `has_native_ooxml_comments: true`.
   - Diferenciar explícitamente los 4 `.xlsx` transaccionales de GESTITEL como `kind = "transactional_io"`.

2. **Tabla Canónica Unificada de Reglas (`apps/audicode/src/audicode/features/consent_engine/rules_catalog.py`):**
   - Reconciliar la numeración `R-001`–`R-018` entre:
     - `apps/audicode/src/audicode/features/consent_engine/rules.py`
     - `apps/audicode/src/audicode/features/consent_engine/deterministic_handlers.py` (`RULES_PIMS_CATALOG`)
     - `apps/audicode/web/js/features/consent/state.js` y `modals.js`
     - `docs/architecture/05_arquitectura_y_blueprint_agente_consentimiento.md`
     - `docs/pims-unsa/dataset_sintetico_unsa_consentimientos.json` (22 registros)
   - Actualizar **todas** las citas normativas obsoletas: `ISO 27701 §7.2.x` → `ISO/IEC 27701:2025 A.1.x / A.2.x / A.3.x`, y `D.S. N.° 003-2013-JUS` → `D.S. N.° 016-2024-JUS`.

3. **Configuración de Despliegue y Rutas (`docker-compose.yml` + `settings.py`):**
   - Montar `./docs/templates/iso-27701-2025:/app/templates/iso-27701-2025:ro` en los servicios `gestitel` y `audicode`.
   - Exponer la variable de entorno `PIMS_TEMPLATES_ROOT` con fallback local relativo al monorepo para ejecución sin Docker.

---

## 3. Verificación Automatizada de Fase

- Ejecutar `pytest` de validación del manifiesto: verificar que cada uno de los 39 `source_office_path` y `source_md_path` existe en disco, su `master_sha256` coincide byte a byte y no hay `slug` ni `template_code` duplicados.
- Ejecutar `pytest` de consistencia de `rules_catalog.py` contra los 22 casos de `dataset_sintetico_unsa_consentimientos.json`: **18/18** reglas disparan exactamente el `expected_rule_triggered` canónico y los 4 casos `CONFORME` devuelven `NONE`.

---

## 4. Definition of Done (DoD — Fase 0)

- [ ] `docs/templates/iso-27701-2025/template_manifest.json` generado, validado contra JSON Schema y con los **39/39** SHA-256 reales de las plantillas homologadas (`G-01` en verde).
- [ ] `excel_spec` del manifiesto refleja exactamente `header_row: 3 / first_data_row: 4` (`#15, #28, #32, #33, #38`) y `header_row: 4 / first_data_row: 5` (`#16`).
- [ ] `rules_catalog.py` creado e importado por `rules.py` y `deterministic_handlers.py` sin numeraciones divergentes ni referencias al derogado `D.S. 003-2013-JUS` o `§7.2.x` (2019).
- [ ] `state.js` / `modals.js` de AudiCode alineados con `rules_catalog.py`.
- [ ] `PIMS_TEMPLATES_ROOT` configurado en `docker-compose.yml` (volumen `:ro`) y en `settings.py` de GESTITEL y AudiCode.
- [ ] Suite `pytest` de Fase 0 ejecutada tras el último cambio con **0 fallos** y **0 omisiones**.
