# Fase 4: Nivel 3, Cierre PDCA, Expediente UNSA 39/39 y Validación E2E

**Plan Padre:** [`06_plan_integracion_plantillas_iso27701_pims_audicode.md`](../06_plan_integracion_plantillas_iso27701_pims_audicode.md)  
**Dependencias:** [`fase_3_riesgos_soa_brechas_kpis_y_auditoria.md`](fase_3_riesgos_soa_brechas_kpis_y_auditoria.md)  
**Alcance (12 Plantillas Tier 3):** `#01–#04`, `#10–#13` y variantes de rol + Mapa 15 pasos  
**Hard Gates Asociados:** **`G-01` a `G-07` (Cierre Total)**

---

## 1. Objetivo

Completar el ciclo PDCA (Plan-Do-Check-Act) de ISO/IEC 27701:2025 con las 12 plantillas de soporte, capacitación, revisión por la dirección y medidas correctivas, generar los 30 borradores restantes del expediente UNSA respetando el principio de cero simulación de cumplimiento, y ejecutar la validación automatizada End-to-End sobre ambos puertos (`:8000` y `:7000`).

---

## 2. Entregables Técnicos Exactos

1. **Mapa Visual de Implementación (15 Pasos `#02`) y Cierre PDCA (`#10–#13`):**
   - Widget interactivo `#02` (*Hoja de Ruta ISO 27701:2025*) en Dashboard de GESTITEL (`:8000`) y AudiCode (`:7000`) reflejando estado real por paso desde `core_templateinstance`.
   - Flujo `#10` Plan de Capacitación (`7.2`) vinculado a `core_training*`.
   - Compilador automático de `#11` Minutas de Revisión por la Dirección (`9.3.2 a–e`) alimentado por KPIs de `#38` y hallazgos `ce_findings` / `core_auditfinding`.
   - Flujo completo `#12` Procedimiento + `#13` Formulario de Medidas Correctivas (`10.2`) disparado automáticamente ante hallazgos `BLOQUEADO` o brechas `R-026`.

2. **Skill Orquestadora `pims-template-architect`:**
   - Publicar `apps/audicode/skills/pims-template-architect/` (completando 17 skills) para orquestar selección de paquete por rol `4.1`, instanciación masiva desde `core_organizationprofile` y control documental `7.5` (`R-023`).

3. **Expediente UNSA 39/39 en Borrador/Revisión (`'B'`/`'R'`):**
   - Instanciar las **30 plantillas restantes** para la UNSA en estado `'B'` o `'R'` (nunca `'V'` automático), manteniendo explícitas las brechas institucionales reales (`[Pendiente de designación formal por Resolución Rectoral]` para ODP en ROF `RCU 0306-2022`, adecuación FUT, firma de DPAs) y banner `"BORRADOR NO APROBADO"`.

4. **Suite Automatizada `pytest` + Playwright E2E:**
   - Validar los 3 flujos E2E: (A) Alta de tratamiento biométrico `TUPA N.º 24` + EIPD `#29` + ROPA `#28` + Aviso `#30`, (B) Auditoría forense de FUT/INFOUNSA y remediación `vNext`, (C) Auditoría interna `#26` → NC `#13` → KPIs `#38` → Minutas `#11`.
   - Ejecutar batería completa de los **7 Hard Gates (`G-01`–`G-07`)**.

---

## 3. Definition of Done (DoD — Fase 4 y Cierre del Proyecto)

- [ ] Widget de 15 pasos (`#02`) y flujos `#10`, `#11`, `#12–#13` operativos en GESTITEL (`:8000`) y AudiCode (`:7000`).
- [ ] Skill `pims-template-architect` publicada y probada (17/17 skills activas).
- [ ] Expediente UNSA completo en `core_templateinstance` (`9` en `'R'` + `30` en `'B'`/`'R'`, `0` aprobaciones ficticias en `'V'`).
- [ ] Suite Playwright E2E sobre `:8000` y `:7000` + PostgreSQL `:5433` pasa al **100 %** verificando Deep Links y roundtrip bilateral (`G-07`).
- [ ] **Todos los Hard Gates `G-01` a `G-07` en estado PASS** en una única corrida limpia de CI/verificación.
