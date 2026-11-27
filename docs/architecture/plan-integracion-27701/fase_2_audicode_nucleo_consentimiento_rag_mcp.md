# Fase 2: AudiCode (`:7000`) — Núcleo de Consentimiento (Tier 1), RAG Aislado y MCP

**Plan Padre:** [`06_plan_integracion_plantillas_iso27701_pims_audicode.md`](../06_plan_integracion_plantillas_iso27701_pims_audicode.md)  
**Dependencias:** [`fase_1_infraestructura_gestitel_y_motor_plantillas.md`](fase_1_infraestructura_gestitel_y_motor_plantillas.md)  
**Alcance (10 Plantillas Tier 1):** `#09`, `#18/#19`, `#28`, `#29`, `#30`, `#31`, `#32`, `#33`, `#34`, `#35`  
**Hard Gates Asociados:** **`G-02`**, **`G-05`**, **`G-06`**

---

## 1. Objetivo

Convertir las 10 plantillas críticas del Agente de Consentimiento en rúbricas deterministas, fuentes de remediación sin alucinaciones y herramientas MCP/UI operativas en AudiCode (`:7000`), garantizando aislamiento estricto del RAG forense y cerrando las 3 plantillas Tier 1 faltantes para la UNSA (`#29`, `#33`, `#35`).

---

## 2. Entregables Técnicos Exactos

1. **Auditor Forense Multi-Plantilla (`apps/audicode/src/audicode/features/consent_engine/document_auditor.py` v2):**
   - Evolucionar de 2 a 8+ rúbricas declarativas derivadas de `template_manifest.json` (`< 10 ms`, `0 tokens`):
     - `privacy_notice` (`#30`): **13 elementos `B.1.3.3`** + **6 incisos Art. 18 Ley 29733** + detección negativa de cláusulas ilícitas (*"manera indefinida"*, *"cualquier finalidad conexa"*, *"pago de contraprestación"*, *opt-out* unilateral, `D.S. 003-2013-JUS`, menores 14–18 sin tutor).
     - `processor_dpa` (`#34`): **10 cláusulas obligatorias Tabla A.2** (añadiendo `A.2.2.4` marketing, `A.2.2.5` instrucciones infractoras, `A.2.4.2` purga temporales, `A.2.5.9` cambios de subencargados).
     - `privacy_policy` (`#09`), `eipd_dpia` (`#29`), `arco_dsar` (`#31` plazos `20d/10d`), `soa_pims` (`#18/#19`).

2. **Remediación Determinista + LLM Verificado (`deterministic_handlers.py` + `verifier.py`):**
   - Reemplazar diccionarios hardcodeados (`MODEL_CLAUSES_ART18`, `MODEL_CLAUSES_DPA`) por carga viva desde `#30`, `#34`, `#31` y `core_organizationprofile`.
   - Carril narrativo LLM (`Ollama qwen2.5-coder:7b` / fallback `Gemini` con seudonimización previa de PII) usando notas guía `[^cN]` del `.md` como instrucciones y obligando `[PENDIENTE DE CONFIRMACIÓN: ...]` ante falta de evidencia, validado por `verifier.py` + `SK-C06`.

3. **RAG Forense con 3 Namespaces Aislados (`sqlite_backend.py`, `rag_manager.py`, `verifier.py`):**
   - Extender `ce_doc_fragments` / `ce_doc_fragments_fts` y ChromaDB con `rag_namespace`:
     - `ns:normativa_plantillas` (39 `.md` maestros — prohibido como evidencia de cumplimiento).
     - `ns:evidencia_institucional` (`docs/unsa-transparency/md/` + instancias en `status = 'V'` — única fuente válida de cita literal).
     - `ns:instancias_borrador` (instancias `'B'`/`'R'` y `docs/pims-unsa/md/` — citables solo como `"BORRADOR NO APROBADO"`).

4. **MCP Server, API REST, Skills y Workbench UI (`:7000`):**
   - Añadir **6 tools MCP** en `consent_pims_server.py` (total 13): `pims_template_catalog`, `pims_template_instantiate`, `pims_template_audit`, `pims_template_remediate`, `pims_excel_sync`, `pims_readiness_matrix` (encabezada por descargo `SK-C06`).
   - Añadir 6 endpoints `/api/ce/pims-templates/*` en `consent_agent_routes.py`.
   - Vincular las **14 skills existentes** en `apps/audicode/skills/` a sus plantillas `#01–#39`.
   - En `apps/audicode/web/js/features/consent/`: nueva vista `templates` ("Plantillas ISO 27701:2025 (39)"), selector de rúbricas ampliado en `views/documents.js` (con panel de `[placeholders]` y botón *"Guardar versión subsanada en GESTITEL"*), autodetección 39 plantillas en `views/auditor.js` y chips contextuales en `consent_app.js`.

5. **Instancias UNSA Faltantes del Tier 1:**
   - Generar borradores `'B'` en GESTITEL/UNSA para `#29` (EIPD Comedor Biométrico `TUPA N.º 24`), `#33` (ROPA Processor para servicios `05.03 OTI`/`06.09 DPBS`) y `#35` (Asistencia a Clientes Processor).

---

## 3. Definition of Done (DoD — Fase 2)

- [ ] `document_auditor.py` v2 supera fixtures forenses UNSA (FUT 2020, Política 2021, INFOUNSA, DPA incompleto) con **0 falsos conformes críticos** (`G-06`).
- [ ] Benchmark determinista sobre el dataset UNSA ejecuta en **< 5 ms** por registro con **0 tokens** (`G-02`).
- [ ] Pruebas trampa en `verifier.py` + `SK-C06` confirman **100 % tasa de cita literal** y **0 % citas de `ns:normativa_plantillas` presentadas como evidencia vigente** (`G-05`).
- [ ] Las 13 tools MCP de `consent_pims_server.py` responden correctamente en pruebas de integración y los 6 endpoints `/api/ce/pims-templates/*` devuelven `200 OK`.
- [ ] Vista `templates` en `:7000` renderiza los 39 `.md` maestros, ejecuta auditoría side-by-side en `documents.js` y dispara creación de borrador `vNext` en GESTITEL (`:8000`).
- [ ] Borradores UNSA `#29` (`TUPA N.º 24`), `#33` y `#35` creados en `core_templateinstance` con `status='B'`.
