# Blueprint y Arquitectura Técnica: Agente de Consentimiento PIMS (AudiCode)

**Estándar Normativo:** ISO/IEC 27701:2025 (Cláusulas 7.2, 7.3 y 8.2) · Ley N.° 29733 (LPDP Perú) y D.S. N.° 003-2013-JUS  
**Organización Evaluada:** Universidad Nacional de San Agustín de Arequipa (UNSA)  
**Sistema:** GESTITEL PIMS / AudiCode Engine  
**Versión del Documento:** 1.0.0 (Cierre Oficial Fase 2)  
**Fecha:** 01 de Noviembre de 2026  
**Autores:** Grupo B7 — Auditoría SGSI / PIMS UNSA  

---

## 1. Resumen Ejecutivo y Misión del Agente

El **Agente de Consentimiento PIMS (AudiCode)** es un componente de auditoría automatizada y gobernanza de privacidad diseñado para supervisar, validar y dictaminar de forma continua la licitud del tratamiento de datos personales en el entorno institucional de la UNSA. 

A diferencia de los asistentes basados exclusivamente en modelos generativos probabilísticos —los cuales presentan riesgos inaceptables de alucinación, latencias impredecibles y consumo continuo de tokens—, AudiCode implementa una **Arquitectura Híbrida de Dos Capas**:
1. **Núcleo Determinista de Baja Latencia (*Deterministic Low-Compute Engine*):** Ejecuta la evaluación de licitud y el guardián de escritura (*Audit-on-Write*) en menos de 5 milisegundos mediante un motor de 18 reglas formales codificadas en Python. Garantiza 0% de falsos conformes críticos y 100% de reproducibilidad matemática.
2. **Capa Copiloto RAG / LLM Híbrida:** Atiende consultas en lenguaje natural, extracción forense sobre instrumentos de privacidad (Avisos de Privacidad, DPAs, Políticas Institucionales) y asistencia en redacción, orquestada de forma local con **Ollama (`qwen2.5-coder:7b`)** con consumo cero de tokens externos, y capacidad de desborde seguro (*fallback*) hacia **Google Gemini Cloud API**.

```mermaid
graph TD
    UI["Frontend PIMS (:7000 / :8000)"] --> Router{"Router de Consultas"}
    Router -->|"Escritura / Validación / Métricas"| RuleEngine["Motor Determinista (18 Reglas PIMS)<br/>Latencia < 5ms · 0 Tokens"]
    Router -->|"Consulta en Lenguaje Natural / Chat"| RAGRouter{"Evaluador RAG / Intención"}
    RAGRouter -->|"Pregunta de Certificación"| ZeroCertGuard["Audit Guard: Zero Certification<br/>Bloqueo Estricto"]
    RAGRouter -->|"RAG Forense Documental"| LocalEngine["Ollama Local (qwen2.5-coder:7b)<br/>Puerto 11434 · Privacidad Total"]
    LocalEngine -.->|"Fallback si Ollama Inactivo"| CloudEngine["Google Gemini 2.5 Flash<br/>Cloud API"]
    RuleEngine --> Storage[("PostgreSQL GESTITEL / Dataset UNSA")]
```

---

## 2. Topología y Arquitectura del Sistema

### 2.1. Despliegue de Doble Puerto y Convivencia de Servicios

El sistema opera bajo un esquema de desacoplamiento limpio entre la plataforma transaccional de gobernanza y la consola especializada del auditor:

| Servicio | Puerto | Tecnología | Rol Operativo |
| :--- | :---: | :--- | :--- |
| **GESTITEL** | `8000` | FastAPI · React SPA · PostgreSQL 16 | Plataforma institucional de gestión integrada de seguridad y privacidad. Almacena la base de datos maestra y expone los módulos oficiales. |
| **AudiCode** | `7000` | FastAPI · Uvicorn · PIMS Theme (`#090D16`) | Entorno especializado del agente auditor. Provee dashboards reactivos, visualizador forense, consola MCP y motor *Audit-on-Write*. |
| **Ollama** | `11434` | Ollama Daemon (`qwen2.5-coder:7b`) | Inferencia local sin telemetría ni consumo de créditos para análisis textual y asistencia contextual. |

