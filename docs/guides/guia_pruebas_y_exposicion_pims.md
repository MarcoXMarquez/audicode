# Guía Oficial de Pruebas y Exposición — Ecosistema UNSA PIMS
## Validación Integral del Agente de Consentimiento (ISO/IEC 27701:2025 & Ley N.° 29733)
### Universidad Nacional de San Agustín de Arequipa (UNSA) — Auditoría de Sistemas de Información

---

## 1. Introducción y Propósito

El presente documento constituye la **guía paso a paso para la evaluación, auditoría y sustentación ante el docente** del sistema integrado de privacidad de la UNSA, compuesto por:
1. **GESTITEL (Puerto 8000):** Plataforma web operativa de Privacidad y SGSI (gestión de titulares, avisos, consentimientos y procesos).
2. **AudiCode Workbench (Puerto 7000):** Entorno forense especializado del Auditor de Privacidad PIMS, dotado de una **Compuerta Determinística Audit-on-Write (< 5 ms)** basada en 18 reglas normativas, visor comparativo documental y un **Copiloto Asistencial Inteligente**.

---

## 2. Puesta en Marcha Rápida (Windows y Linux)

El repositorio incluye la **base de datos completa precargada** (PostgreSQL `01_init_gestitel_db.sql` con 73 registros y bitácoras, y SQLite `app.db` con 78 consentimientos y 608 hallazgos) y scripts desatendidos de un solo clic.

### Opción A: Despliegue en Windows con Docker (Recomendado)
1. Inicie **Docker Desktop**.
2. Haga doble clic en:
   ```cmd
   run_docker.bat
   ```
3. Los contenedores de PostgreSQL (puerto 5433), GESTITEL (puerto 8000) y AudiCode (puerto 7000) se iniciarán automáticamente y se abrirán en su navegador predeterminado.

### Opción B: Despliegue en Windows sin Docker (Python Nativo)
1. Abra una terminal en la carpeta raíz y ejecute la instalación desatendida:
   ```cmd
   install_windows.bat
   ```
   *(Crea los entornos `.venv`, instala librerías e inicializa la persistencia).*
2. Para iniciar ambos servidores a la vez:
   ```cmd
   run_windows.bat
   ```
   *(Abre automáticamente `http://localhost:8000` y `http://localhost:7000`).*
3. Para finalizar ambos servicios al terminar la prueba:
   ```cmd
   stop_windows.bat
   ```

### Opción C: Despliegue en Linux
1. Con Docker:
   ```bash
   docker compose up -d --build
   ```
2. Sin Docker (entornos virtuales locales):
   ```bash
   chmod +x run_linux.sh
   ./run_linux.sh
   ```

---

## 3. Catálogo de Funcionalidades para Evaluación y Demostración

A continuación se detalla cada funcionalidad clave, indicando la ruta de acceso en la interfaz, las acciones a realizar, lo que ocurre técnicamente y la fundamentación jurídica/normativa a sustentar.

---

### Funcionalidad 1: Panel Ejecutivo de Cumplimiento y Matriz de Discrepancias
* **Ruta en AudiCode:** Pestaña lateral **"Panel de Cumplimiento"** (`http://localhost:7000/?view=dashboard`).
* **Paso a paso:**
  1. Observe las tarjetas de KPI superiores:
     - **Índice de Cumplimiento PIMS:** `87.2/100` (evaluación integral ponderada).
     - **Padrón de Titulares:** 77 consentimientos registrados.
     - **Hallazgos Normativos:** 49 discrepancias detectadas por las 18 reglas.
     - **Bloqueos Preventivos:** Casos críticos bajo compuerta *Fail-Closed*.
  2. Diríjase a la tabla central **"Matriz de Discrepancias por Regla y Macroproceso"**.
  3. Haga clic sobre cualquier número en rojo/ámbar dentro de la matriz (por ejemplo, en la fila de la regla `R-016` o `R-005`).
