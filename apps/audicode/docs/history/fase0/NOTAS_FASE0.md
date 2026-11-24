# NOTAS DE RECONOCIMIENTO Y RESOLUCIÓN DE BRECHAS (FASE 0)
## Ecosistema AudiCode (:7000) / GESTITEL (:8000) - Agente de Consentimiento PIMS

Fecha de ejecución: 2026-11-03 21:00 (Local Time)
Responsable: Gemini Flash (Ejecutor del Plan Maestro)

---

### 1. Mapeo y Verificación de Endpoints Reales de la API (/api/ce/*)

#### 1.1 `GET /api/ce/health`
- **Estado:** 200 OK.
- **Respuesta real:**
```json
{
  "status": "healthy",
  "mode": "consent",
  "consents_count": 76,
  "documents_count": 9,
  "processes_count": 6,
  "llm_provider": "ollama",
  "timestamp": "2026-11-03T20:54:54.590383"
}
```

#### 1.2 `GET /api/ce/consents`
- **Estado:** 200 OK.
- **Estructura real:** `{"total": 76, "consents": [...]}`
- **Muestra de registro (extracto real):**
```json
{
  "consent_code": "CONS-2026-UNSA-001",
  "data_subject_id": "DNI-72849102",
  "data_subject_name": "Valeria Sofía Quispe Mamani",
  "purpose": "Tratamiento de datos personales y biométricos para el acceso al Comedor Universitario y control nutricional 2026-B.",
  "purpose_category": "Bienestar Universitario",
  "legal_basis": "Consentimiento Explícito (ISO 27701 7.2.2)",
  "privacy_notice_version": "POL-UNSA-BIEN-v2.0",
  "status": "N",
  "evidence_hash": "a4f8d2b9931ef893a7d413b0c476541f6e2978a3c8e5461bd89201f89345c091",
  "observations": "Restablecido desde GESTITEL UI | [AUDIT:BLOQUEADO:1F]"
}
```

#### 1.3 `GET /api/ce/findings`
- **Estado:** 200 OK.
- **Estructura real:** `{"total_consents_evaluated": 76, "summary": "...", "total_findings": 49, "findings": [...]}`
- **Muestra de hallazgo (extracto real):**
```json
{
  "consent_code": "CONS-2026-UNSA-001",
  "data_subject_name": "Valeria Sofía Quispe Mamani",
  "rule_id": "R-010",
  "severity": "ERROR",
  "message": "Tratamiento de datos sensibles/biométricos en curso sin consentimiento Otorgado vigente.",
  "details": { "es_biometrico": true, "status": "N" }
}
```

#### 1.4 `GET /api/ce/documents`
- **Estado:** 200 OK. Total 9 documentos disponibles, **todos con `content_md` completo**.
- **Muestra de documento (extracto real):**
```json
{
  "code": "AVISO-EMPLEO-v1.3",
  "current_version": "v1.3",
  "name": "Aviso de Privacidad de la Bolsa de Trabajo e Inserción Laboral Universitaria",
  "category": "AVISO",
  "status": "A",
  "content_md": "# AVISO-EMPLEO-v1.3\n## Aviso de Privacidad - Bolsa de Trabajo Universitaria UNSA\n..."
}
```

#### 1.5 `GET /api/ce/processes/determination`
- **Estado:** 400 Bad Request si no se pasa `process_code`.
- **Decisión:** Habilitar que cuando `process_code` sea nulo, devuelva el listado de los 6 macroprocesos de la UNSA con su determinación SÍ/NO, base legal y artículo de la Ley 29733.

---

### 2. Resolución Explícita de las Brechas Técnicas (B-1 a B-5)

| Id | Brecha Identificada en el Plan | Diagnóstico y Verificación de Datos Reales | Decisión y Acción de Implementación |
| :--- | :--- | :--- | :--- |
| **B-1** | `elapsed_ms` de la compuerta Audit-on-Write en `summary`. | `audit_gate.py` mide el tiempo exacto `(time.perf_counter() - t0) * 1000` y lo formatea en el historial (ej. `[4.67 ms]`). La tabla SQLite `ce_consent_history` tiene 921 registros reales con este dato. | Se añade el campo `elapsed_ms: float` al esquema `AuditVerdict` para retorno tipado en FastAPI y se parsea en el frontend para telemetría real (promedios < 5 ms reales). |
| **B-2** | `GET /findings` no incluye campo `process` directo en cada hallazgo. | Cada hallazgo tiene `consent_code`. El frontend o el backend puede cruzar `consent_code` con la lista de consentimientos (donde `purpose_category` mapea directamente al proceso). | En el frontend, se genera un mapa `consentMap[code] -> process` para clasificar y agregar los hallazgos en la matriz 18 reglas × 6 procesos con precisión matemática. |
| **B-3** | Inexistencia de endpoint agregado de KPIs. | El backend cuenta con 76 consentimientos en memoria/SQLite. | Se implementa `GET /api/ce/summary` en `consent_agent_routes.py` que calcula agregados en tiempo real (score de cumplimiento, distribución de estados, bloqueos, hallazgos por severidad) evitando cálculos pesados en cliente. |
| **B-4** | Inexistencia de endpoint de historial reciente global. | `ce_consent_history` (SQLite) y `demo.core_consenthistory` (PostgreSQL) contienen cientos de eventos reales con timestamp, actor, acción y dictamen. | Se implementa `GET /api/ce/history/recent` con parámetro `limit=15` que lee los últimos eventos reales de auditoría. |
| **B-5** | Disponibilidad de texto completo de documentos para el visor comparativo. | **Verificado:** Los 9 documentos (avisos y DPAs) tienen el texto markdown oficial precargado en el campo `content_md`. | El Visor Comparativo (Vista 3) renderizará el texto real de `content_md` en la columna izquierda y la lista de chequeo de 6 elementos / 8 cláusulas en la columna derecha. Brecha cerrada al 100%. |

---

### 3. Conclusión de Fase 0
Se cuenta con datos reales para las 18 reglas determinísticas, los 6 procesos, los 9 documentos normativos y los 76 consentimientos. Procedemos con la **Fase 1 (Navegación y estructura)** y la habilitación de los endpoints de lectura en `consent_agent_routes.py`.
