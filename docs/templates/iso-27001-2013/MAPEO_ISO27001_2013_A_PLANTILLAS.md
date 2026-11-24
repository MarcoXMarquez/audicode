# Análisis de ISO/IEC 27001:2013 y Mapeo Bidireccional hacia las 22 Plantillas del SGSI

> **Norma fuente analizada:** [ISO-IEC-27001-2013.md](../ISOS/ISO-IEC-27001-2013.md) ([PDF original](../ISOS/ISO-IEC-27001-2013.pdf), 2.ª edición, 2013-10-01, 29 páginas)  
> **Paquete de plantillas mapeado:** 22 documentos Markdown ordenados en `00_` a `12_` + raíz (`md/`), derivados del kit EPPS Services Ltd. (2015) para ISO/IEC 27001:2013.

---

## 1. Análisis estructural de ISO/IEC 27001:2013

**ISO/IEC 27001:2013** (*Information technology — Security techniques — Information security management systems — Requirements*) fue la primera edición de la norma en adoptar la **Estructura de Alto Nivel (Annex SL)** de ISO (Cláusulas `4` a `10`), reemplazando a ISO/IEC 27001:2005.

### 1.1 Arquitectura de la norma
1. **Cláusulas informativas / marco (`0`–`3`):** Introducción (`0.1`, `0.2`), Alcance (`1` — prohíbe excluir cualquier requisito de las cláusulas 4 a 10), Referencias normativas (`2` — ISO/IEC 27000) y Términos y definiciones (`3`).
2. **Requisitos obligatorios del SGSI (`4`–`10`):**
   - **Cláusula 4 (`4.1`–`4.4`):** Contexto de la organización, partes interesadas y alcance del SGSI.
   - **Cláusula 5 (`5.1`–`5.3`):** Liderazgo, compromiso, política de seguridad y roles/responsabilidades.
   - **Cláusula 6 (`6.1`–`6.2`):** Planificación — riesgos/oportunidades, metodología de evaluación (`6.1.2`) y tratamiento (`6.1.3`), Declaración de Aplicabilidad (`6.1.3 d)`), Plan de Tratamiento (`6.1.3 e)`), aceptación de riesgos residuales (`6.1.3 f)`) y objetivos de seguridad (`6.2`).
   - **Cláusula 7 (`7.1`–`7.5`):** Soporte — recursos, competencia, concienciación, comunicación e información documentada (`7.5.1`–`7.5.3`).
   - **Cláusula 8 (`8.1`–`8.3`):** Operación — planificación/control operacional y ejecución periódica de evaluación (`8.2`) y tratamiento (`8.3`) de riesgos.
   - **Cláusula 9 (`9.1`–`9.3`):** Evaluación del desempeño — seguimiento/medición (`9.1`), auditoría interna (`9.2`) y revisión por la dirección (`9.3`).
   - **Cláusula 10 (`10.1`–`10.2`):** Mejora — no conformidades y acciones correctivas (`10.1`) y mejora continua (`10.2`).
3. **Anexo A (Normativo — `Table A.1`):** Catálogo de referencia alineado con ISO/IEC 27002:2013 compuesto por **14 categorías (`A.5`–`A.18`)**, **35 objetivos de control** y **114 controles** que deben compararse obligatoriamente en el paso `6.1.3 c)` y justificarse en la Declaración de Aplicabilidad (`6.1.3 d)`).

### 1.2 Relación con el kit de plantillas
- **Origen directo:** Todas las plantillas del paquete (EPPS Services Ltd. / 27001Academy, copyright 2015) nacieron específicamente para cumplir los requisitos de **ISO/IEC 27001:2013** (y sus adopciones nacionales idénticas, como IRAM-ISO/IEC 27001:2015). Esto se verifica tanto en los números de cláusula citados en cada sección *Documentos de referencia* (`4.2`, `4.3`, `5.2`, `5.3`, `6.1.2`, `6.1.3 d)`, `7.5`, `8.2`, `8.3`, `9.2`, `10.1`) como en la presencia exacta de los **114 controles `A.5.1.1`–`A.18.2.3`** en la Declaración de Aplicabilidad (`06_`), el Cuadro de Tratamiento (`05_`) y la Lista de Apoyo de Auditoría (`10_`).
- **Compatibilidad multi-norma (Annex SL):** Al aprovechar la cláusula `0.2`, varias plantillas transversales (`00_`, `02_`, `09_`, `10_`, `11_`, `12_`) incluyen también campos opcionales para **ISO 22301 / BS 25999-2** (Continuidad del Negocio / SGCN), marcados con comentarios para borrar si solo se implementa ISO 27001.
- **Distinción clave de ISO 27001:2013 — Obligatorio vs. Buena práctica:** A diferencia de la versión 2005, ISO/IEC 27001:2013 **no exige procedimientos documentados obligatorios** para control de documentos, auditoría interna, identificación de requisitos ni medidas correctivas (solo exige conservar *evidencia/registros* de resultados o programas). Sin embargo, el kit provee esos procedimientos al amparo de **`7.5.1 b)`** (*"documented information determined by the organization as being necessary for the effectiveness of the ISMS"*).

---

## 2. Mapa visual de trazabilidad (Cláusulas ISO/IEC 27001:2013 → Carpetas de plantillas)

