> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c3]**

**[nombre de la organización]**

# METODOLOGÍA DE EVALUACIÓN Y TRATAMIENTO DE RIESGOS DE PRIVACIDAD (PIMS)[^c1][^c2]

| Campo | Valor |
| --- | --- |
| Código[^c4]: |  |
| Versión: |  |
| Fecha de la versión: |  |
| Creado por: |  |
| Aprobado por: |  |
| Nivel de confidencialidad: |  |

---

## Historial de modificaciones

| **Fecha** | **Versión** | **Creado por** | **Descripción de la modificación** |
| --- | --- | --- | --- |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## Tabla de contenido

- [1. Objetivo, alcance y usuarios](#1-objetivo-alcance-y-usuarios)
- [2. Documentos de referencia](#2-documentos-de-referencia)
- [3. Metodología de evaluación y tratamiento de riesgos de privacidad](#3-metodología-de-evaluación-y-tratamiento-de-riesgos-de-privacidad)
  - [3.1. Evaluación de riesgos de privacidad (6.1.2 y 8.2)](#31-evaluación-de-riesgos-de-privacidad-612-y-82)
    - [3.1.1. Criterios y proceso de evaluación](#311-criterios-y-proceso-de-evaluación)
    - [3.1.2. Activos, procesos de PII, amenazas y vulnerabilidades](#312-activos-procesos-de-pii-amenazas-y-vulnerabilidades)
    - [3.1.3. Identificación de los propietarios de riesgos](#313-identificación-de-los-propietarios-de-riesgos)
    - [3.1.4. Consecuencias (doble impacto: organización y titulares de PII) y probabilidad](#314-consecuencias-doble-impacto-organización-y-titulares-de-pii-y-probabilidad)
  - [3.2. Criterios para la aceptación de riesgos](#32-criterios-para-la-aceptación-de-riesgos)
  - [3.3. Tratamiento de riesgos de privacidad (6.1.3 a)–h) y 8.3)](#33-tratamiento-de-riesgos-de-privacidad-613-ah-y-83)
  - [3.4. Revisiones periódicas de la evaluación y el tratamiento de riesgos](#34-revisiones-periódicas-de-la-evaluación-y-el-tratamiento-de-riesgos)
  - [3.5. Declaración de aplicabilidad y Plan de tratamiento de riesgos PIMS](#35-declaración-de-aplicabilidad-y-plan-de-tratamiento-de-riesgos-pims)
  - [3.6. Informes](#36-informes)
- [4. Gestión de registros guardados en base a este documento](#4-gestión-de-registros-guardados-en-base-a-este-documento)
- [5. Validez y gestión de documentos](#5-validez-y-gestión-de-documentos)
- [6. Apéndices](#6-apéndices)

---

## 1. Objetivo, alcance y usuarios

El objetivo del presente documento es definir la metodología para evaluar y tratar los riesgos de privacidad y seguridad de la información personal identificable (PII) en [nombre de la organización], y establecer los criterios para la aceptación de riesgos conforme a la norma **ISO/IEC 27701:2025** (2.ª edición).

La evaluación y el tratamiento de riesgos se aplican a todo el alcance del Sistema de Gestión de la Privacidad de la Información (PIMS), cubriendo los tratamientos de PII en los que [nombre de la organización] actúa como **Responsable del tratamiento (*PII Controller*)**, **Encargado del tratamiento (*PII Processor*)**, o ambos roles de manera diferenciada (cláusula 4.1), así como todos los activos, procesos, sistemas y terceros que soportan el ciclo de vida de la PII.

Los usuarios de este documento son todos los colaboradores de [nombre de la organización] que participan en la identificación, evaluación, tratamiento, aprobación y seguimiento de los riesgos de privacidad.

## 2. Documentos de referencia

- Norma **ISO/IEC 27701:2025**, cláusulas **6.1.2**, **6.1.3 a)–h)**, **8.2** y **8.3**, Anexo A (Tablas A.1, A.2 y A.3) y **Anexo B** (orientación normativa de implementación, cláusula 6.1.3 h).
- Norma **ISO/IEC 27557** (*Information security, cybersecurity and privacy protection — Application of ISO 31000:2018 for organizational privacy risk management*), referenciada en la nota de la cláusula 6.1.2.
- Política de privacidad (cláusula 5.2) y Política de seguridad de la información.
- Lista de requisitos legales, reglamentarios, contractuales y de partes interesadas aplicables al tratamiento de PII.
- Política de seguridad y privacidad para proveedores y subencargados[^c5].
- Declaración de aplicabilidad (SoA) del PIMS (Controller / Processor / Completo).

## 3. Metodología de evaluación y tratamiento de riesgos de privacidad[^c6]

### 3.1. Evaluación de riesgos de privacidad (6.1.2 y 8.2)

#### 3.1.1. Criterios y proceso de evaluación

El proceso de evaluación de riesgos de privacidad garantiza que evaluaciones repetidas produzcan resultados **consistentes, válidos y comparables** (cláusula 6.1.2 b)). Se implementa mediante el **Cuadro de evaluación de riesgos PIMS** (Apéndice 1), tomando en consideración los lineamientos complementarios de **ISO/IEC 27557**.

El proceso es coordinado por [cargo responsable del PIMS]; la identificación de procesos de PII, activos, amenazas y vulnerabilidades la realizan los propietarios de activos y procesos de tratamiento, y la valoración de consecuencias (para la organización y para los titulares de PII) y probabilidad la realizan los propietarios de riesgos[^c7].

#### 3.1.2. Activos, procesos de PII, amenazas y vulnerabilidades

El primer paso consiste en identificar todos los activos y procesos de tratamiento de PII dentro del alcance del PIMS (bases de datos, aplicaciones, documentación física o electrónica, personal, equipamiento TI, infraestructura, canales de transmisión y servicios tercerizados o subencargados)[^c8], determinando para cada uno el **rol aplicable** (*PII Controller*, *PII Processor* o *Común*), las categorías de PII tratadas y su propietario.

A continuación, se identifican las amenazas de privacidad y seguridad y las vulnerabilidades asociadas utilizando los catálogos del Apéndice 1. Cada activo o proceso de PII puede asociarse a múltiples amenazas y vulnerabilidades, incluyendo riesgos derivados de recopilación excesiva, ausencia de base legal, incumplimiento de derechos de titulares, transferencias internacionales o brechas de seguridad.

#### 3.1.3. Identificación de los propietarios de riesgos

Para cada riesgo identificado se designa un **propietario del riesgo** (cláusula 6.1.2 c) 2)): persona o unidad organizativa con autoridad y responsabilidad para gestionar dicho riesgo[^c9].

#### 3.1.4. Consecuencias (doble impacto: organización y titulares de PII) y probabilidad

En cumplimiento obligatorio de la **cláusula 6.1.2 d) 1)** de ISO/IEC 27701:2025, para cada escenario de riesgo se evalúa el **doble impacto** potencial: las consecuencias para la **organización** y las consecuencias para los **titulares de PII (*PII principals*)**, utilizando una escala de 0 a 2 en cada dimensión:

| Nivel de consecuencia | Valor | Consecuencia para la organización | Consecuencia para los titulares de PII (*PII principals*) |
| --- | :---: | --- | --- |
| Baja consecuencia | 0 | La afectación a la privacidad o seguridad de la PII no genera impacto significativo en finanzas, operaciones, obligaciones legales/contractuales ni reputación de la organización. | Sin perjuicio o molestia mínima para los titulares de PII; no afecta derechos, libertades, patrimonio, integridad ni confidencialidad de datos sensibles. |
| Consecuencia moderada | 1 | Genera costos operativos o remediación moderados, sanciones menores o afectación limitada a obligaciones contractuales o imagen institucional. | Afectación temporal o reversible para los titulares de PII (inconvenientes administrativos, exposición limitada de datos de contacto, retraso en ejercicio de derechos). |
| Alta consecuencia | 2 | Consecuencias graves e inmediatas sobre finanzas, continuidad operativa, sanciones regulatorias severas, litigios o pérdida grave de confianza. | Daño físico, material o inmaterial significativo para los titulares de PII (usurpación de identidad, fraude financiero, discriminación, exposición de categorías especiales/sensibles, pérdida de control o imposibilidad de ejercer derechos). |

Para conservar un enfoque prudente centrado en los derechos de los titulares, la **Consecuencia Máxima** del riesgo se calcula automáticamente como:

`Consecuencia Máxima = MAX(Consecuencia Organización, Consecuencia Titulares PII)`

Posteriormente se evalúa la **probabilidad realista** de ocurrencia (cláusula 6.1.2 d) 2)):

| Nivel de probabilidad | Valor | Descripción |
| --- | :---: | --- |
| Baja probabilidad | 0 | Los controles de privacidad y seguridad existentes son sólidos y eficaces; no se prevén incidentes bajo condiciones normales de operación. |
| Probabilidad moderada | 1 | Los controles existentes ofrecen protección moderada; la materialización de la amenaza sobre la vulnerabilidad es posible pero poco frecuente. |
| Alta probabilidad | 2 | Los controles existentes son débiles, inexistentes o ineficaces; existe alta probabilidad de ocurrencia de incidentes o incumplimientos de privacidad. |

Al registrar estos valores en el Cuadro de evaluación de riesgos PIMS (Apéndice 1), el **Nivel de Riesgo** se calcula automáticamente sumando `Consecuencia Máxima + Probabilidad` (rango de 0 a 4). Los controles existentes deben registrarse en la columna correspondiente.

### 3.2. Criterios para la aceptación de riesgos

Conforme a la cláusula 6.1.2 a) 1) y 6.1.2 e):

- Los niveles de riesgo **0, 1 y 2** se consideran **riesgos aceptables**.
- Los niveles de riesgo **3 y 4** se consideran **riesgos no aceptables** y deben priorizarse obligatoriamente para tratamiento.

### 3.3. Tratamiento de riesgos de privacidad (6.1.3 a)–h) y 8.3)

El tratamiento de riesgos se ejecuta en el **Cuadro de tratamiento de riesgos PIMS** (Apéndice 2), trasladando todos los riesgos calificados con nivel 3 o 4. El proceso cumple secuencialmente los literales **a)–h) de la cláusula 6.1.3**:

1. **Selección de opciones de tratamiento (`6.1.3 a)`):** Para cada riesgo no aceptable se elige una o más opciones:
   - **Opción 1 — Elección e implementación de controles:** Selección de controles de privacidad y seguridad del Anexo A de ISO/IEC 27701:2025 (Tabla A.1 para *PII Controller*, Tabla A.2 para *PII Processor* y Tabla A.3 para seguridad de PII) u otros controles adicionales diseñados por la organización.
   - **Opción 2 — Transferencia o compartición contractual del riesgo:** Contratación de pólizas de ciberseguridad o cláusulas de responsabilidad en contratos con encargados/subencargados conforme a la Política para proveedores[^c10].
   - **Opción 3 — Evitar el riesgo:** Suspensión o eliminación de la actividad de tratamiento o flujo de PII que origina el riesgo.
   - **Opción 4 — Aceptación del riesgo:** Permitida únicamente cuando el costo de otras opciones supera el impacto potencial (incluyendo el impacto sobre los titulares de PII) y siempre que no contravenga requisitos legales imperativos.
2. **Determinación de controles necesarios (`6.1.3 b)`):** Identificación de todos los controles requeridos para implementar las opciones seleccionadas.
3. **Programa de seguridad de la información (`6.1.3 c)`):** La organización identifica y documenta su programa de seguridad de la información, asegurando cobertura mínima sobre los 15 dominios exigidos por 6.1.3 c): (1) gestión de riesgos de seguridad de la información, (2) políticas de seguridad de la información, (3) organización de la seguridad de la información, (4) seguridad de los recursos humanos, (5) gestión de activos, (6) control de acceso, (7) seguridad de las operaciones, (8) gestión de seguridad de redes, (9) seguridad en el desarrollo, (10) gestión de proveedores, (11) gestión de incidentes, (12) continuidad de la seguridad de la información, (13) revisiones de seguridad de la información, (14) criptografía, y (15) seguridad física y del entorno (en coherencia con la Tabla A.3 e ISO/IEC 27002).
4. **Verificación contra el Anexo A (`6.1.3 d)`):** Los controles determinados en b) y c) se comparan con el Anexo A de ISO/IEC 27701:2025 para garantizar que ningún control necesario para *PII Controller* (A.1), *PII Processor* (A.2) o seguridad (A.3) haya sido omitido.
5. **Declaración de aplicabilidad (`6.1.3 e)`):** Documentación de controles incluidos, justificación de inclusión o exclusión y estado de implementación.
6. **Plan de tratamiento y aceptación (`6.1.3 f)–g)`):** Formulación del Plan de tratamiento de riesgos de privacidad, aprobación del plan por los propietarios de riesgos y aceptación formal de los riesgos residuales.
7. **Orientación del Anexo B (`6.1.3 h)`):** Durante el diseño e implementación de cada control determinado en b) y c), se consulta y considera la orientación normativa del **Anexo B** de ISO/IEC 27701:2025.

