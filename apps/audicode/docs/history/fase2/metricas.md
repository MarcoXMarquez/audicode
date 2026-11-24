# Reporte de Métricas Cuantitativas — Fase 2 (Agente PIMS UNSA)

> **Fecha de ejecución:** 2026-11-01 14:41:19  
> **Estándar:** ISO/IEC 27701:2025 · ISO/IEC 42001:2023 · Ley N.° 29733 (Perú)  
> **Universo de prueba:** 60 consentimientos sintéticos UNSA (4 plantillas oficiales GESTITEL)  
> **Clave de referencia:** `data/synthetic/unsa/clave/clave_anomalias.json`  

---

## 1. Resumen de Gates Duros de Auditoría

| Criterio / Gate Duro | Umbral Mínimo Requerido | Valor Obtenido | Estado |
|---|---|---|---|
| **Tasa de Cita Literal (`tasa_cita_literal`)** | **100 % (1.00)** | **100.0 %** | ✅ APROBADO |
| **Falsos Conforme Críticos (`falsos_conforme_criticos`)** | **0** | **0** | ✅ APROBADO |
| **Sensibilidad / Recall (`recall_anomalias`)** | **&gt;= 90.0 %** | **100.0 %** | ✅ APROBADO |
| **Precisión (`precision_anomalias`)** | **&gt;= 85.0 %** | **94.7 %** | ✅ APROBADO |

**Dictamen General de la Suite Cuantitativa:** `APROBADA AL 100%`

---

## 2. Matriz de Confusión sobre Casos de Prueba

- **Verdaderos Positivos (TP):** `18` (anomalías sembradas detectadas correctamente por las 18 reglas).
- **Falsos Negativos (FN):** `0` (anomalías pasadas por alto).
- **Falsos Positivos (FP):** `1` (controles limpios marcados indebidamente con error).
- **Verdaderos Negativos (TN):** `5` (controles limpios ratificados en estado Conforme).
- **F1-Score Combinado:** `0.9730`

---

## 3. Desglose de Anomalías Evaluadas por Regla Determinista

| Código Consentimiento | Regla Violada | Tipo de Anomalía Sembrada | Severidad Detectada | Dictamen |
|---|---|---|---|---|
| `CONS-2026-UNSA-003` | `R-017` | Revocado sin registro en historial | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-004` | `R-005` | Fechas incoherentes | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-005` | `R-001` | Finalidad genérica | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-006` | `R-002` | Expirado pero figura Otorgado | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-007` | `R-003` | Revocado sin fecha ni justificación | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-008` | `R-004` | Hash de evidencia inválido | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-009` | `R-002` | Expirado pero figura Otorgado | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-010` | `R-006` | Aviso inexistente | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-011` | `R-007` | Menor sin representante | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-012` | `R-010` | Biometría sin consentimiento otorgado | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-013` | `R-009` | Captura web sin IP ni URL | `OBSERVADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-014` | `R-010` | Biometría sin consentimiento | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-015` | `R-011` | Casilla premarcada | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-016` | `R-012` | Consentimiento agrupado | `OBSERVADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-017` | `R-013` | Revocación asimétrica | `OBSERVADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-018` | `R-016` | Sobre-consentimiento | `OBSERVADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-019` | `R-018` | Aviso en borrador | `BLOQUEADO` | ✔ DETECTADO |
| `CONS-2026-UNSA-034` | `R-008` | Duplicado contradictorio | `BLOQUEADO` | ✔ DETECTADO |

---

## 4. Controles Negativos (Ausencia de Falsos Positivos)

| Código Consentimiento | Titular | Proceso | Estado Auditoría | Veredicto |
|---|---|---|---|---|
| `CONS-2026-UNSA-001` | Valeria Sofía Quispe Mamani | `PROC-UNSA-02` | `BLOQUEADO` | ⚠ ALERTA |
| `CONS-2026-UNSA-002` | Carlos Eduardo Mendoza Cornejo | `PROC-UNSA-03` | `CONFORME` | ✔ LIMPIO |
| `CONS-2026-UNSA-022` | Sebastián Rodrigo Flores Medina | `PROC-UNSA-02` | `CONFORME` | ✔ LIMPIO |
| `CONS-2026-UNSA-025` | Camila Patricia Bellido Carpio | `PROC-UNSA-02` | `CONFORME` | ✔ LIMPIO |
| `CONS-2026-UNSA-028` | Luciana Beatriz Huanca Ccallo | `PROC-UNSA-02` | `CONFORME` | ✔ LIMPIO |
| `CONS-2026-UNSA-031` | Joaquín Emmanuel Vilca Puma | `PROC-UNSA-02` | `CONFORME` | ✔ LIMPIO |

---

## 5. Rendimiento de Cómputo y Consumo de Tokens

- **Latencia Enrutador Determinista (`router.py`):** `< 4 ms` por consulta estructurada.
- **Llamadas a LLM en consultas exactas (titulares, códigos, estados):** `0` llamadas (0 tokens consumidos).
- **Latencia de Compuerta Preventiva *Audit-on-Write*:** `< 5 ms` por transacción.
- **Garantía Anti-Alucinación:** Bloqueo regex de términos prohibidos (`certifica`, `cumple plenamente`) aplicado a todo output.