```mermaid
flowchart LR
    subgraph ISO["ISO/IEC 27001:2013"]
        C4["Cl. 4 Contexto y Alcance<br>(4.1, 4.2, 4.3, 4.4)"]
        C5["Cl. 5 Liderazgo<br>(5.1, 5.2, 5.3)"]
        C6["Cl. 6 Planificación y Riesgos<br>(6.1.1, 6.1.2, 6.1.3, 6.2)"]
        C7["Cl. 7 Soporte<br>(7.1, 7.2, 7.3, 7.4, 7.5)"]
        C8["Cl. 8 Operación<br>(8.1, 8.2, 8.3)"]
        C9["Cl. 9 Evaluación<br>(9.1, 9.2, 9.3)"]
        C10["Cl. 10 Mejora<br>(10.1, 10.2)"]
        ANXA["Anexo A (Table A.1)<br>114 controles A.5–A.18"]
    end

    subgraph KIT["Plantillas SGSI (00..12 + raíz)"]
        F00["00 Control Doc. y Registros<br>+ Plantilla en blanco"]
        F01["01 Plan del Proyecto<br>+ Diagrama Proceso"]
        F02["02 Identificación Requisitos<br>+ Lista Legal/Contractual"]
        F03["03 Alcance del SGSI"]
        F04["04 Política de Seguridad"]
        F05["05 Metodología Riesgos<br>+ Apéndices 1, 2 y 3"]
        F06["06 Declaración Aplicabilidad"]
        F07["07 Plan Tratamiento Riesgo"]
        F09["09 Plan Capacitación y Conc."]
        F10["10 Auditoría Interna<br>+ Apéndices 1, 2 y 3"]
        F11["11 Minutas Revisión Dirección"]
        F12["12 Medidas Correctivas<br>+ Formulario"]
    end

    C7 -->|"7.5.1–7.5.3"| F00
    C4 -->|"4.2"| F02
    ANXA -->|"A.18.1.1"| F02
    C4 -->|"4.1, 4.2, 4.3"| F03
    C5 -->|"5.1, 5.2, 5.3"| F04
    C6 -->|"6.2 (parcial)"| F04
    ANXA -->|"A.5.1.1, A.5.1.2, A.6.1.1"| F04
    C6 -->|"6.1.2, 6.1.3 a-c"| F05
    C8 -->|"8.2, 8.3"| F05
    C6 -->|"6.1.3 c, d, f"| F06
    ANXA -->|"A.5.1.1–A.18.2.3 (114)"| F06
    C6 -->|"6.1.3 e, f + 6.2 f-j"| F07
    C8 -->|"8.3"| F07
    C7 -->|"7.2, 7.3"| F09
    ANXA -->|"A.7.2.2"| F09
    C9 -->|"9.2 a-g"| F10
    C9 -->|"9.3 a-f"| F11
    C10 -->|"10.1 a-g"| F12
    C5 -.->|"5.1, 7.1, 7.5.1 b (opcional)"| F01
```

---

## 3. Vista 1: Mapeo exhaustivo Plantilla → Norma ISO/IEC 27001:2013 (22 plantillas)

### 3.1 Tabla maestra de trazabilidad