Para cada riesgo tratado se reevalúan `Nueva Consecuencia Máxima` y `Nueva Probabilidad` en el Apéndice 2 para verificar la eficacia del tratamiento y calcular el riesgo residual.

### 3.4. Revisiones periódicas de la evaluación y el tratamiento de riesgos

Conforme a las cláusulas **8.2** y **8.3**, los propietarios de riesgos deben revisar y actualizar la evaluación y el tratamiento al menos **una vez al año** y siempre que se propongan u ocurran cambios significativos (nuevos tratamientos de PII, cambios normativos, nuevas transferencias internacionales, incorporación de subencargados, incidentes/brechas de PII o cambios tecnológicos relevantes).

### 3.5. Declaración de aplicabilidad y Plan de tratamiento de riesgos PIMS

El [cargo responsable del PIMS] elabora la **Declaración de aplicabilidad (SoA)** correspondiente al rol o roles de la organización (*Completo*, *PII Controller* y/o *PII Processor*) y prepara el **Plan de tratamiento de riesgos PIMS**. En representación de los propietarios de riesgos (o directamente cada propietario según la gobernanza interna), la [alta dirección] aprueba el Plan de tratamiento y acepta formalmente los riesgos residuales (cláusula 6.1.3 g))[^c11].

### 3.6. Informes