* **Qué hace el sistema:** Redirige automáticamente a la **Bandeja de Hallazgos** aplicando un filtro cruzado inmediato sobre el proceso y regla seleccionados.
* **Sustento Normativo:** **ISO/IEC 27701:2025 Cláusula 5.2** (Liderazgo y supervisión de la privacidad) y **Ley N.° 29733 Art. 12** (Principio de Responsabilidad Proactiva / Rendición de Cuentas).

---

### Funcionalidad 2: Padrón de Consentimientos con Integridad Criptográfica SHA-256
* **Ruta en AudiCode:** Pestaña lateral **"Consentimientos"** (`http://localhost:7000/?view=consents`).
* **Paso a paso:**
  1. En el buscador superior, escriba un DNI o nombre (ej. `Valeria Sofía` o `72849102`).
  2. Observe que la tabla filtra dinámicamente sin recargar la página.
  3. Verifique las columnas forenses:
     - **Estado:** Badge semántico (*Otorgado*, *No Otorgado*, *Revocado*, *Expirado*).
     - **Hash SHA-256:** Huella criptográfica inmutable generada al momento de la captura (ej. `a4f8d2b993...`).
     - **Dictamen:** Dictamen de auditoría en tiempo real (*CONFORME* o *BLOQUEADO*).
  4. En la fila del titular, haga clic en el botón **"Detalle"**:
     - Se abre el expediente modal completo del titular con DNI, correo institucional, aviso vinculado y el hash íntegro de 64 caracteres.
     - Clic en el botón **"Auditar con Copiloto"** para someter el caso al asistente.
  5. Clic en el botón con icono de enlace externo (flecha):
     - Abre **GESTITEL** en `http://localhost:8000/consents` filtrando exactamente al titular, reutilizando una **ventana única persistente** (`gestitel_pims_window`) para no saturar el navegador.
  6. En la parte superior, haga clic en **"Exportar XLSX"**:
     - Descarga inmediatamente el libro Excel pericial con todos los campos auditados.
* **Sustento Normativo:** **ISO/IEC 27701:2025 Control 7.2.3** (Obligación de mantener evidencia demostrable del consentimiento) y **Ley N.° 29733 Art. 13 num. 5** (Condiciones de validez y trazabilidad del consentimiento).

---

### Funcionalidad 3: Bandeja de Hallazgos y Remediación con Audit-on-Write (< 5 ms)
* **Ruta en AudiCode:** Pestaña lateral **"Bandeja de Hallazgos"** (`http://localhost:7000/?view=findings`).
* **Paso a paso:**
  1. **Columna A (Lista de Hallazgos):**
     - Seleccione el hallazgo de la regla **`R-016 Sobre-consentimiento`** correspondiente al consentimiento `CONS-2026-UNSA-018` (Daniela Stephanie Pinto Arispe).
  2. **Columna B (Inspección Forense):**
     - Observe el código `R-016` con tipografía monoespaciada que no se parte.
     - Lea el bloque de **Fundamentación Jurídica**: *"Exigencia de consentimiento en procesos amparados por obligación legal (Ley Universitaria 30220) o contrato educativo."*
     - Haga clic en el botón **"Pedir Dictamen al Copiloto"**: el chat lateral se abre e inyecta la consulta forense detallada.
  3. **Columna C (Acción Correctiva con Compuerta):**
     - En el formulario "Acción Correctiva de Auditoría", cambie el estado a **"Revocado (R) — Oposición o retiro"**.
     - Ingrese un motivo (ej. *"Rectificación forense según R-016"*).
     - Haga clic en **"Aplicar Corrección con Audit Gate"**.
* **Qué hace el sistema:** La compuerta matemática evalúa las 18 reglas en memoria (< 5 ms), emite un veredicto de auditoría con latencia y score, persiste el cambio en SQLite y se sincroniza automáticamente con PostgreSQL `gestitel_db`.
* **Sustento Normativo:** **ISO 27701 Control 7.2.8** (Trazabilidad y registro inmutable de cambios) y **Ley N.° 29733 Art. 14 num. 1 y 5** (Supuestos de exoneración de consentimiento).

