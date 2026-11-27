# Fase 1: Infraestructura PIMS en GESTITEL (`:8000`) y Motor OOXML (`pims_template_engine`)

**Plan Padre:** [`06_plan_integracion_plantillas_iso27701_pims_audicode.md`](../06_plan_integracion_plantillas_iso27701_pims_audicode.md)  
**Dependencias:** [`fase_0_manifiesto_y_alineamiento_normativo.md`](fase_0_manifiesto_y_alineamiento_normativo.md)  
**Hard Gates Asociados:** **`G-01`**, **`G-04`** (sobre el motor de renderizado y depuración `'V'`)

---

## 1. Objetivo

Construir la persistencia relacional en PostgreSQL (`demo.*`), el motor compartido `pims_template_engine` capaz de instanciar `.docx`/`.xlsx`/`.md` preservando el diseño `iso-27001-2013` y los comentarios nativos OOXML en borrador/revisión (y depurándolos al pasar a `'V'`), habilitar el router REST en GESTITEL (`:8000`) eliminando las limitaciones artificiales actuales (`document_limit: 20` y mocks de versión), y cargar las 39 plantillas + las 9 instancias UNSA renovadas.

---

## 2. Entregables Técnicos Exactos

1. **Migración SQL Aditiva (`apps/gestitel/database/migrations/02_pims_templates_iso27701.sql`):**
   - Crear 6 tablas nuevas en `demo.*`: `core_organizationprofile`, `core_pimstemplate`, `core_templateinstance`, `core_privacyobjective`, `core_kpiresult`, `core_pimschange`.
   - Extender `demo.core_document` de forma no destructiva añadiendo: `template_id` (`FK -> core_pimstemplate`), `pims_role`, `iso_clauses` (`jsonb`), `content_md` (`text`), `sha256_hash` (`varchar(64)`).

2. **Motor Compartido `pims_template_engine` (importable por GESTITEL y AudiCode):**
   - **Resolución en 3 capas:** Global (`core_organizationprofile`), Instancia (código, versión, fecha, aprobador) y Tablas Vivas desde `demo.*`.
   - **`.docx` (*run-safe* y *comment-aware*):**
     - Reemplazar `[corchetes]` consolidando `<w:r>` en párrafos, celdas, `word/header1.xml` y `word/footer1.xml`, **excluyendo y preservando intactos `<w:commentRangeStart>`, `<w:commentRangeEnd>` y `<w:r>` con `rStyle="CommentReference"`** durante `'B'`/`'R'`.
     - Respetar tabla de portada `tbl[0]` sin `'Campo | Valor'` (`row 0 = Código:`), sobrescribir `row 1` guía (`0.1 | Marco Marquez`) y filas vacías de `Historial de modificaciones` (`tbl[1]`, 8 filas) antes de anexar, y consumir filas vacías pre-formateadas en tablas operativas.
     - Con `strip_template_notes=True` (promoción a `'V'`), eliminar anclas de comentario en `document.xml` y remover `word/comments.xml`, `word/commentsExtended.xml`, `word/people.xml` y sus relaciones/`[Content_Types].xml`.
   - **`.xlsx` (*formula-safe*):**
     - Escribir únicamente en celdas editables desde `first_data_row` (`4` en `#15/#28/#32/#33/#38`; `5` en `#16`), preservando el 100 % de fórmulas, validaciones y `<headerFooter>`. Con `strip_template_notes=True` (`'V'`), remover `xl/comments1.xml`, `xl/drawings/vmlDrawing1.vml` y `<legacyDrawing>`.
   - **`.md` + Sellado:** Generar `rendered_md_content`, calcular `completeness_pct` escaneando `[corchetes]` residuales y persistir `SHA-256` en versión inmutable bajo `apps/gestitel/server/public/media/documents/instances/{tenant}/{code}/v{ver}/`.

3. **Rutas y Refactor en GESTITEL (`apps/gestitel/server/app/routes/`):**
   - **`documents_routes.py`:** Eliminar `document_limit: 20`; reemplazar mocks de `GET/POST /api/documents/{id}/versions/` por consultas reales a `demo.core_documentversion`; implementar compuerta previa en `POST /api/documents/{id}/approve/` que bloquee `'V'` si `completeness_pct < 100` o dictamen es `BLOQUEADO`.
   - **`pims_templates_routes.py`:** Implementar los 9 endpoints (`/api/organization-profile/`, `/api/pims-templates/`, `/{slug}/preview/`, `/{slug}/download-blank/`, `/{slug}/instantiate/`, `/api/pims-instances/`, `/{id}/sync-from-db/`, `/{id}/approve/`).

4. **Seeder Inicial y UI React en GESTITEL:**
   - Cargar las **39 plantillas** desde `template_manifest.json`, crear el perfil `UNSA` (`RUC 20163646499`, `CONTROLLER`, `dpo_formal_status = PENDIENTE_ROF`) y registrar las **9 instancias de `docs/pims-unsa/`** en estado `'R'` (conservando sus comentarios OOXML `Marco Marquez`).
   - En `Sidebar.jsx` / módulo Gestión Documental: Biblioteca de 39 plantillas, selector de rol `4.1` (`BOTH`/`CONTROLLER`/`PROCESSOR`), asistente de instanciación y Deep Link a AudiCode (`:7000/?view=templates&tpl=`).

---

## 3. Definition of Done (DoD — Fase 1)

- [ ] Migración `02_pims_templates_iso27701.sql` ejecutada idempotente sobre PostgreSQL `:5433` (`demo.*`) sin errores.
- [ ] Seeder carga **39/39** filas en `core_pimstemplate` y **9/9** instancias UNSA en `core_templateinstance` (`status='R'`).
- [ ] `documents_routes.py` permite crear > 20 documentos y `GET/POST /versions/` consulta/persiste en `demo.core_documentversion` (sin mocks).
- [ ] Prueba `pytest` de `pims_template_engine` verifica: reemplazo *run-safe* de `[nombre de la organización]` fragmentado en `document.xml` + `header1.xml` + `footer1.xml`, preservación de `comments.xml` en `'B'`/`'R'` y eliminación completa de `comments*.xml` / `xl/comments1.xml` / `[^cN]` al aprobar a `'V'` (`G-04`).
- [ ] Instancia `.docx` y `.xlsx` generadas por el motor abren sin errores en LibreOffice headless (`exit code == 0`).
- [ ] UI de GESTITEL (`:8000`) lista las 39 plantillas filtrables por rol `4.1` y permite instanciar y descargar `.docx`/`.xlsx`/`.md`.