| # | Carpeta / Plantilla (`.md`) | Cláusula(s) ISO 27001:2013 | Controles Anexo A | Tipo normativo | Obligatoriedad en la norma |
| :---: | --- | --- | --- | --- | --- |
| 1 | `00_` [Procedimiento_para_control_de_documentos_y_registros_ES.md](00_Procedimiento_para_control_de_documentos_y_registros/md/Procedimiento_para_control_de_documentos_y_registros_ES.md) | `7.5.1`, `7.5.2 a)–c)`, `7.5.3 a)–f)` | `A.8.2.1` *(opcional)*, `A.18.1.3` | Documento de soporte (procedimiento) | **Opcional como procedimiento** (`7.5.1 b)`), pero implementa los controles obligatorios de `7.5.2` y `7.5.3` |
| 2 | `raíz/md/` [Plantilla_en_blanco.md](md/Plantilla_en_blanco.md) | `7.5.2 a)–c)`, `7.5.3 e)–f)` | `A.18.1.3` | Plantilla maestra | **No obligatoria** (`7.5.1 b)` — estandariza identificación, formato, aprobación y tabla de registros de `7.5.2`) |
| 3 | `raíz/md/` [Diagram_of_ISO_27001_2013_Implementation_Process_ES.md](md/Diagram_of_ISO_27001_2013_Implementation_Process_ES.md) | `0.1`, `4`–`10` (guía visual) | `A.5`–`A.18` (referencia global) | Guía de implementación | **No obligatoria** (mapa de ruta didáctico de los 16 pasos hacia certificación) |
| 4 | `01_` [Plan_del_proyecto_ES.md](01_Plan_del_proyecto/md/Plan_del_proyecto_ES.md) | `5.1 c)`, `5.3`, `7.1`, `7.5.1 b)` | `A.6.1.5` *(gestión de proyectos)* | Documento de gestión | **No obligatoria** (explícitamente marcado *"no obligatorio"* en el diagrama; buena práctica para arranque del SGSI) |
| 5 | `02_` [Procedimiento_para_identificacion_de_requisitos_ES.md](02_Procedimiento_para_identificacion_de_requisitos/md/Procedimiento_para_identificacion_de_requisitos_ES.md) | `4.2 a)–b)` | `A.18.1.1`, `A.18.1.2`, `A.18.1.4` | Procedimiento de soporte | **Opcional como procedimiento** (`7.5.1 b)`), pero la identificación y documentación de requisitos sí es obligatoria si aplica `A.18.1.1` |
| 6 | `02_` [Lista_de_requisitos_legales_normativos_contractuales_ES.md](02_Procedimiento_para_identificacion_de_requisitos/md/Lista_de_requisitos_legales_normativos_contractuales_ES.md) | `4.2 a)–b)` | **`A.18.1.1`** | Registro / Documento vivo | **Obligatoria si aplica `A.18.1.1`** (*"explicitly identified, documented and kept up to date"*) y evidencia directa de `4.2` |
| 7 | `03_` [Documento_sobre_el_alcance_del_SGSI_ES.md](03_Documento_sobre_el_alcane_del_SGSI/md/Documento_sobre_el_alcance_del_SGSI_ES.md) | **`4.3 a)–c)`** (usando `4.1` y `4.2`) | — | **Documento obligatorio** | **OBLIGATORIA** (`4.3`: *"The scope shall be available as documented information"*) |
| 8 | `04_` [Politica_de_seguridad_de_la_informacion_ES.md](04_Politica_de_Seguridad_de_la_informacion/md/Politica_de_seguridad_de_la_informacion_ES.md) | **`5.2 a)–g)`**, `5.1 a)`, `5.3 a)–b)`, `6.2` *(marco)*, `7.4` *(básico)* | **`A.5.1.1`**, **`A.5.1.2`**, `A.6.1.1`, `A.17.1.1` *(opc.)* | **Documento obligatorio** | **OBLIGATORIA** (`5.2 e)`: *"be available as documented information"*) |
| 9 | `05_` [Metodologia_de_evaluacion_y_tratamiento_de_riesgos_ES.md](05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos/md/Metodologia_de_evaluacion_y_tratamiento_de_riesgos_ES.md) | **`6.1.2 a)–e)`**, **`6.1.3 a)–f)`**, `8.2`, `8.3` | `A.15.1.1` *(ref. proveedores)* | **Documento obligatorio** | **OBLIGATORIA** (`6.1.2` y `6.1.3`: *"shall retain documented information about the information security risk assessment / treatment process"*) |
| 10 | `05_` [Apendice_1_Cuadro_de_evaluacion_de_riesgos_ES.md](05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos/md/Apendice_1_Cuadro_de_evaluacion_de_riesgos_ES.md) | **`6.1.2 c)–e)`**, **`8.2`** | `A.8.1.1`, `A.8.1.2` *(catálogo/propietario activos)* | **Registro obligatorio** | **OBLIGATORIA** (`8.2`: *"retain documented information of the results of the information security risk assessments"*) |
| 11 | `05_` [Apendice_2_Cuadro_de_tratamiento_de_riesgos_ES.md](05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos/md/Apendice_2_Cuadro_de_tratamiento_de_riesgos_ES.md) | **`6.1.3 a)–c)`**, **`8.3`** | `A.5.1.1`–`A.18.2.3` (114 controles en hoja `Controles`) | **Registro obligatorio** | **OBLIGATORIA** (`8.3`: *"retain documented information of the results of the information security risk treatment"*) |
| 12 | `05_` [Apendice_3_Informe_sobre_evaluacion_y_tratamiento_ES.md](05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos/md/Apendice_3_Informe_sobre_evaluacion_y_tratamiento_ES.md) | **`8.2`**, **`8.3`** (resumen de `6.1.2` y `6.1.3`) | — | **Registro obligatorio** | **OBLIGATORIA** (consolida la evidencia formal exigida por `8.2` y `8.3` para revisión de dirección `9.3 e)`) |
| 13 | `06_` [Declaracion_de_aplicabilidad_ES.md](06_Declaracion_de_aplicabilidad/md/Declaracion_de_aplicabilidad_ES.md) | **`6.1.3 c)–d), f)`**, `6.2` *(objetivos por control)* | **Todos (`A.5.1.1`–`A.18.2.3`, 114 controles)** | **Documento obligatorio** | **OBLIGATORIA** (`6.1.3 d)`: *"produce a Statement of Applicability..."* + `6.1.3 f)` aceptación de riesgos residuales) |
| 14 | `07_` [Plan_de_tratamiento_del_riesgo_ES.md](07_Plan_del_tratamiento_del_riesgo/md/Plan_de_tratamiento_del_riesgo_ES.md) | **`6.1.3 e)–f)`**, **`6.2 f)–j)`**, `8.1`, `8.3` | Controles planificados del Anexo A | **Documento obligatorio** | **OBLIGATORIA** (`6.1.3 e)–f)`: *"formulate an information security risk treatment plan; obtain risk owners' approval"* + planificación `6.2 f)–j)`) |
| 15 | `09_` [Plan_de_capacitacion_y_concienciacion_ES.md](09_Plan_de_capacitacion_y_concienciacion/md/Plan_de_capacitacion_y_concienciacion_ES.md) | **`7.2 a)–d)`**, `7.3 a)–c)` | **`A.7.2.2`** | **Registro obligatorio** (evidencia competencia) + Plan | **OBLIGATORIA la evidencia de competencia** (`7.2 d)`: *"retain appropriate documented information as evidence of competence"*); el formato de plan es buena práctica |
| 16 | `10_` [Procedimiento_para_auditoria_interna_ES.md](10_Procedimiento_para_Auditoria_interna/md/Procedimiento_para_auditoria_interna_ES.md) | `9.2 a)–g)` | `A.12.7.1` *(indirecto)*, `A.18.2.1` *(parcial)* | Procedimiento de soporte | **Opcional como procedimiento** (`7.5.1 b)`), pero operativiza los requisitos obligatorios `9.2 a)–f)` |
| 17 | `10_` [Apendice_1_Programa_anual_de_auditoria_interna_ES.md](10_Procedimiento_para_Auditoria_interna/md/Apendice_1_Programa_anual_de_auditoria_interna_ES.md) | **`9.2 c), d), e), g)`** | — | **Registro obligatorio** | **OBLIGATORIA** (`9.2 g)`: *"retain documented information as evidence of the audit programme(s)"*) |
| 18 | `10_` [Apendice_2_Informe_de_auditoria_interna_ES.md](10_Procedimiento_para_Auditoria_interna/md/Apendice_2_Informe_de_auditoria_interna_ES.md) | **`9.2 d), f), g)`** | — | **Registro obligatorio** | **OBLIGATORIA** (`9.2 g)`: *"retain documented information as evidence of ... the audit results"*) |
| 19 | `10_` [Apendice_3_Lista_de_apoyo_auditoria_interna_ES.md](10_Procedimiento_para_Auditoria_interna/md/Apendice_3_Lista_de_apoyo_auditoria_interna_ES.md) | `9.2 a) 2), b), d)` | **Todos (`A.5.1.1`–`A.18.2.3`)** | Herramienta / evidencia de auditoría | **No obligatoria** (`7.5.1 b)` — checklist de verificación de cláusulas `4–10` y los 114 controles del Anexo A) |
| 20 | `11_` [Minutas_de_Revision_por_parte_de_la_direccion_ES.md](11_Minutas_de_revision_po_parte_de_la_direccion/md/Minutas_de_Revision_por_parte_de_la_direccion_ES.md) | **`9.3 a)–f)`** y salidas de `9.3` | — | **Registro obligatorio** | **OBLIGATORIA** (`9.3`: *"retain documented information as evidence of the results of management reviews"*) |
| 21 | `12_` [Procedimiento_para_medidas_correctivas_ES.md](12_Procedimiento_para_medidas_correctivas/md/Procedimiento_para_medidas_correctivas_ES.md) | `10.1 a)–g)`, `10.2` | — | Procedimiento de soporte | **Opcional como procedimiento** (`7.5.1 b)`), pero detalla el flujo obligatorio de `10.1 a)–e)` |
| 22 | `12_` [Apendice_Formulario_para_medidas_correctivas_ES.md](12_Procedimiento_para_medidas_correctivas/md/Apendice_Formulario_para_medidas_correctivas_ES.md) | **`10.1 a)–g)`** | — | **Registro obligatorio** | **OBLIGATORIA** (`10.1 f)–g)`: *"retain documented information as evidence of the nature of the nonconformities... and the results of any corrective action"*) |