---

### Funcionalidad 4: Determinación de Procesos (Matriz SÍ / NO)
* **Ruta en AudiCode:** Pestaña lateral **"Procesos (SÍ/NO)"** (`http://localhost:7000/?view=processes`).
* **Paso a paso:**
  1. Examine la matriz comparativa de los 6 macroprocesos de la UNSA:
     - `PROC-UNSA-01 Matrícula y Registro Académico:` **NO REQUIERE** (amparado por Ley Universitaria 30220).
     - `PROC-UNSA-02 Comedor Universitario:` **SÍ REQUIERE** (captura datos biométricos huella/rostro amparados por Art. 13 Ley 29733).
     - `PROC-UNSA-03 Bolsa de Trabajo:` **SÍ REQUIERE** (cesión de CVs a empleadores privados).
     - `PROC-UNSA-04 Biblioteca Central:` **NO REQUIERE** (prestación de servicio educativo regular).
  2. En la columna "Discrepancias Detectadas", haga clic en el botón con la cantidad de hallazgos para saltar directamente a la bandeja con el filtro de dicho proceso.
* **Sustento Normativo:** **ISO/IEC 27701:2025 Cláusula 7.2.2** (Identificación y documentación de la base legítima) y **Ley N.° 29733 Art. 14** (Limitaciones al principio de consentimiento).

---

### Funcionalidad 5: Visor Forense Comparativo Side-by-Side y Popovers Flotantes
* **Ruta en AudiCode:** Pestaña lateral **"Visor Comparativo DPAs"** (`http://localhost:7000/?view=documents`).
* **Paso a paso:**
  1. En el desplegable superior **"Documento"**, seleccione `POL-UNSA-BIEN-v2.0` (Aviso de Bienestar Universitario).
  2. **Panel Izquierdo:** Visualice el instrumento textual estructurado en cláusulas numeradas claras con ancho de lectura centrado (`72ch`).
  3. **Panel Derecho (Matriz Art. 18 Ley 29733):**
     - Verifique los 6 elementos informativos: Identidad, Finalidad, Destinatarios, Obligatorio/Facultativo, Derechos ARCO, Conservación.
     - Observe el badge **"CONFORME"** cuando todos cumplen.
  4. Ahora cambie el selector de documento a **`DPA-BIOM-2026`** (Acuerdo con proveedor del sistema biométrico) o a **`POL-BORRADOR-CEPRUNSA-v0.9`**:
     - El panel derecho cambia a las **8 Cláusulas Obligatorias ISO 27701 §7.2.7**.
     - Los ítems con incumplimiento muestran el badge rojo **"GAP (OMISIÓN)"**.
  5. **Prueba del Popover Flotante:** Pase el cursor (hover) sobre una tarjeta en estado `GAP`:
     - Se despliega suavemente un **Popover Flotante** sin empujar ni desplazar la lista hacia abajo.
     - El popover contiene: **Diagnóstico de la Brecha**, **Medida Correctiva** y la **Cláusula Modelo Recomendada** lista para subsanar.
  6. **Prueba de Subsanación en 1-Clic:**
     - Haga clic en el botón **"Subsar con Copiloto"** dentro del popover (o haga clic derecho / anticlic sobre la tarjeta):
     - El Copiloto PIMS se expande e inyecta la instrucción especializada para redactar la adenda legal conforme.
* **Sustento Normativo:** **Ley N.° 29733 Art. 18** (Principio de Información y elementos mínimos del aviso) e **ISO/IEC 27701:2025 Cláusula 7.2.7** (Obligaciones contractuales de los encargados de tratamiento).

---

