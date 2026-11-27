> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c2]**

**[nombre de la organización]**

# PROCEDIMIENTO PARA CONTEXTO E IDENTIFICACIÓN DE REQUISITOS DEL PIMS[^c1]

| Campo | Valor |
| --- | --- |
| Código[^c3]: |  |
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
- [3. Comprensión de la organización, contexto, cambio climático y roles PIMS (Cl. 4.1)](#3-comprensión-de-la-organización-contexto-cambio-climático-y-roles-pims-cl-41)
  - [3.1. Cuestiones externas e internas](#31-cuestiones-externas-e-internas)
  - [3.2. Evaluación de relevancia del cambio climático](#32-evaluación-de-relevancia-del-cambio-climático)
  - [3.3. Determinación del rol o roles PIMS (PII Controller / Joint PII Controller / PII Processor)](#33-determinación-del-rol-o-roles-pims-pii-controller--joint-pii-controller--pii-processor)
- [4. Identificación de partes interesadas y requisitos de privacidad (Cl. 4.2 y A.3.13)](#4-identificación-de-partes-interesadas-y-requisitos-de-privacidad-cl-42-y-a313)
- [5. Revisión, actualización y evaluación del cumplimiento](#5-revisión-actualización-y-evaluación-del-cumplimiento)
- [6. Gestión de registros guardados en base a este documento](#6-gestión-de-registros-guardados-en-base-a-este-documento)
- [7. Validez y gestión de documentos](#7-validez-y-gestión-de-documentos)
- [8. Apéndices](#8-apéndices)

---

## 1. Objetivo, alcance y usuarios

El objetivo del presente documento es establecer el proceso sistemático para determinar el contexto interno y externo de `[nombre de la organización]`, evaluar la relevancia del cambio climático, determinar su rol o roles en el tratamiento de PII (`4.1`), e identificar a las partes interesadas relevantes y los requisitos legales, normativos, contractuales y de otra índole relacionados con la privacidad y la protección de PII (`4.2`, `A.3.13`).

Este documento se aplica a todo el Sistema de Gestión de Información de Privacidad (PIMS / SGIP) de `[nombre de la organización]`.

Los usuarios de este documento son la `[alta dirección]`, el `[Delegado de Protección de Datos / DPO]`, el equipo legal/de cumplimiento y todos los empleados y responsables de procesos de tratamiento de PII de `[nombre de la organización]`.

## 2. Documentos de referencia

- Norma ISO/IEC 27701:2025, cláusulas `4.1` (Comprensión de la organización y su contexto), `4.2` (Comprensión de las necesidades y expectativas de las partes interesadas) y `9.3.2 b)–c)`
- Norma ISO/IEC 27701:2025, control `A.3.13` (Requisitos legales, estatutarios, reglamentarios y contractuales pertinentes para la seguridad de la información relacionada con el tratamiento de PII)
- Política de Privacidad de `[nombre de la organización]`
- Documento sobre el alcance del PIMS

## 3. Comprensión de la organización, contexto, cambio climático y roles PIMS (Cl. 4.1)

### 3.1. Cuestiones externas e internas

El `[cargo / Delegado de Protección de Datos / DPO]` junto con `[alta dirección / propietarios de procesos]` debe identificar y documentar las cuestiones externas e internas pertinentes para el propósito de `[nombre de la organización]` y que afectan su capacidad para lograr los resultados previstos del PIMS (`4.1`), incluyendo como mínimo:

- Legislación y normativa aplicable de protección de datos y privacidad.
- Decisiones judiciales y resoluciones o guías de autoridades de supervisión competentes.
- Obligaciones contractuales con clientes, corresponsables, encargados y subencargados.
- Contexto organizacional, estructura de gobernanza, cultura, políticas, procedimientos y capacidades tecnológicas.

### 3.2. Evaluación de relevancia del cambio climático

En cumplimiento obligatorio de la cláusula `4.1` de ISO/IEC 27701:2025, `[nombre de la organización]` debe determinar y documentar explícitamente si el **cambio climático** es una cuestión relevante para su PIMS (por ejemplo, respecto a la resiliencia física de centros de datos con PII, continuidad operativa de servicios de privacidad, requisitos regulatorios de sostenibilidad asociados a infraestructura o expectativas de partes interesadas). La evaluación y su justificación deben registrarse en el *Apéndice 1*.

### 3.3. Determinación del rol o roles PIMS (PII Controller / Joint PII Controller / PII Processor)

Conforme a `4.1`, `[nombre de la organización]` debe determinar para cada actividad o conjunto de actividades de tratamiento de PII si actúa como:

- **Responsable del tratamiento (*PII Controller*)**, incluido **Corresponsable del tratamiento (*Joint PII Controller*)**, cuando determina los fines y medios del tratamiento de PII (individualmente o de forma conjunta); o
- **Encargado del tratamiento (*PII Processor*)**, cuando trata PII por cuenta y siguiendo instrucciones documentadas de un cliente (*PII Controller*) o de otro *PII Processor*.

Cuando `[nombre de la organización]` actúe en **ambos roles**, deberá determinar y documentar roles separados para cada instancia de tratamiento, aplicando conjuntos de controles separados del Anexo A (`Tabla A.1` para *PII Controller*, `Tabla A.2` para *PII Processor* y `Tabla A.3` para ambos) en el *Apéndice 1* y en la Declaración de Aplicabilidad (`6.1.3 e)`).

## 4. Identificación de partes interesadas y requisitos de privacidad (Cl. 4.2 y A.3.13)

El `[cargo / Delegado de Protección de Datos / DPO]` es responsable de determinar (`4.2`):

1. **Las partes interesadas relevantes para el PIMS**, incluyendo obligatoriamente a las partes con intereses o responsabilidades asociados al tratamiento de PII y, en particular, a los **titulares de PII (*PII principals*)** (consumidores, clientes finales, empleados, candidatos, proveedores personas físicas, visitantes, etc.), así como a autoridades de supervisión, clientes (conforme al rol aplicable según `4.2`), otros responsables/corresponsables, encargados y subencargados del tratamiento.
2. **Los requisitos pertinentes de dichas partes interesadas** (legales, reglamentarios, estatutarios, contractuales —incluidos acuerdos de encargo de tratamiento / DPA—, estándares de certificación y guías sectoriales).
3. **Qué requisitos serán abordados a través del PIMS** y quién es la persona responsable de su cumplimiento.

Todos los elementos identificados deben documentarse en el *Apéndice 2: Lista de requisitos legales de privacidad y partes interesadas* y publicarse en `[ubicación en Intranet / repositorio PIMS]`[^c4]. Todo empleado de `[nombre de la organización]` debe informar de inmediato a `[cargo / DPO]` si identifica un nuevo requisito legal, regulatorio o contractual aplicable al tratamiento de PII.

## 5. Revisión, actualización y evaluación del cumplimiento

El `[cargo / Delegado de Protección de Datos / DPO]` es responsable de revisar la matriz de contexto, roles y cambio climático (*Apéndice 1*) y la lista de requisitos legales y partes interesadas (*Apéndice 2*) al menos cada `[6 meses]`[^c5] o cada vez que ocurran cambios normativos, organizacionales, tecnológicos o de modelo de negocio relevantes. Cualquier cambio relevante debe notificarse a las partes interesadas pertinentes y presentarse como entrada en la Revisión por parte de la dirección (`9.3.2 b)` y `9.3.2 c)`).

El `[cargo / Delegado de Protección de Datos / DPO]`[^c6] debe evaluar la conformidad del PIMS respecto de los requisitos legales, normativos y contractuales aplicables al menos `[una vez al año]` (`A.3.13`, `A.3.16`).

## 6. Gestión de registros guardados en base a este documento

| Nombre del registro | Ubicación de archivo | Persona responsable del archivo | Controles para la protección del registro | Tiempo de retención |
| --- | --- | --- | --- | --- |
| Matriz de contexto, roles PIMS y cambio climático (*Apéndice 1*) | `[Intranet / repositorio PIMS]`[^c7] | `[cargo / DPO]` | Solo `[cargo / DPO]` tiene permisos de edición; acceso controlado (`A.3.9`) y respaldo (`A.3.24`). | `[3 años para versiones anteriores]` |
| Lista de requisitos legales de privacidad y partes interesadas (*Apéndice 2*) | `[Intranet / repositorio PIMS]` | `[cargo / DPO]` | Solo `[cargo / DPO]` tiene permisos de edición; control de versiones (`7.5.3`) y protección (`A.3.14`). | `[3 años para versiones anteriores]` |

## 7. Validez y gestión de documentos

Este documento es válido hasta el `[fecha]`.

El propietario de este documento es el `[cargo / Delegado de Protección de Datos / DPO]`, que debe verificar, y si es necesario actualizar, el documento por lo menos una vez al año.

Al evaluar la efectividad y adecuación de este documento, es necesario tener en cuenta los siguientes criterios:

- Cantidad de obligaciones legales, normativas o contractuales de privacidad existentes que no fueron identificadas oportunamente.
- Cantidad o monto de sanciones, multas o reclamaciones derivadas del incumplimiento de requisitos de protección de PII.
- Exactitud en la asignación de roles (*PII Controller* / *PII Processor*) por actividad de tratamiento.

## 8. Apéndices

- *Apéndice 1*: Matriz de contexto, roles PIMS y cambio climático
- *Apéndice 2*: Lista de requisitos legales de privacidad y partes interesadas

`[cargo]`

`[nombre]`

_________________________

`[firma]`[^c8]

---
> **Pie de página:** `Procedimiento para contexto e identificación de requisitos del PIMS` | `ver. [versión] del [fecha]` | `Página X de Y`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Este procedimiento cubre simultáneamente las cláusulas `4.1`, `4.2` y el control `A.3.13` de ISO/IEC 27701:2025 (2.ª edición).
[^c2]: **Marco Marquez:** Se deben completar todos los campos marcados con corchetes `[ ]`.
[^c3]: **Marco Marquez:** El sistema de codificación debe coincidir con el vigente en la organización; si no existe, puede eliminarse esta línea.
[^c4]: **Marco Marquez:** Indicar cómo y dónde se publicarán las listas para que estén disponibles para el personal con responsabilidades en el PIMS.
[^c5]: **Marco Marquez:** Ajustar la periodicidad según la volatilidad regulatoria del sector y jurisdicciones donde opera la organización.
[^c6]: **Marco Marquez:** Esta evaluación periódica de cumplimiento también puede coordinarse con el equipo jurídico o realizarse como parte de la auditoría interna (`9.2`).
[^c7]: **Marco Marquez:** Modificar la ubicación según la infraestructura documental de la organización.
[^c8]: **Marco Marquez:** Solo es necesario si el Procedimiento para control de documentos y registros del PIMS establece firma en documentos impresos.
[^c9]: **Marco Marquez:** Reemplace por el nombre oficial de la organización.
[^c10]: **Marco Marquez:** Generalmente el Oficial de Privacidad / DPO junto con el área legal y responsables de procesos.
[^c11]: **Marco Marquez:** Requisito obligatorio incorporado en ISO/IEC 27701:2025 (4.1): determine si el cambio climático es una cuestión pertinente para su PIMS.
[^c12]: **Marco Marquez:** La organización debe determinar si actúa como Responsable, Encargado o ambos; esta decisión define qué controles del Anexo A aplican.
[^c13]: **Marco Marquez:** Incluya titulares de PII (clientes, empleados, estudiantes, pacientes), autoridades de supervisión, proveedores encargados y socios.
[^c14]: **Marco Marquez:** Revise además ante cambios normativos relevantes, nuevos productos/servicios o incidentes de privacidad.
[^c15]: **Marco Marquez:** Incluya firma únicamente si la política documental interna lo requiere.