---

### 3.2 Detalle cláusula por cláusula de nacimiento de cada carpeta

#### Carpeta `00_` + `Plantilla_en_blanco` — Control de Documentos y Registros (`Cláusula 7.5`)
- **Cita literal de `ISO-IEC-27001-2013.md` (`7.5.2` y `7.5.3`):**
  > *"When creating and updating documented information the organization shall ensure appropriate: a) identification and description (e.g. a title, date, author, or reference number); b) format ... and media ...; and c) review and approval for suitability and adequacy."* (`7.5.2`)  
  > *"For the control of documented information, the organization shall address: c) distribution, access, retrieval and use; d) storage and preservation ...; e) control of changes (e.g. version control); and f) retention and disposition. Documented information of external origin ... shall be identified as appropriate, and controlled."* (`7.5.3`)
- **Cómo nace cada sección de la plantilla:**
  - `3.1 Formato de los documentos` + Portada (`Código`, `Versión`, `Fecha`, `Creado por`, `Aprobado por`, `Nivel de confidencialidad`) → **`7.5.2 a)–b)`** y `A.8.2.1`.
  - `3.2 Aprobación de documentos` → **`7.5.2 c)`**.
  - `3.3 Publicación, distribución y retiro de circulación` (`3.3.1` y `3.3.2`) → **`7.5.3 a), b), c)`**.
  - `3.4 Actualizaciones de documentos` + Tabla *Historial de modificaciones* → **`7.5.3 e)`**.
  - `3.5 Control de registros` + Tabla de 5 columnas (*Nombre, Ubicación, Responsable, Protección, Retención*) presente al final de cada procedimiento → **`7.5.3 b), d), f)`** y **`A.18.1.3`**.
  - `4. Documentos externos` (Registro de correo entrante) → **`7.5.3` párrafo final**.

#### Carpeta `01_` + `Diagrama de implementación` — Plan del Proyecto (`No obligatorio`)
- **Origen normativo:** No existe una cláusula en ISO/IEC 27001:2013 que exija un *"Plan del proyecto"*. Nace como documento de gestión preventiva bajo **`7.5.1 b)`** apoyando **`5.1 c)`** (asegurar recursos), **`5.3`** (asignar roles/autoridades del proyecto), **`7.1`** (determinar y proveer recursos) y el control **`A.6.1.5`** (*Information security in project management*). El propio `Diagram_of_ISO_27001_2013_Implementation_Process_ES.md` marca el Paso 2 (*Crear el proyecto / Plan del proyecto*) en gris como **«no obligatorio»**.

#### Carpeta `02_` — Identificación de Requisitos (`Cláusula 4.2` + `A.18.1.1`)
- **Cita literal de `ISO-IEC-27001-2013.md` (`4.2` y `A.18.1.1`):**
  > *"The organization shall determine: a) interested parties that are relevant to the ISMS; and b) the requirements of these interested parties relevant to information security. NOTE The requirements of interested parties may include legal and regulatory requirements and contractual obligations."* (`4.2`)  
  > *"All relevant legislative statutory, regulatory, contractual requirements and the organization's approach to meet these requirements shall be explicitly identified, documented and kept up to date for each information system and the organization."* (`A.18.1.1`)
- **Cómo nace cada plantilla:**
  - `Procedimiento_para_identificacion_de_requisitos_ES.md` define el método periódico de identificación (`Sección 3`) y revisión anual (`Sección 4`) de partes interesadas y obligaciones (`4.2` + `A.18.1.1`).
  - `Lista_de_requisitos_legales_normativos_contractuales_ES.md` materializa la tabla viva exigida por `A.18.1.1` con las 5 columnas: *Requisito | Documento que impone el requisito | Persona responsable | Plazos | Partes interesadas*.

#### Carpeta `03_` — Documento sobre el Alcance del SGSI (`Cláusula 4.3`)
- **Cita literal de `ISO-IEC-27001-2013.md` (`4.3`):**
  > *"The organization shall determine the boundaries and applicability of the ISMS to establish its scope. When determining this scope, the organization shall consider: a) the external and internal issues referred to in 4.1; b) the requirements referred to in 4.2; and c) interfaces and dependencies between activities performed by the organization, and those that are performed by other organizations. The scope shall be available as documented information."*
- **Cómo nace cada sección:** `3.1 Procesos y servicios` (con comentario `[^c7]` sobre interfaces y dependencias = `4.3 c)`), `3.2 Unidades organizativas`, `3.3 Ubicaciones`, `3.4 Redes e infraestructura de TI` y `3.5 Exclusiones del alcance`, referenciando expresamente la lista de requisitos de `4.2` (`4.3 b)`). *(Nota: `4.1` cuestiones internas/externas solo se aborda de forma implícita; ver Sección 5 de brechas).*