### Funcionalidad 6: Auditoría Forense de Archivos (Upload & Stepper)
* **Ruta en AudiCode:** Pestaña lateral **"Auditoría de Archivos"** (`http://localhost:7000/?view=auditor`) o botón superior **"Auditar Archivo"**.
* **Paso a paso:**
  1. Haga clic en **"Seleccionar Archivo"** dentro de la zona de arrastre (Dropzone).
  2. Elija cualquiera de los archivos de prueba en:
     - `audicode/data/synthetic/unsa/xlsx/unsa_consents.xlsx` (Padrón Excel)
     - `audicode/data/synthetic/unsa/docs/POL-UNSA-BIEN-v2.0.md` (Política)
     - `audicode/data/synthetic/unsa/docs/DPA-BIOM-2026.md` (Contrato DPA)
  3. Observe el **Modal con Stepper Forense en Tiempo Real**:
     - **Paso 1:** Ingestión y extracción de texto/registros.
     - **Paso 2:** Evaluación contra las 18 reglas determinísticas.
     - **Paso 3:** Cómputo del digest SHA-256 inmutable.
     - **Paso 4:** Emisión del Dictamen Oficial.
  4. Revise el resultado final con score sobre 100, resumen ejecutivo y detalle cláusula por cláusula.
* **Sustento Normativo:** **ISO/IEC 27701:2025 Control 7.2.1** (Evaluación continua del inventario de tratamientos).

---

### Funcionalidad 7: Copiloto Asistencial PIMS y Configuración Multimodal
* **Ruta en AudiCode:** Drawer lateral derecho (Chat Copiloto).
* **Paso a paso:**
  1. **Chips de Consulta Rápida:** En la parte inferior del chat, haga clic en el chip **"Auditar Valeria Sofía"**:
     - El agente procesa la solicitud mediante su herramienta determinística y responde con el expediente, fundamentación y estado de bloqueo.
  2. **Preguntas Abiertas de Demostración:** Escriba y envíe cualquiera de las siguientes preguntas:
     - *"¿Cuáles son los 6 requisitos informativos del Art. 18 de la Ley 29733?"*
     - *"¿Por qué está bloqueado el consentimiento CONS-2026-UNSA-001?"*
     - *"¿El proceso de comedor universitario requiere consentimiento explícito? Explica según ISO 27701."*
  3. **Verificación Visual:** Observe que el markdown se renderiza con bloques de código limpios [`.pims-codeblock`], sin la palabra "markdown" repetida y con scroll horizontal independiente.
  4. **Alternancia de Motor IA:**
     - En la cabecera superior, haga clic sobre la píldora **`OLLAMA · qwen2.5-coder:7b`**:
     - Se abre el modal **"Configuración del Motor LLM"**.
     - Puede alternar entre **Ollama Local** (para operación On-Premise desconectada) y **Google Gemini API** (ingresando su API Key de Google AI Studio para razonamiento en la nube).
* **Sustento Normativo:** Asistencia técnica automatizada para la Oficina de Protección de Datos (DPO) conforme al **Capítulo 5 de ISO 27701**.

---

### Funcionalidad 8: Explorador de Herramientas MCP y Filosofía Fail-Closed
* **Ruta en AudiCode:**
  - Sidebar -> Sección `CAPACIDADES TÉCNICAS` -> Clic en **`consent_pims (7 tools)`**.
  - Sidebar -> Sección `CAPACIDADES TÉCNICAS` -> Clic en **`Audit-on-Write (< 5 ms)`**.
* **Paso a paso:**
  1. Al hacer clic en `consent_pims`: Se despliega el catálogo de las 7 herramientas oficiales Model Context Protocol:
     - `verificar_necesidad_consentimiento` (Cláusula 7.2.2)
     - `consultar_titular_consentimientos` (Control 7.2.3)
     - `actualizar_estado_consentimiento` (Audit-on-Write)
     - `auditar_aviso_privacidad` (Art. 18 Ley 29733)
     - `auditar_contrato_encargado_dpa` (Cláusula 7.2.7)
     - `procesar_padron_excel_consentimientos` (Control 7.2.8)
     - `consultar_matriz_procesos_unsa` (Gobernanza PIMS)
  2. Al hacer clic en `Audit-on-Write`: Se presenta la justificación técnica de por qué **no se confía la persistencia en base de datos al azar de un LLM probabilístico**: la compuerta opera en código determinístico bajo la política *Fail-Closed* (ante cualquier anomalía, rechaza por defecto).