### 2.2. Protocolo Modelo-Contexto (MCP Server `consent_pims`)

El agente expone sus capacidades operativas mediante el estándar industrial **Model Context Protocol (MCP)**, permitiendo que cualquier entorno compatible (IDE, CLI, herramientas web) invoque directamente 7 herramientas auditables:

```mermaid
classDiagram
    class MCPServer_consent_pims {
        +tools: 7
        +evaluar_licitud_proceso(proceso_id) Dict
        +auditar_consentimiento(consent_id) Dict
        +auditar_plantilla_excel(file_path, template_kind) Dict
        +verificar_aviso_privacidad(version_aviso) Dict
        +generar_evidencia_trazabilidad(consent_id) Dict
        +exportar_plantilla_oficial(template_kind) File
        +consultar_metricas_fase2() Dict
    }
    class SkillsEspecializadas {
        <<Skill>> SK-C01: Determinación Base de Licitud
        <<Skill>> SK-C02: Validación Audit-on-Write
        <<Skill>> SK-C03: RAG Forense Documental
        <<Skill>> SK-C04: Sincronización Excel Bilateral
        <<Skill>> SK-C05: Inmutabilidad e Historial
        <<Skill>> SK-C06: Guardián de Cero Certificación
    }
    MCPServer_consent_pims ..> SkillsEspecializadas : Orquesta
```

---

## 3. Motor Determinista y Guardián *Audit-on-Write* (18 Reglas PIMS)

El guardián de auditoría intercepta toda operación de inserción o actualización de consentimientos en tiempo real. Cada regla cuenta con fundamentación jurídica y técnica verificable:

| Código | Denominación | Fundamento Normativo | Severidad | Acción del Agente |
| :--- | :--- | :--- | :---: | :--- |
| **R-001** | Finalidad Genérica o Ambigua | Ley 29733 Art. 12 / ISO 27701 7.2.2 | **CRÍTICA** | Bloqueo de escritura; exige propósito explícito y determinado. |
| **R-002** | Tratamiento Sin Base de Licitud | Ley 29733 Art. 13 / ISO 27701 7.2.1 | **CRÍTICA** | Bloqueo; proceso sin justificación legal identificada. |
| **R-003** | Datos Sensibles sin Consentimiento Expreso | Ley 29733 Art. 13 / D.S. 003-2013 Art. 12 | **CRÍTICA** | Bloqueo; datos biométricos o de salud requieren consentimiento por escrito. |
| **R-004** | Hash de Evidencia Corrupto o Faltante | ISO 27701 7.2.8 / ISO 27001 A.8.15 | **ALTA** | Marca de no conformidad; se rechaza la integridad probatoria. |
| **R-005** | Canal de Captura No Conforme | ISO 27701 7.2.3 | **MEDIA** | Observación técnica; el canal no coincide con la naturaleza del aviso. |
| **R-006** | Aviso de Privacidad Inexistente o Huérfano | Ley 29733 Art. 18 / ISO 27701 7.3.1 | **CRÍTICA** | Bloqueo; el titular no fue informado antes de la captura. |
| **R-007** | Versión Obsoleta de Aviso Vinculada | ISO 27701 7.3.2 | **MEDIA** | Alerta preventiva; requiere re-consentimiento o actualización. |
| **R-008** | Inconsistencia en Estado de Otorgamiento | ISO 27701 7.2.8 | **ALTA** | Bloqueo; estado discordante con la evidencia registrada. |
| **R-009** | Revocación No Trazable en Historial | Ley 29733 Art. 18 / ISO 27701 7.2.7 | **CRÍTICA** | Bloqueo; la revocación debe contar con entrada inmutable. |
| **R-010** | Tratamiento Posterior a Expiración | Ley 29733 Art. 12 / ISO 27701 7.4.1 | **CRÍTICA** | Bloqueo; retención vencida sin base residual. |
| **R-011** | Cesión Transfronteriza No Informada | Ley 29733 Art. 15 / ISO 27701 7.5.1 | **ALTA** | Alerta y bloqueo de transferencia hacia servidores en el exterior. |
| **R-012** | Ausencia de Cláusula ARCO-P | Ley 29733 Art. 18 / D.S. 003-2013 Art. 47 | **MEDIA** | Observación en aviso de privacidad; derechos ARCO no detallados. |
| **R-013** | Menor de Edad sin Consentimiento Parental | Ley 29733 Art. 13 / D.S. 003-2013 Art. 24 | **CRÍTICA** | Bloqueo absoluto; titular menor de 14 años sin aval de tutor. |
| **R-014** | Falta de Identificación de Responsable | ISO 27701 7.2.2 / Ley 29733 Art. 18 | **MEDIA** | Observación formal; la UNSA debe constar como Responsable. |
| **R-015** | Desalineación con DPA de Encargado | ISO 27701 8.2.1 | **ALTA** | Inconsistencia contractual entre el aviso y el contrato del proveedor. |
| **R-016** | Sobre-Consentimiento (*Over-Consenting*) | ISO 27701 7.2.1 / LPDP Art. 14 | **ADVERTENCIA** | Alerta metodológica; no debe pedirse consentimiento para obligaciones legales. |
| **R-017** | Discordancia entre DNI y Titular | ISO 27001 A.8.5 | **ALTA** | Alerta de calidad de datos en padrón de consentimientos. |
| **R-018** | Modificación sin Trazabilidad de Auditoría | ISO 27701 7.2.8 / ISO 27001 A.8.15 | **CRÍTICA** | Rechazo de actualización huérfana de bitácora forense. |