El [cargo responsable del PIMS] consolida los resultados de cada ciclo de evaluación y tratamiento en el **Informe sobre evaluación y tratamiento de riesgos PIMS** (Apéndice 3) y supervisa el avance del Plan de tratamiento reportando a la [alta dirección] con frecuencia [mensual/trimestral][^c12].

## 4. Gestión de registros guardados en base a este documento

| Nombre del registro | Ubicación de archivo | Persona responsable del archivo | Controles para la protección del registro | Tiempo de retención[^c13] |
| --- | --- | --- | --- | --- |
| Cuadro de evaluación de riesgos PIMS (formato Excel `.xlsx`) | [repositorio seguro del PIMS] | [cargo propietario del registro] | Control de acceso por rol; solo [cargo] puede crear o modificar entradas | Permanente / [plazo legal] |
| Cuadro de tratamiento de riesgos PIMS (formato Excel `.xlsx`) | [repositorio seguro del PIMS] | [cargo propietario del registro] | Control de acceso por rol; solo [cargo] puede crear o modificar entradas | Permanente / [plazo legal] |
| Informe sobre evaluación y tratamiento de riesgos PIMS (PDF) | [repositorio seguro del PIMS] | [cargo propietario del informe] | Archivo en formato PDF de solo lectura con respaldo | [mínimo 3 años] |
| Declaración de aplicabilidad PIMS (PDF) | [repositorio seguro del PIMS] | [cargo propietario de la SoA] | Versionado controlado; solo [cargo] realiza modificaciones | Versiones históricas [mínimo 3 años] |
| Plan de tratamiento de riesgos PIMS (DOCX/PDF) | [repositorio seguro del PIMS] | [cargo propietario del plan] | Control de cambios y acceso restringido por rol | Versiones históricas [mínimo 3 años] |

## 5. Validez y gestión de documentos

Este documento es válido hasta el [fecha].