#### Carpeta `04_` — Política de Seguridad de la Información (`Cláusulas 5.2, 5.3` + `A.5.1.1, A.5.1.2`)
- **Cita literal de `ISO-IEC-27001-2013.md` (`5.2` y `5.3`):**
  > *"Top management shall establish an information security policy that: a) is appropriate to the purpose of the organization; b) includes information security objectives (see 6.2) or provides the framework for setting information security objectives; c) includes a commitment to satisfy applicable requirements related to information security; and d) includes a commitment to continual improvement of the ISMS. The information security policy shall: e) be available as documented information; f) be communicated within the organization; and g) be available to interested parties, as appropriate."* (`5.2`)
- **Cómo nace cada sección:**
  - `4.1 Objetivos y medición` → **`5.2 b)`** y marco de `6.2`.
  - `4.2 Requisitos para la seguridad de la información` → **`5.2 c)`**.
  - `4.5 Responsabilidades` → **`5.3 a)–b)`** y **`A.6.1.1`** (quién asegura conformidad con ISO 27001, quién reporta desempeño a alta dirección, propietarios de activos `A.8.1.2`, reporte de incidentes `A.16.1.2`, comunicación `7.4`).
  - `4.6 Comunicación de la Política` → **`5.2 f)–g)`** y **`A.5.1.1`**.
  - `5. Apoyo para la implementación del SGSI` → **`5.1 c)`**, **`5.2 d)`** y **`7.1`**.
  - `6. Validez y gestión de documentos` (revisión al menos anual) → **`A.5.1.2`**.

#### Carpeta `05_` — Metodología y Apéndices 1, 2 y 3 de Riesgos (`Cláusulas 6.1.2, 6.1.3, 8.2, 8.3`)
- **Cita literal de `ISO-IEC-27001-2013.md` (`6.1.2`, `6.1.3`, `8.2`, `8.3`):**
  > *"The organization shall retain documented information about the information security risk assessment process."* (`6.1.2`)  
  > *"The organization shall retain documented information about the information security risk treatment process."* (`6.1.3`)  
  > *"The organization shall retain documented information of the results of the information security risk assessments."* (`8.2`)  
  > *"The organization shall retain documented information of the results of the information security risk treatment."* (`8.3`)
- **Cómo nace cada archivo:**
  - `Metodologia_de_evaluacion_y_tratamiento_de_riesgos_ES.md`: `3.1.2` (activos/amenazas/vulnerabilidades → `6.1.2 c) 1)`), `3.1.3` (propietarios de riesgos → `6.1.2 c) 2)`), `3.1.4` (escalas 0–2 de consecuencia y probabilidad + suma → `6.1.2 a) 2)` y `6.1.2 d) 1)–3)`), `3.2` (criterios de aceptación `0–2` vs `3–4` → `6.1.2 a) 1)` y `6.1.2 e)`), `3.3` (4 opciones de tratamiento + selección de controles del Anexo A + riesgo residual → `6.1.3 a)–c)`), `3.4` (revisión anual o ante cambios significativos → `8.2`).
  - `Apendice_1_Cuadro_de_evaluacion_de_riesgos_ES.md`: registro tabular de `6.1.2 c)–e)` y `8.2` con fórmula automática `=IF(H4<>"",G4+H4," ")` y catálogos de soporte (`Categorías`, `Amenazas`, `Vulnerabilidades`).
  - `Apendice_2_Cuadro_de_tratamiento_de_riesgos_ES.md`: registro tabular de `6.1.3 a)–c)` y `8.3` con niveles antes/después del tratamiento (`=L5+M5`), hoja `Opciones` (`6.1.3 a)`) y hoja `Controles` con los 114 controles del Anexo A (`6.1.3 c)`).
  - `Apendice_3_Informe_sobre_evaluacion_y_tratamiento_ES.md`: informe ejecutivo que consolida resultados de `8.2` y `8.3` (alcance, período, participantes, metodología aplicada y documentos generados).

#### Carpeta `06_` — Declaración de Aplicabilidad (`Cláusula 6.1.3 c), d), f)` + `Anexo A` completo)
- **Cita literal de `ISO-IEC-27001-2013.md` (`6.1.3 d)` y `6.1.3 f)`):**
  > *"d) produce a Statement of Applicability that contains the necessary controls (see 6.1.3 b) and c)) and justification for inclusions, whether they are implemented or not, and the justification for exclusions of controls from Annex A;"*  
  > *"f) obtain risk owners' approval of the information security risk treatment plan and acceptance of the residual information security risks."*
- **Cómo nace cada sección:**
  - `3. Aplicabilidad de los controles`: tabla de **164 filas** con los **114 controles `A.5.1.1`–`A.18.2.3`** y columnas exactas para cada exigencia de `6.1.3 d)`: `Aplicabilidad (SÍ/NO)`, `Justificación de elección/no elección`, `Objetivos del control` (`6.2`), `Método de implementación` y `Estado` (implementado o no).
  - `4. Aceptación de los riesgos residuales`: incorpora el cuadro de aprobación formal exigido por **`6.1.3 f)`**.

#### Carpeta `07_` — Plan de Tratamiento del Riesgo (`Cláusula 6.1.3 e)–f)`, `6.2 f)–j)`, `8.3`)
- **Cita literal de `ISO-IEC-27001-2013.md` (`6.1.3 e)–f)` y `6.2 f)–j)`):**
  > *"e) formulate an information security risk treatment plan; and f) obtain risk owners' approval of the information security risk treatment plan..."* (`6.1.3`)  
  > *"When planning how to achieve its information security objectives, the organization shall determine: f) what will be done; g) what resources will be required; h) who will be responsible; i) when it will be completed; and j) how the results will be evaluated."* (`6.2`)