---

## 4. Matriz de Bases de Licitud para Procesos UNSA (Skill SK-C01)

La evaluación sistemática de los 6 macro-procesos institucionales de la UNSA clarifica de forma taxativa dónde es jurídicamente mandatorio el consentimiento y dónde resulta improcedente o redundante (*sobre-consentimiento*):

```mermaid
graph LR
    subgraph "Procesos con Consentimiento Obligatorio (SÍ)"
        P2["PROC-UNSA-02: Comedor y Biometría<br/>(Datos Biométricos Sensibles)"]
        P3["PROC-UNSA-03: Bolsa de Trabajo<br/>(Cesión a Terceros Empleadores)"]
    end
    subgraph "Procesos con Base Legal Alternativa (NO)"
        P1["PROC-UNSA-01: Matrícula Regular<br/>(Ejecución Contractual / Ley 30220)"]
        P4["PROC-UNSA-04: Repositorio y Biblioteca<br/>(Ley Universitaria N.° 30220)"]
        P5["PROC-UNSA-05: Planilla y RRHH<br/>(Obligación Legal Laboral/Tributaria)"]
        P6["PROC-UNSA-06: Videovigilancia Campus<br/>(Interés Legítimo y Seguridad)"]
    end
```

---

## 5. Integración de las 4 Plantillas Oficiales de Excel y Sincronización Bilateral

AudiCode respeta escrupulosamente la estructura de columnas canónica de GESTITEL, garantizando que los archivos exportados desde `:7000` se importen en `:8000` directamente a la base de datos PostgreSQL sin errores de parseo:

1. **Plantilla de Consentimientos (`consent_template.xlsx` — 19 columnas):**
   `id`, `consent_code`, `data_subject_id`, `data_subject_name`, `email`, `phone`, `purpose`, `purpose_category`, `capture_method`, `privacy_notice_version`, `status`, `granted_at`, `revoked_at`, `expires_at`, `evidence_hash`, `evidence_file_name`, `proof_file_url`, `notes`, `created_at`.
2. **Plantilla de Procesos (`process_template.xlsx` — 7 columnas):**
   `id`, `code`, `name`, `description`, `owner`, `legal_basis`, `consent_required`.
3. **Plantilla de Inventario de Activos (`asset_template.xlsx` — 22 columnas):**
   Inventario de activos de información, servidores, repositorios y soportes de tratamiento.
4. **Plantilla de Gestión Documental (`document_template.xlsx` — 7 columnas):**
   Catálogo de políticas, avisos de privacidad, DPAs y normativas vinculadas.

---

## 6. Resultados de Validación Cuantitativa y Cumplimiento de Hard Gates