El propietario de este documento es el [cargo], quien debe revisarlo y actualizarlo al menos una vez al año[^c14], antes de la revisión periódica de evaluación de riesgos PIMS.

Para evaluar la eficacia y adecuación de esta metodología se consideran los siguientes criterios:

- Cantidad de incidentes o brechas de PII ocurridos que no habían sido contemplados en la evaluación de riesgos.
- Cantidad de riesgos no aceptables con tratamiento incompleto o ineficaz respecto a impactos sobre titulares de PII.
- Cantidad de desviaciones en el proceso por indefinición de roles (*PII Controller* / *PII Processor*) o responsabilidades.

## 6. Apéndices

- Apéndice 1: Cuadro de evaluación de riesgos PIMS (`.xlsx` / `.md`)
- Apéndice 2: Cuadro de tratamiento de riesgos PIMS (`.xlsx` / `.md`)
- Apéndice 3: Formulario — Informe sobre evaluación y tratamiento de riesgos PIMS

[cargo]

[nombre]

_________________________

[firma]

---
> **Pie de página:** `Metodología de evaluación y tratamiento de riesgos PIMS` | `ver. [versión] del [fecha]` | `Página 1 de 1`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Esta plantilla está alineada íntegramente a las cláusulas 6.1.2, 6.1.3 a)–h), 8.2 y 8.3 de ISO/IEC 27701:2025 (2.ª edición), que integra SGSI y PIMS en un único sistema de gestión independiente.
[^c2]: **Marco Marquez:** Consulte la norma **ISO/IEC 27557** como referencia complementaria para la gestión organizacional de riesgos de privacidad.
[^c3]: **Marco Marquez:** Reemplace todos los campos delimitados entre corchetes `[ ]` con la información propia de su organización.
[^c4]: **Marco Marquez:** Ajuste el código al sistema vigente de control de documentos y registros de la organización; elimine la fila si no aplica.
[^c5]: **Marco Marquez:** Elimine o adapte la referencia si la organización gestiona los contratos con encargados/subencargados en un procedimiento distinto.
[^c6]: **Marco Marquez:** Adapte los umbrales de impacto y plazos cuando la legislación aplicable de protección de datos (p. ej., RGPD, leyes nacionales de PII) imponga criterios más estrictos.
[^c7]: **Marco Marquez:** En organizaciones medianas o pequeñas, el propietario del activo o proceso de PII puede coincidir con el propietario del riesgo.
[^c8]: **Marco Marquez:** Amplíe el catálogo del Apéndice 1 con todas las categorías de PII, sistemas, flujos transfronterizos y subencargados propios del alcance.
[^c9]: **Marco Marquez:** Asegure que ningún riesgo quede sin propietario asignado (6.1.2 c) 2)).
[^c10]: **Marco Marquez:** Cuando la organización actúe como *PII Controller*, todo *PII Processor* debe regirse por un contrato escrito conforme a A.1.2.7 y Tabla A.2.
[^c11]: **Marco Marquez:** Si la aceptación se documenta en un acta de dirección separada en lugar de la SoA, indique aquí el documento exacto de aprobación.
[^c12]: **Marco Marquez:** Recomendación base mensual o trimestral; ajústese según el apetito de riesgo y ciclo de gobierno de la organización.
[^c13]: **Marco Marquez:** Defina plazos de retención compatibles con los requisitos legales de demostración de cumplimiento (*accountability*).
[^c14]: **Marco Marquez:** Frecuencia mínima recomendada; actualice inmediatamente ante cambios de alcance o regulación.
[^c15]: **Marco Marquez:** Indique el nombre de la organización.
[^c16]: **Marco Marquez:** Diferencia clave de ISO/IEC 27701:2025: evalúe siempre el impacto tanto para la organización como para los derechos y libertades de los titulares de PII.
[^c17]: **Marco Marquez:** Defina el umbral de aceptación del riesgo aprobado por la Alta Dirección antes de iniciar la evaluación.
[^c18]: **Marco Marquez:** Puede consultar ISO/IEC 27557 como guía complementaria para la gestión de riesgos de privacidad organizacionales.
[^c19]: **Marco Marquez:** Solo si se requiere firma física o electrónica conforme al procedimiento documental.