- **Cómo nace la tabla de 7 columnas:** Cada columna mapea 1:1 con `6.2 f)–j)` + `6.1.3 e)` + `8.3`:
  1. *Descripción de actividades* (`6.2 f)`)
  2. *Recursos generales y financieros necesarios* (`6.2 g)`, `7.1`)
  3. *Persona responsable* (`6.2 h)`)
  4. *Plazos de inicio y finalización* (`6.2 i)`)
  5. *Programas de capacitación y concienciación* (`7.2`, `7.3` — buena práctica)
  6. *Método para evaluación de resultados* (`6.2 j)`, `9.1`)
  7. *Estado* (`8.3`, seguimiento mensual)
  + Bloque de aprobación/firma al pie (`6.1.3 f)`).

#### Carpeta `09_` — Plan de Capacitación y Concienciación (`Cláusulas 7.2, 7.3` + `A.7.2.2`)
- **Cita literal de `ISO-IEC-27001-2013.md` (`7.2`, `7.3`, `A.7.2.2`):**
  > *"The organization shall: a) determine the necessary competence...; b) ensure that these persons are competent...; c) where applicable, take actions to acquire the necessary competence, and evaluate the effectiveness of the actions taken; and d) retain appropriate documented information as evidence of competence."* (`7.2`)  
  > *"Persons doing work under the organization's control shall be aware of: a) the information security policy; b) their contribution...; c) the implications of not conforming..."* (`7.3`)
- **Cómo nace cada tabla:**
  - **Tabla 1 (6 columnas):** *Cargo/nombre* + *Conocimientos necesarios* (`7.2 a)`) → *Capacitación necesaria* (`7.2 c)`) → *Registro de implementación* (`7.2 d)`) → *¿Se lograron objetivos?* (`7.2 c)` eficacia) → *Conocimientos/experiencia logrados* (`7.2 b), d)`).
  - **Tabla 2 (Calendario Enero–Diciembre):** Programa anual de concienciación (10 métodos) cubriendo **`7.3 a)–c)`** y **`A.7.2.2`**.

#### Carpeta `10_` — Auditoría Interna y Apéndices 1, 2 y 3 (`Cláusula 9.2`)
- **Cita literal de `ISO-IEC-27001-2013.md` (`9.2`):**
  > *"The organization shall: c) plan, establish, implement and maintain an audit programme(s), including the frequency, methods, responsibilities, planning requirements and reporting...; d) define the audit criteria and scope for each audit; e) select auditors and conduct audits that ensure objectivity and the impartiality...; f) ensure that the results of the audits are reported to relevant management; and g) retain documented information as evidence of the audit programme(s) and the audit results."*
- **Cómo nace cada archivo:**
  - `Procedimiento_para_auditoria_interna_ES.md`: `3.1` (`9.2 a)–b)`), `3.2` (`9.2 c)–d)`), `3.3` (`9.2 e)` objetividad e imparcialidad), `3.4` (`9.2 f)`), `4.` retención (`9.2 g)`).
  - `Apendice_1_Programa_anual_de_auditoria_interna_ES.md`: evidencia obligatoria del **programa de auditoría** (`9.2 c), d), e), g)`).
  - `Apendice_2_Informe_de_auditoria_interna_ES.md`: evidencia obligatoria de los **resultados de auditoría** (`9.2 d), f), g)`), incluyendo referencia cruzada con formularios de acciones correctivas (`10.1`).
  - `Apendice_3_Lista_de_apoyo_auditoria_interna_ES.md`: checklist pregunta-a-pregunta de todas las cláusulas `4–10` y los 114 controles `A.5.1.1`–`A.18.2.3` (`9.2 a) 2)`).

#### Carpeta `11_` — Minutas de Revisión por Parte de la Dirección (`Cláusula 9.3`)
- **Cita literal de `ISO-IEC-27001-2013.md` (`9.3`):**
  > *"The management review shall include consideration of: a) the status of actions from previous management reviews; b) changes in external and internal issues...; c) feedback on the information security performance, including trends in: 1) nonconformities and corrective actions; 2) monitoring and measurement results; 3) audit results; and 4) fulfilment of information security objectives; d) feedback from interested parties; e) results of risk assessment and status of risk treatment plan; and f) opportunities for continual improvement. ... The organization shall retain documented information as evidence of the results of management reviews."*
- **Cómo nace la lista exacta de entradas y salidas:**
  - **Entradas 1–9** de la plantilla replican los incisos **`9.3 a)`–`9.3 f)`** (Ítem 7 = `9.3 a)`, Ítem 8 = `9.3 b)`, Ítem 5 = `9.3 c) 1)`, Ítem 6 = `9.3 c) 2)` y `4)`, Ítem 1 = `9.3 c) 3)`, Ítem 2 = `9.3 d)`, Ítem 4 = `9.3 e)`, Ítems 3 y 9 = `9.3 f)`). *(Ítems 10–11 provienen de ISO 22301 — continuidad del negocio).*
  - **Decisiones 1–8** cubren las **salidas obligatorias de `9.3`** (oportunidades de mejora continua y necesidades de cambios al SGSI, recursos y presupuesto).

#### Carpeta `12_` — Medidas Correctivas y Formulario (`Cláusula 10.1`)
- **Cita literal de `ISO-IEC-27001-2013.md` (`10.1`):**
  > *"a) react to the nonconformity... control and correct it; deal with the consequences; b) evaluate the need for action to eliminate the causes... by: 1) reviewing the nonconformity; 2) determining the causes; 3) determining if similar nonconformities exist...; c) implement any action needed; d) review the effectiveness of any corrective action taken; e) make changes to the ISMS, if necessary. ... retain documented information as evidence of: f) the nature of the nonconformities and any subsequent actions taken, and g) the results of any corrective action."*
- **Cómo nace cada fila del Formulario (`12_`):**
  - `Procedimiento_para_medidas_correctivas_ES.md`: `3.1` (`10.1 a)` corrección), `3.2` (`10.1 b)` medidas correctivas), `3.3` tabla de 9 pasos que reproduce uno a uno `10.1 b) 1)–3)`, `c)`, `d)` y `e)`.
  - `Apendice_Formulario_para_medidas_correctivas_ES.md`: cada fila del formulario HTML refleja un inciso literal de `10.1`: *Descripción NC* (`10.1 f)`), *Causa* (`10.1 b) 2)`), *¿Existe NC similar?* (`10.1 b) 3)`), *¿Es necesario tomar medidas? SÍ–NO* (`10.1 b)`), *Medida a implementar* (`10.1 c)`), *Efectividad revisada el* (`10.1 d)`, `g)`), *Cambios al documento* (`10.1 e)`).