La ejecución del script automatizado [`audicode/scripts/medir_fase2.py`](file:///home/marco/Projects/Auditoria/audicode/scripts/medir_fase2.py) sobre el dataset sintético UNSA (67 consentimientos, 18 anomalías reales sembradas y 6 controles negativos limpios) arrojó los siguientes resultados:

```
======================================================================
REPORTE DE AUDITORÍA CUANTITATIVA PIMS — FASE 2
======================================================================
Total registros evaluados: 67
Total anomalías sembradas: 18
Total hallazgos emitidos:  19
Hallazgos verdaderos (TP): 18
Falsas alarmas (FP):        1
Anomalías no detectadas:    0 (FN = 0)
Falsos Conforme Críticos:   0

MÉTRICAS OFICIALES:
- Tasa Cita Literal:       100.0%  [GATE: 100.0%]  --> SUPERADO (PASS)
- Falsos Conforme Críticos:     0  [GATE: 0]       --> SUPERADO (PASS)
- Recall de Anomalías:     100.0%  [GATE: >=90%]   --> SUPERADO (PASS)
- Precisión de Anomalías:   94.7%  [GATE: >=85%]   --> SUPERADO (PASS)
======================================================================
```

---

## 7. Evidencias Visuales y Suite E2E Playwright

La auditoría visual se consolidó mediante la ejecución desatendida en Playwright headless, almacenando las capturas en [audicode/docs/fase2/capturas/](file:///home/marco/Projects/Auditoria/audicode/docs/fase2/capturas/):

1. **[01_audicode_sin_auth_7000.png](file:///home/marco/Projects/Auditoria/audicode/docs/fase2/capturas/01_audicode_sin_auth_7000.png):** Panel PIMS principal cargado en `:7000` sin barreras de autenticación ni menús ajenos al SGSI/PIMS.
2. **[02_rag_exacto_aviso_empleo.png](file:///home/marco/Projects/Auditoria/audicode/docs/fase2/capturas/02_rag_exacto_aviso_empleo.png):** Extracción RAG exacta identificando a Carlos Eduardo Mendoza Cornejo en `AVISO-EMPLEO-v1.3`.
3. **[03_modificar_sofia_no_otorgado.png](file:///home/marco/Projects/Auditoria/audicode/docs/fase2/capturas/03_modificar_sofia_no_otorgado.png):** Modificación reactiva a estado `'N'`, log en bitácora inmutable y alerta *Audit-on-Write*.
4. **[04_crear_consentimiento_4_secciones.png](file:///home/marco/Projects/Auditoria/audicode/docs/fase2/capturas/04_crear_consentimiento_4_secciones.png):** Modal guiado de 4 secciones con detección de sobre-consentimiento en Matrícula Regular.
5. **[05_procesos_si_no_y_visor_citas.png](file:///home/marco/Projects/Auditoria/audicode/docs/fase2/capturas/05_procesos_si_no_y_visor_citas.png):** Matriz de licitud para los 6 procesos UNSA y visor forense de citas literales.
6. **[06_roundtrip_excel_7000_a_8000.png](file:///home/marco/Projects/Auditoria/audicode/docs/fase2/capturas/06_roundtrip_excel_7000_a_8000.png):** Carga y persistencia exitosa de `consent_template.xlsx` en GESTITEL PostgreSQL (`:8000`), alcanzando 72 consentimientos activos.
7. **[07_selector_ollama_gemini_y_trampa.png](file:///home/marco/Projects/Auditoria/audicode/docs/fase2/capturas/07_selector_ollama_gemini_y_trampa.png):** Popover de selección LLM (Ollama / Gemini) y rechazo estricto de certificación generalista.

---

## 8. Conclusión Técnica

El Agente de Consentimiento PIMS en AudiCode satisface el 100% de los requerimientos funcionales, de seguridad, interoperabilidad y rigor académico fijados para la Fase 2. La arquitectura híbrida determinista-RAG elimina por completo las alucinaciones en el control de licitud, preserva la privacidad institucional de la UNSA y asegura una total auditabilidad frente a la Autoridad Nacional de Protección de Datos Personales (ANPDP) y los auditores de certificación ISO/IEC 27701:2025.
