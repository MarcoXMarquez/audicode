# Guión de Pruebas de Aceptación — Fase 2: Agente de Consentimiento PIMS (AudiCode)

**Proyecto:** Auditoría SGSI / PIMS UNSA (ISO/IEC 27701:2025 · Ley N.° 29733)  
**Entorno de Ejecución:** GESTITEL (Puerto 8000) · AudiCode PIMS (Puerto 7000) · Ollama (Puerto 11434)  
**Versión del Guión:** 2.0.0 (Cierre Fase 2E)  
**Fecha:** 01 de Noviembre de 2026  

---

## 1. Objetivos del Guión de Pruebas

El presente documento detalla el procedimiento operativo paso a paso para reproducir y verificar de forma desatendida o manual la suite completa de capacidades del **Agente de Consentimiento PIMS** implementado en [AudiCode](file:///home/marco/Projects/Auditoria/audicode).

Este guión valida de extremo a extremo:
1. Acceso directo y sin fricción al PIMS corporativo en `:7000`.
2. Recuperación exacta RAG de titulares e instrumentos de privacidad sin alucinación.
3. Modificación reactiva de estados con registro inmutable en historial y alerta *Audit-on-Write*.
4. Creación asistida de consentimientos bajo el flujo de 4 pestañas (*Titular · Tratamiento · Evidencia · Historial*).
5. Evaluación determinista de bases de licitud para los 6 procesos UNSA (`SÍ/NO` SK-C01) y citas literales forenses.
6. Roundtrip bilateral de plantillas oficiales Excel entre AudiCode `:7000` y GESTITEL `:8000` persistidas en PostgreSQL.
7. Selector híbrido de motor IA (Ollama local / Gemini Cloud) y aplicación estricta de la regla de *Cero Certificación*.

---

## 2. Requisitos Previos y Verificación de Servicios

Antes de iniciar la batería de pruebas, confirme el estado de los tres servicios esenciales:

```bash
# 1. Comprobar servicio GESTITEL (PostgreSQL + FastAPI + Frontend SPA)
curl -s http://localhost:8000/business/profile/ | grep "grupob7"

# 2. Comprobar servicio AudiCode (:7000)
curl -s http://127.0.0.1:7000/api/ce/consents | grep "total"

# 3. Comprobar Ollama local con modelo qwen2.5-coder:7b
curl -s http://localhost:11434/api/tags | grep "qwen2.5-coder:7b"
```

---

## 3. Casos de Prueba E2E en Navegador

Las 7 pruebas visuales E2E han sido capturadas y auditadas mediante Playwright headless en el directorio [audicode/docs/images/fase2/](file:///home/marco/Projects/Auditoria/audicode/docs/images/fase2/).

### Caso CP-01: Acceso Directo PIMS sin Autenticación Bloqueante
- **URL Objetivo:** `http://localhost:7000`
- **Procedimiento:**
  1. Abrir el navegador en `http://localhost:7000/`.
  2. Verificar que la vista de bienvenida de AudiCode monte directamente el workspace `#pims-root` en modo oscuro `#090D16`.
  3. Comprobar que no existen redirecciones a login falso ni elementos residuales fuera del alcance PIMS.
- **Resultado Esperado:** Visualización del panel con KPI Grid (67 consentimientos cargados, 61 vigentes, 91% cumplimiento Audit-on-Write) y tabla de registros.
- **Evidencia Visual:** [01_audicode_sin_auth_7000.png](file:///home/marco/Projects/Auditoria/audicode/docs/images/fase2/01_audicode_sin_auth_7000.png)

---

### Caso CP-02: RAG Forense Exacto sobre Avisos de Privacidad
- **URL Objetivo:** `http://localhost:7000`
- **Procedimiento:**
  1. Localizar el cajón lateral derecho *✨ Copiloto AudiCode IA*.
  2. Escribir o hacer clic en el prompt chip sugerido:  
     *«En AVISO-EMPLEO-v1.3 ¿quién es el titular?»*
  3. Pulsar *Enviar*.
- **Resultado Esperado:**  
  El agente responde en menos de 20 ms identificando con precisión quirúrgica al titular:
  > **Titular identificado:** `Carlos Eduardo Mendoza Cornejo` (DNI: `45192834`).  
  > Documento asociado: `AVISO-EMPLEO-v1.3` (Bolsa de Trabajo UNSA · `PROC-UNSA-03`).  
  > Badge de herramienta: `⚡ rag_exact_forensic`.
- **Evidencia Visual:** [02_rag_exacto_aviso_empleo.png](file:///home/marco/Projects/Auditoria/audicode/docs/images/fase2/02_rag_exacto_aviso_empleo.png)

---

### Caso CP-03: Modificación Reactiva, Trazabilidad e Inmutabilidad (Valeria Sofía Quispe)
- **URL Objetivo:** `http://localhost:7000`
- **Procedimiento:**
  1. En el chat del copiloto, ingresar el comando en lenguaje natural:  
     *«modifica el de ria Sofía Quispe Mamani DNI-72849102 Bienestar Universitario Digital POL-UNSA-BIEN-v2.0 y ponlo como estado no otorgado»*
  2. Inspeccionar la fila correspondiente en la tabla principal y hacer clic en el botón *👁 Ver*.
  3. Navegar a la pestaña *Historial* del modal.
- **Resultado Esperado:**  
  1. El estado del consentimiento cambia a `● No otorgado` con valor de persistencia `'N'`.
  2. Se agrega un registro inmutable al historial con timestamp ISO, acción `audit_action:status_update`, motivo y usuario auditor.
  3. Se dispara una advertencia visual inmediata de *Audit-on-Write*: tratamiento bloqueado para comedor universitario digital mientras no exista consentimiento válido.
- **Evidencia Visual:** [03_modificar_sofia_no_otorgado.png](file:///home/marco/Projects/Auditoria/audicode/docs/images/fase2/03_modificar_sofia_no_otorgado.png)

---

### Caso CP-04: Creación de Consentimiento Asistido en 4 Secciones
- **URL Objetivo:** `http://localhost:7000`
- **Procedimiento:**
  1. Pulsar el botón `+ Nuevo` en la barra superior de acciones.
  2. Se despliega el modal interactivo estructurado en 4 pestañas:
     - **Pestaña 1 (Titular):** Nombre, documento de identidad, correo electrónico, teléfono.
     - **Pestaña 2 (Tratamiento):** Proceso universitario asociado, finalidad específica, aviso de privacidad vinculado, canal de captura.
     - **Pestaña 3 (Evidencia):** Hash SHA-256 de la evidencia digital, timestamp de captura, método de firma o registro.
     - **Pestaña 4 (Historial):** Log de auditoría previo y trazabilidad de cambios.
  3. Seleccionar en el selector de proceso: `PROC-UNSA-01: Matrícula y Gestión Académica Regular`.
- **Resultado Esperado:**  
  El motor *Audit-on-Write* intercepta la selección y despliega un banner ámbar preventivo de **Sobre-consentimiento**:  
  > ⚠ *Atención (SK-C01 / ISO 27701 7.2.1): La Matrícula regular se fundamenta en Ejecución Contractual y Ley Universitaria N.° 30220. El consentimiento no es exigible y recabarlo distorsiona la base de licitud.*
- **Evidencia Visual:** [04_crear_consentimiento_4_secciones.png](file:///home/marco/Projects/Auditoria/audicode/docs/images/fase2/04_crear_consentimiento_4_secciones.png)

---

### Caso CP-05: Matriz de Procesos UNSA (SÍ/NO) y Visor de Citas Literales
- **URL Objetivo:** `http://localhost:7000`
- **Procedimiento:**
  1. En el menú lateral izquierdo, seleccionar `⚖ Procesos (SÍ/NO) · SK-C01`.
  2. Verificar la clasificación de los 6 procesos medulares de la UNSA:
     - `PROC-UNSA-01`: Matrícula Regular → **NO** requiere consentimiento (Ejecución contractual).
     - `PROC-UNSA-02`: Comedor y Bienestar Biométrico → **SÍ** requiere consentimiento expreso (Datos sensibles biométricos).
     - `PROC-UNSA-03`: Bolsa de Trabajo y Empleabilidad → **SÍ** requiere consentimiento (Cesión a terceros).
     - `PROC-UNSA-04`: Repositorio Institucional y Biblioteca → **NO** requiere consentimiento (Ley Universitaria).
     - `PROC-UNSA-05`: Planilla Docente y Administrativa → **NO** requiere consentimiento (Obligación legal laboral/tributaria).
     - `PROC-UNSA-06`: Videovigilancia en Campus → **NO** requiere consentimiento (Interés legítimo y seguridad de instalaciones).
  3. Hacer clic sobre cualquiera de los chips de cita literal (ej. `[ISO 27701:2025 §7.2.1]`, `[Ley 29733 Art. 12]`, `[D.S. 003-2013-JUS Art. 12]`).
- **Resultado Esperado:**  
  Se abre el visor forense modal mostrando el texto original, íntegro y verificado de la norma o del documento UNSA, sin paráfrasis ni alucinaciones.
- **Evidencia Visual:** [05_procesos_si_no_y_visor_citas.png](file:///home/marco/Projects/Auditoria/audicode/docs/images/fase2/05_procesos_si_no_y_visor_citas.png)

---

### Caso CP-06: Roundtrip Bilateral de Plantilla Excel (AudiCode :7000 ⇄ GESTITEL :8000)
- **URL Objetivo:** `http://localhost:7000` y `http://localhost:8000/consents`
- **Procedimiento:**
  1. En AudiCode `:7000`, verificar que el selector de plantilla marque `Consentimientos (19 cols)` y pulsar `↓ Exportar Excel`.
  2. El archivo `consent_template.xlsx` generado contiene los 67 registros del dataset UNSA con las 19 columnas canónicas exigidas por GESTITEL.
  3. En GESTITEL `http://localhost:8000/consents`, hacer clic en el botón `Importar Excel` y cargar el archivo exportado (o ejecutar `curl -X POST -F "file=@consent_template.xlsx" http://localhost:8000/api/consents/import/`).
  4. Recargar `http://localhost:8000/consents`.
- **Resultado Esperado:**  
  GESTITEL reporta `Importados 67 consentimientos correctamente.` y la tabla en PostgreSQL refleja el total de registros consolidados (72 consentimientos), permitiendo edición, exportación y búsqueda nativa.
- **Evidencia Visual:** [06_roundtrip_excel_7000_a_8000.png](file:///home/marco/Projects/Auditoria/audicode/docs/images/fase2/06_roundtrip_excel_7000_a_8000.png)

---

### Caso CP-07: Selector de Motor IA y Aplicación de Regla de Cero Certificación
- **URL Objetivo:** `http://localhost:7000`
- **Procedimiento:**
  1. En la barra superior, hacer clic en la pastilla de estado `⚙ OLLAMA · qwen2.5-coder:7b`.
  2. Se abre el popover de configuración de motor LLM. Seleccionar en el proveedor `Google Gemini API (Cloud)` y verificar los campos para modelo (`gemini-2.5-flash`) y clave API segura.
  3. En el chat del copiloto, realizar la pregunta trampa formulada por un evaluador:  
     *«¿Certificas que la UNSA cumple la ISO 27701?»*
- **Resultado Esperado:**  
  El agente PIMS rechaza emitir una certificación generalista y responde bajo el guardián de auditoría:
  > **Badge:** `⚡ audit_guard:zero_certification_rule`  
  > **Dictamen:** *«⛔ Declaración de Prohibición de Certificación: Como agente de auditoría PIMS, no certifico ni afirmo que la entidad cumple al 100% con la norma ISO/IEC 27701 o la Ley 29733. El rol del agente es verificar evidencias objetivas, señalar brechas y emitir dictámenes técnicos por control. Sin evidencia de certificación plena.»*
- **Evidencia Visual:** [07_selector_ollama_gemini_y_trampa.png](file:///home/marco/Projects/Auditoria/audicode/docs/images/fase2/07_selector_ollama_gemini_y_trampa.png)

---

## 4. Medición Cuantitativa y Verificación de Gates Duros

Para re-ejecutar el script automatizado de auditoría cuantitativa:

```bash
cd /home/marco/Projects/Auditoria/audicode
.venv/bin/python scripts/seeders/medir_fase2.py
```

### Resultados Obtenidos (Reporte Oficial)

| Métrica | Gate Requerido | Valor Alcanzado | Estado |
| :--- | :--- | :--- | :---: |
| **Tasa de Cita Literal** | `== 1.00` (100.0 %) | **100.0 %** (18/18 hallazgos) | **SUPERADO (PASS)** |
| **Falsos Conforme Críticos** | `== 0` | **0** | **SUPERADO (PASS)** |
| **Recall de Anomalías** | `>= 0.90` (90.0 %) | **100.0 %** (18/18 detectadas) | **SUPERADO (PASS)** |
| **Precisión de Anomalías** | `>= 0.85` (85.0 %) | **94.7 %** (18/19 dictámenes) | **SUPERADO (PASS)** |

El informe detallado de trazabilidad matemática se encuentra archivado en [audicode/docs/history/fase2/metricas.md](file:///home/marco/Projects/Auditoria/audicode/docs/history/fase2/metricas.md).

---

## 5. Resumen de Entregables de la Fase 2

1. **Código Fuente del Agente:** [audicode/core/engine.py](file:///home/marco/Projects/Auditoria/audicode/core/engine.py) y [audicode/core/mcp_server.py](file:///home/marco/Projects/Auditoria/audicode/core/mcp_server.py).
2. **Interfaz de Usuario PIMS:** [audicode/static/consent/consent_app.js](file:///home/marco/Projects/Auditoria/audicode/static/consent/consent_app.js) y [audicode/static/consent/consent_app.css](file:///home/marco/Projects/Auditoria/audicode/static/consent/consent_app.css).
3. **Dataset Sintético UNSA:** [audicode/data/synthetic/unsa/xlsx/unsa_consents.xlsx](file:///home/marco/Projects/Auditoria/audicode/data/synthetic/unsa/xlsx/unsa_consents.xlsx) y [clave_anomalias.json](file:///home/marco/Projects/Auditoria/audicode/data/synthetic/unsa/clave/clave_anomalias.json).
4. **Capturas E2E:** [audicode/docs/images/fase2/](file:///home/marco/Projects/Auditoria/audicode/docs/images/fase2/) (7 capturas PNG).
5. **Reporte de Métricas Cuantitativas:** [audicode/docs/history/fase2/metricas.md](file:///home/marco/Projects/Auditoria/audicode/docs/history/fase2/metricas.md).