---

### Funcionalidad 9: Integración Bidireccional desde GESTITEL a AudiCode
* **Ruta en GESTITEL:** Ingrese a `http://localhost:8000/consents`.
* **Paso a paso:**
  1. En la tabla de consentimientos de GESTITEL, ubique cualquier registro (ej. `Valeria Sofía Quispe Mamani`).
  2. En la columna "Estado" o acciones, haga clic en el botón azul **"Auditar PIMS"** o **"Auditar ISO"**:
     - Inmediatamente se abre y toma foco la ventana de **AudiCode (:7000)** con el filtro exacto aplicado al consentimiento seleccionado.
  3. Esto demuestra la interoperabilidad completa entre el software de gestión institucional (SGSI) y el motor de auditoría pericial.

---

## 4. Matriz Rápida de Preguntas y Respuestas para el Profesor

| Pregunta Esperada del Docente | Respuesta Clave y Demostración en el Sistema |
|---|---|
| **¿Cómo garantizan que el titular pueda revocar su consentimiento?** | Demostrar en *Consentimientos* el botón `Revocar`. La regla `R-002` verifica que el consentimiento cambie a estado `R` y `R-003` prohíbe su reactivación sin nueva manifestación de voluntad expresa (Art. 13.7 Ley 29733). |
| **¿Por qué la matrícula universitaria no pide consentimiento de datos personales?** | Ir a *Procesos (SÍ/NO)*: `PROC-UNSA-01` está exonerado por el Art. 14 num. 1 de la Ley 29733 al ser necesario para la ejecución de una relación jurídica contractual y mandato legal (Ley Universitaria 30220). |
| **¿Qué ocurre si una empresa tercera proveedora trata datos biométricos?** | Ir al *Visor Comparativo DPAs* y seleccionar `DPA-BIOM-2026`: la Cláusula 7.2.7 de ISO 27701 exige que el encargado garantice medidas técnicas (TLS 1.3 / AES-256), secreto profesional y prohibición de subcontratación sin autorización escrita de la UNSA. |
| **¿Cómo aseguran que el LLM no altere datos arbitrariamente?** | Mostrar el modal de *Audit-on-Write*: cualquier mutación pasa por una compuerta matemática determinística en memoria (< 5 ms). El LLM solo sugiere; el código valida y rechaza si viola cualquiera de las 18 reglas. |
| **¿Qué respaldo criptográfico existe de que el consentimiento no fue inventado?** | Mostrar la columna *Hash SHA-256* en el padrón: cada registro incluye un digest inmutable generado a partir del timestamp, DNI, IP de captura y versión del aviso de privacidad. |

---

## 5. Resumen de Archivos y Entregables en el Repositorio

- **`docker-compose.yml`**: Orquestación completa de PostgreSQL 16 (`localhost:5433`), GESTITEL (`localhost:8000`) y AudiCode (`localhost:7000`).
- **`GESTITEL/init-db/01_init_gestitel_db.sql`**: Dump consolidado de PostgreSQL con esquemas `public` y `demo`, usuarios y 73 consentimientos.
- **`audicode/data/app.db`**: Base de datos SQLite local precargada con 78 consentimientos, 608 hallazgos y catálogo normativo.
- **`run_windows.bat` & `run_docker.bat`**: Lanzadores de un solo clic para Windows.
- **`run_linux.sh`**: Lanzador para distribuciones Linux.
- **`GUIA_PRUEBAS_Y_EXPOSICION_PIMS.md`**: Esta guía de auditoría y demostración.