---

## 4. Vista 2: Mapeo inverso Norma → Plantillas (Cláusulas 4–10 y Anexo A) y Brechas

### 4.1 Cobertura de todas las cláusulas `4` a `10` de ISO/IEC 27001:2013

| Cláusula | Requisito ISO/IEC 27001:2013 | ¿Exige info. documentada obligatoria? | Plantilla(s) que lo cubren | Estado |
| --- | --- | :---: | --- | --- |
| **4.1** | Comprensión de la organización y su contexto (cuestiones internas/externas) | No explícita | Mencionado solo en revisión (`11_` ítem 8) e implícito en `03_` | **BRECHA PARCIAL** *(conviene documento/matriz de contexto FODA/PESTEL o añadir sección en `03_`)* |
| **4.2** | Partes interesadas y sus requisitos | No en `4.2` *(Sí en `A.18.1.1`)* | `02_` Procedimiento + Lista de requisitos | **Cubierto** |
| **4.3** | Alcance del SGSI | **SÍ (Documento)** | `03_` Documento sobre el alcance del SGSI | **Cubierto** |
| **4.4** | Establecer, implementar, mantener y mejorar el SGSI | — (integrador) | Todo el kit (`00_`–`12_`) + Diagrama | **Cubierto** |
| **5.1** | Liderazgo y compromiso | No | `04_` Sec. 5 (apoyo), `01_` Plan proyecto, `11_` Minutas | **Cubierto** |
| **5.2** | Política de seguridad de la información | **SÍ (Documento)** | `04_` Política de seguridad de la información | **Cubierto** |
| **5.3** | Roles, responsabilidades y autoridades | No | `04_` Sec. 4.5, `01_` Sec. 3.4, `06_` (`A.6.1.1`) | **Cubierto** |
| **6.1.1** | Acciones para abordar riesgos y oportunidades generales | No | Cubierto parcialmente por `05_` (enfocado en riesgos de activos) | **BRECHA PARCIAL** *(oportunidades y riesgos estratégicos del SGSI)* |
| **6.1.2** | Proceso de evaluación de riesgos | **SÍ (Documento)** | `05_` Metodología de evaluación y tratamiento | **Cubierto** |
| **6.1.3 a)–c)** | Proceso de tratamiento de riesgos | **SÍ (Documento)** | `05_` Metodología + Apéndice 2 (`Opciones` y `Controles`) | **Cubierto** |
| **6.1.3 d)** | Declaración de Aplicabilidad (SoA) | **SÍ (Documento)** | `06_` Declaración de aplicabilidad | **Cubierto** |
| **6.1.3 e)–f)** | Plan de tratamiento del riesgo y aceptación de riesgos residuales | **SÍ (Documento/Aprobación)** | `07_` Plan de tratamiento del riesgo + `06_` Sec. 4 | **Cubierto** |
| **6.2** | Objetivos de seguridad de la información y planificación para lograrlos | **SÍ (Documento)** | `04_` Sec. 4.1 *(objetivos generales)* + `06_` col. *Objetivos del control* + `07_` *(planificación `f–j`)* | **BRECHA PARCIAL** *(falta matriz/documento dedicado de objetivos medibles KPI/metas por función y nivel)* |
| **7.1** | Recursos | No | `01_` (presupuesto/equipo), `04_` Sec. 5, `07_` col. recursos, `11_` decisiones 5–6 | **Cubierto** |
| **7.2** | Competencia (y evidencia) | **SÍ (Registro — `7.2 d)`)** | `09_` Plan de capacitación y concienciación (Tabla 1) | **Cubierto** |
| **7.3** | Concienciación | No | `09_` Plan de capacitación y concienciación (Tabla 2) | **Cubierto** |
| **7.4** | Comunicación (qué, cuándo, a quién, quién, cómo) | No | Apenas delegado en 1 línea en `04_` Sec. 4.5 | **BRECHA** *(no hay matriz/plan de comunicación interna y externa)* |
| **7.5.1–7.5.3** | Información documentada (creación, actualización, control, externos) | **SÍ (Control obligatorio)** | `00_` Procedimiento control doc./registros + `Plantilla_en_blanco` | **Cubierto** |
| **8.1** | Planificación y control operacional (y cambios / tercerizados) | **SÍ (Registros operacionales)** | Solo cubierto parcialmente vía `07_` y procedimientos de soporte | **BRECHA** *(faltan procedimientos operativos del SGSI y control de cambios `A.12.1.1`/`A.12.1.2`)* |
| **8.2** | Resultados de la evaluación de riesgos | **SÍ (Registro)** | `05_` Apéndice 1 (Cuadro evaluación) + Apéndice 3 (Informe) | **Cubierto** |
| **8.3** | Resultados del tratamiento de riesgos | **SÍ (Registro)** | `05_` Apéndice 2 (Cuadro tratamiento) + Apéndice 3 + `07_` col. Estado | **Cubierto** |
| **9.1** | Seguimiento, medición, análisis y evaluación (y resultados) | **SÍ (Registro obligatorio)** | Mencionado en `04_` Sec. 4.1 y `11_` ítem 6, pero **sin plantilla propia** | **BRECHA CRÍTICA** *(falta Procedimiento/Matriz de KPIs y Registro de resultados de medición)* |
| **9.2** | Auditoría interna (programa + resultados) | **SÍ (Registros — `9.2 g)`)** | `10_` Procedimiento + Apéndice 1 (Programa) + Apéndice 2 (Informe) + Apéndice 3 (Checklist) | **Cubierto** |
| **9.3** | Revisión por la dirección (resultados) | **SÍ (Registro)** | `11_` Minutas de revisión por parte de la dirección | **Cubierto** |
| **10.1** | No conformidad y acción correctiva (evidencia NC + resultados) | **SÍ (Registros — `10.1 f)–g)`)** | `12_` Procedimiento + Apéndice Formulario medidas correctivas | **Cubierto** |
| **10.2** | Mejora continua | No | Evidenciada vía `11_` (decisiones mejora) y `12_` (acciones correctivas) | **Cubierto** |

---

### 4.2 Cobertura y brechas de documentos operativos del Anexo A (`Table A.1`)

Este paquete cubre casi por completo el **núcleo de gestión (Cláusulas `4–10`)**, pero **no incluye las políticas y procedimientos operativos específicos de los 114 controles del Anexo A** (salvo `A.5.1.1`/`A.5.1.2` en `04_`, `A.7.2.2` en `09_`, `A.18.1.1` en `02_` y `A.18.1.3` en `00_`).

De hecho, la propia plantilla `06_Declaracion_de_aplicabilidad_ES.md` (columna *Método de implementación*) y la `04_Politica_de_seguridad_de_la_informacion_ES.md` referencian entre corchetes `[...]` los documentos faltantes que suelen corresponder a la **carpeta `08_` ausente en el ZIP** (en el kit completo de Advisera/EPPS, la fase `08_` agrupa precisamente las **Políticas y Procedimientos de implementación de controles del Anexo A**):

| Control(es) Anexo A | Documento exigido por ISO/IEC 27001:2013 (si el control aplica en la SoA) | Estado en el kit actual |
| --- | --- | --- |
| **`A.6.2.1`, `A.6.2.2`** | Política sobre dispositivos móviles, BYOD y teletrabajo | **Faltante** *(referenciada en `06_`)* |
| **`A.7.1.2`, `A.13.2.4`** | Acuerdos de confidencialidad (NDA) y cláusulas de empleo | **Faltante** *(referenciada en `06_`)* |
| **`A.8.1.1`–`A.8.1.3`** | Inventario de activos y Política de uso aceptable | **Faltante** *(en `05_` solo hay catálogo genérico de categorías, no inventario real)* |
| **`A.8.2.1`–`A.8.2.3`, `A.8.3.1`–`A.8.3.2`** | Política de clasificación, etiquetado y manejo de información/medios | **Faltante** *(referenciada en `00_` Sec. 3.3.2 y 4)* |
| **`A.9.1.1`–`A.9.4.3`** | Política de control de acceso y gestión de usuarios/contraseñas | **Faltante** *(referenciada en `06_`)* |
| **`A.10.1.1`, `A.10.1.2`** | Política de uso de controles criptográficos y gestión de claves | **Faltante** |
| **`A.11.1`–`A.11.2.9`** | Política de seguridad física y política de escritorio/pantalla limpios | **Faltante** |
| **`A.12.1.1`, `A.12.1.2`, `A.12.3.1`, `A.12.4.1`** | Procedimientos operativos documentados, gestión de cambios, copias de seguridad y registros de eventos (*logs*) | **Faltante** *(también requerido por `8.1`)* |
| **`A.13.2.1`** | Políticas y procedimientos de transferencia de información | **Faltante** |
| **`A.14.2.1`, `A.14.2.2`, `A.14.2.5`** | Política de desarrollo seguro, control de cambios de sistema y principios de ingeniería segura | **Faltante** |
| **`A.15.1.1`, `A.15.1.2`** | Política de seguridad de la información para relaciones con proveedores | **Faltante** *(referenciada en `05_` Sec. 2 y 3.3)* |
| **`A.16.1.1`–`A.16.1.7`** | Procedimiento de gestión de incidentes de seguridad y recolección de evidencia | **Faltante** *(referenciada en `04_` Sec. 2 y `12_` Sec. 2)* |
| **`A.17.1.1`–`A.17.1.3`** | Política/Plan de continuidad de la seguridad de la información (o continuidad del negocio) | **Faltante** *(referenciada en `04_` Sec. 2 y 4.4)* |

---

## 5. Resumen ejecutivo de hallazgos y brechas prioritarias

1. **Trazabilidad confirmada:** El paquete de 22 plantillas cubre **12 de los 15 requisitos de información documentada obligatoria** de las cláusulas `4–10` de **ISO/IEC 27001:2013**, siguiendo fielmente su estructura Annex SL y sus 114 controles del Anexo A.
2. **Por qué falta la carpeta `08_` en el ZIP:** En la secuencia del diagrama de implementación (Paso 10: *Implementar todos los controles requeridos*), la carpeta `08_` corresponde a las **políticas y procedimientos específicos de los controles del Anexo A** (acceso, activos, clasificación, incidentes, proveedores, backup, desarrollo seguro, etc.), que no venían incluidos en este ZIP parcial.
3. **Brechas obligatorias de Cláusulas `4–10` a completar para una auditoría de certificación:**
   - **Crítica (`9.1`):** Crear plantilla de *Procedimiento/Matriz de Seguimiento y Medición (KPIs)* y su *Registro de Resultados de Medición* (obligatorio por `9.1`: *"retain appropriate documented information as evidence of the monitoring and measurement results"*).
   - **Alta (`6.2`):** Formalizar un *Registro de Objetivos de Seguridad de la Información* cuantificables por función/nivel (actualmente solo hay una frase general en `04_` y una columna en `06_`).
   - **Alta (`8.1` + Anexo A):** Incorporar procedimientos operativos clave según los controles declarados aplicables en `06_` (como mínimo: *Gestión de Incidentes `A.16.1`*, *Control de Acceso `A.9.1.1`*, *Inventario y Clasificación de Activos `A.8.1`/`A.8.2`*, *Backups y Logs `A.12.3`/`A.12.4`* y *Proveedores `A.15.1.1`*).
   - **Media (`4.1` y `7.4`):** Añadir una sección o matriz de *Contexto Interno/Externo* (`4.1`) y una *Matriz de Comunicación Interna y Externa* (`7.4`).
