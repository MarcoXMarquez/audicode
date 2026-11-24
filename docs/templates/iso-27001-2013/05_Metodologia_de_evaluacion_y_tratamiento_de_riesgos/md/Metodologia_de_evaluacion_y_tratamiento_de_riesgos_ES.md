> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c3]**

**[nombre de la organización]**

# METODOLOGÍA DE EVALUACIÓN Y TRATAMIENTO DE RIESGOS[^c1][^c2]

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
| DD-MM-AAAA | 0.1 | Dejan Kosutic | Descripción básica del documento |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## Tabla de contenido

- [1. Objetivo, alcance y usuarios](#1-objetivo-alcance-y-usuarios) *(pág. 3)*
- [2. Documentos de referencia](#2-documentos-de-referencia) *(pág. 3)*
- [3. Metodología de evaluación y tratamiento de riesgos](#3-metodología-de-evaluación-y-tratamiento-de-riesgos) *(pág. 3)*
  - [3.1. Evaluación de riesgos](#31-evaluación-de-riesgos) *(pág. 3)*
    - [3.1.1. El proceso](#311-el-proceso) *(pág. 3)*
    - [3.1.2. Activos, vulnerabilidades y amenazas](#312-activos-vulnerabilidades-y-amenazas) *(pág. 3)*
    - [3.1.3. Identificación de los propietarios de riesgos](#313-identificación-de-los-propietarios-de-riesgos) *(pág. 4)*
    - [3.1.4. Consecuencias y probabilidad](#314-consecuencias-y-probabilidad) *(pág. 4)*
  - [3.2. Criterios para la aceptación de riesgos](#32-criterios-para-la-aceptación-de-riesgos) *(pág. 4)*
  - [3.3. Tratamiento del riesgo](#33-tratamiento-del-riesgo) *(pág. 4)*
  - [3.4. Revisiones periódicas de la evaluación y el tratamiento de riesgos](#34-revisiones-periódicas-de-la-evaluación-y-el-tratamiento-de-riesgos) *(pág. 5)*
  - [3.5. Declaración de aplicabilidad y Plan de tratamiento del riesgo](#35-declaración-de-aplicabilidad-y-plan-de-tratamiento-del-riesgo) *(pág. 5)*
  - [3.6. Informes](#36-informes) *(pág. 5)*
- [4. Gestión de registros guardados en base a este documento](#4-gestión-de-registros-guardados-en-base-a-este-documento) *(pág. 6)*
- [5. Validez y gestión de documentos](#5-validez-y-gestión-de-documentos) *(pág. 7)*
- [6. Apéndices](#6-apéndices) *(pág. 7)*

---

## 1. Objetivo, alcance y usuarios

El objetivo del presente documento es definir la metodología para evaluar y tratar los riesgos de la información en [nombre de la organización] y definir el nivel aceptable de riesgo según la norma ISO/IEC 27001.

La evaluación y tratamiento de riesgos se aplican a todo el alcance del Sistema de gestión de seguridad de la información (SGSI); es decir, a todos los activos que se utilizan dentro de la organización o que pueden tener un impacto sobre la seguridad de la información en el ámbito del SGSI.

Los usuarios de este documento son todos los empleados de [nombre de la organización] que participan en la evaluación y tratamiento de riesgos.

## 2. Documentos de referencia

- Norma ISO/IEC 27001, capítulos 6.1.2, 6.1.3, 8.2, y 8.3
- Política de seguridad de la información
- Lista de requisitos legales, normativos y contractuales y demás requisitos
- Política de seguridad para proveedores[^c5]
- Declaración de aplicabilidad

## 3. Metodología de evaluación y tratamiento de riesgos[^c6]

### 3.1. Evaluación de riesgos

#### 3.1.1. El proceso

La evaluación de riesgos se implementa a través del Cuadro de evaluación de riesgos. El proceso de evaluación de riesgos es coordinado por [cargo], la identificación de amenazas y vulnerabilidades la realizan los propietarios de los activos, y la evaluación de consecuencias y probabilidad es realizada por los propietarios de los riesgos[^c7].

#### 3.1.2. Activos, vulnerabilidades y amenazas

El primer paso en la evaluación de riesgos es la identificación de todos los activos dentro del alcance del SGSI; es decir, todos los activos que pueden afectar la confidencialidad, integridad y disponibilidad de la información en la organización. Los activos pueden ser documentos en papel o en formato electrónico, aplicaciones y bases de datos, personas, equipos de TI, infraestructura y servicios externos o procesos externalizados[^c8]. Al identificar los activos también es necesario identificar a sus propietarios: la persona o unidad organizativa responsable de cada activo.

El siguiente paso es identificar todas las amenazas y vulnerabilidades relacionadas con cada activo. Las amenazas y vulnerabilidades se identifican utilizando los catálogos incluidos en el Cuadro de evaluación de riesgos. Cada activo puede estar relacionado a varias amenazas, y cada amenaza puede estar vinculada a varias vulnerabilidades.

#### 3.1.3. Identificación de los propietarios de riesgos

Para cada riesgo es necesario identificar un propietario: la persona o unidad organizativa responsable de cada riesgo. Esta persona puede o no ser la misma que el propietario del activo.[^c9].

#### 3.1.4. Consecuencias y probabilidad

Una vez que se han identificado los riesgos, es necesario evaluar las consecuencias para cada combinación de amenazas y vulnerabilidades de un activo específico en caso que ello se pueda producir:

| Nivel de consecuencia | Valor | Descripción |
| --- | :---: | --- |
| Baja consecuencia | 0 | La pérdida de confidencialidad, disponibilidad o integridad no afecta las finanzas, las obligaciones legales o contractuales o el prestigio de la organización. |
| Consecuencia moderada | 1 | La pérdida de confidencialidad, disponibilidad o integridad causa gastos y tiene consecuencias bajas o moderadas sobre obligaciones legales o contractuales o sobre el prestigio de la organización. |
| Alta consecuencia | 2 | La pérdida de confidencialidad, disponibilidad o integridad tiene consecuencias importantes y/o inmediatas sobre las finanzas, las operaciones, las obligaciones legales o contractuales o el prestigio de la organización. |

Luego de la evaluación de consecuencias es necesario evaluar la probabilidad de que se materialice ese riesgo; es decir, la probabilidad de que una amenaza se aproveche de la vulnerabilidad del activo en cuestión.

| Nivel de probabilidad | Valor | Descripción |
| --- | :---: | --- |
| Baja probabilidad | 0 | Los controles de seguridad existentes son seguros y hasta el momento han suministrado un adecuado nivel de protección. En el futuro no se esperan incidentes nuevos. |
| Probabilidad moderada | 1 | Los controles de seguridad existentes son moderados y en general han suministrado un adecuado nivel de protección. Es posible la ocurrencia de nuevos incidentes, pero no muy probable. |
| Alta probabilidad | 2 | Los controles de seguridad existentes son bajos o ineficaces. Existe una gran probabilidad de que haya incidentes así en el futuro. |

Ingresando los valores de consecuencia y probabilidad en el Cuadro de evaluación de riesgos, el nivel de riesgo se calcula automáticamente sumando los dos valores. Los controles de seguridad existentes tienen que ser ingresados en la última columna del Cuadro de evaluación de riesgos.

### 3.2. Criterios para la aceptación de riesgos

Los valores 0, 1 y 2 son riesgos aceptables, mientras que los valores 3 y 4 son riesgos no aceptables. Los riesgos no aceptables deben ser tratados.

### 3.3. Tratamiento del riesgo

El tratamiento de riesgos se implementa mediante el Cuadro de tratamiento de riesgos, copiando desde el Cuadro de evaluación de riesgos todos los riesgos identificados como no aceptables. El tratamiento de riesgos es realizado por el [cargo].

Para los riesgos calificados en 3 y 4 se deben seleccionar una o más opciones de tratamiento.

1. Elección de control o controles de seguridad del Anexo A de la norma ISO/IEC 27001 u otros controles de seguridad.
2. Transferencia de los riesgos a terceros; por ejemplo, suscribiendo una póliza de seguros o un contrato con proveedores o socios.
3. Evitar los riesgos discontinuando una actividad comercial que ocasiona ese riesgo.
4. Aceptación del riesgo: esta opción está permitida solamente si la selección de otras opciones de tratamiento del riesgo costarían más que el potencial impacto en el caso de que se materializara dicho riesgo.

La elección de opciones se implementa a través del Cuadro de tratamiento de riesgos. Generalmente, se escoge la opción 1: elección de uno o más controles de seguridad. Cuando se escogen varios controles de seguridad para un riesgo, se insertan filas adicionales en la tabla, inmediatamente debajo de la fila en que se especifica el riesgo.

El tratamiento de riesgos relacionados con procesos externalizados debe ser atendido por medio de contratos con los terceros responsables, como se especifica en la [Política de seguridad para proveedores][^c10].

En el caso de la opción 1 (elección de controles de seguridad), es necesario evaluar el nuevo valor de consecuencia y probabilidad en el Cuadro de tratamiento de riesgos, para evaluar la efectividad de los controles planificados.

### 3.4. Revisiones periódicas de la evaluación y el tratamiento de riesgos

Los propietarios de riesgos deben revisar los riesgos vigentes y deben actualizar el Cuadro de evaluación de riesgos y el Cuadro de tratamiento de riesgos de acuerdo con los nuevos riesgos identificados. La revisión se realiza al menos una vez por año, o con mayor frecuencia en caso de cambios organizacionales significativos, cambios importantes en tecnología, en los objetivos de negocios, en el entorno empresarial, etc.

### 3.5. Declaración de aplicabilidad y Plan de tratamiento del riesgo

El [cargo] debe documentar los siguiente en la Declaración de aplicabilidad: qué controles de seguridad del Anexo A de la norma ISO/IEC 27001 son aplicables y cuáles no, la justificación de esa decisión y si están implementados o no.

En nombre de los propietarios de riesgos, la [alta dirección] aceptará todos los riesgos residuales a través de la Declaración de aplicabilidad[^c11].

El [cargo] preparará el Plan de tratamiento de riesgos en el que se planificará la implementación de los controles. En nombre de los propietarios de riesgos, [alta dirección] aprobará el Plan de tratamiento de riesgos.

### 3.6. Informes

El [cargo] documentará los resultados de la evaluación y del tratamiento de riesgos, y de todas las revisiones subsiguientes, en el Informe de evaluación y tratamiento de riesgos.

El [cargo] supervisará el progreso de la implementación del Plan de tratamiento de riesgos e informará los resultados al [cargo] mensualmente[^c12].

## 4. Gestión de registros guardados en base a este documento

| Nombre del registro | Ubicación de archivo | Persona responsable del archivo | Controles para la protección del registro | Tiempo de retención[^c13] |
| --- | --- | --- | --- | --- |
| Cuadro de evaluación de riesgos (formulario electrónico, documento en Excel) | Ordenador del [cargo] | [cargo del propietario del Cuadro de evaluación de riesgos] | Solamente el [cargo] tiene derecho a crear entradas y a realizar modificaciones en el Cuadro de evaluación de riesgos | Los datos son archivados de forma permanente |
| Cuadro de tratamiento de riesgos (formulario electrónico, documento en Excel) | Ordenador del [cargo] | [cargo del propietario del Cuadro de tratamiento de riesgos] | Solamente el [cargo] tiene derecho a crear entradas y a realizar modificaciones en el Cuadro de tratamiento de riesgos | Los datos son archivados de forma permanente |
| Informe sobre evaluación y tratamiento de riesgos (formulario electrónico, en formato PDF) | Ordenador del [cargo] | [cargo del propietario del Informe] | El Informe se prepara en formato PDF de sólo lectura | El informe es almacenado por el plazo de 3 años. |
| Declaración de aplicabilidad (formulario electrónico, en formato PDF) | Ordenador del [cargo] | [cargo del propietario del Informe] | Solamente el [cargo] tiene derecho a crear entradas y a realizar modificaciones en la Declaración de aplicabilidad | Las versiones no vigentes de la DdA son almacenadas por un plazo de 3 años. |
| Plan de tratamiento de riesgos (formulario electrónico, documento de Word) | Ordenador del [cargo] | [cargo de la persona responsable del Plan de tratamiento de riesgos] | Solamente el [cargo] tiene derecho a crear entradas y a realizar modificaciones en el Plan de tratamiento de riesgos | Las versiones no vigentes del Plan de tratamiento de riesgos son almacenadas por un plazo de 3 años. |

Solamente el [cargo] puede permitir a otros empleados el acceso a los documentos mencionados precedentemente.

## 5. Validez y gestión de documentos

Este documento es válido hasta el [fecha].

El propietario de este documento es el [cargo], que debe verificar y, si es necesario, actualizar el documento por lo menos una vez al año[^c14], antes de la revisión periódica sobre la evaluación de riesgos vigente.

Al evaluar la efectividad y adecuación de este documento, es necesario tener en cuenta los siguientes criterios:

- La cantidad de incidentes que se produjeron pero que no fueron incluidos en la evaluación de riesgos.
- La cantidad de riesgos que no fueron tratados adecuadamente.
- La cantidad de errores en el proceso de evaluación y tratamiento de riesgos debido a definiciones poco claras de funciones y responsabilidades.

## 6. Apéndices

- Apéndice 1: Cuadro de evaluación de riesgos
- Apéndice 2: Cuadro de tratamiento de riesgos
- Apéndice 3: Informe sobre evaluación y tratamiento de riesgos

[cargo]

[nombre]

_________________________

[firma][^c15]

---
> **Pie de página:** `Metodología de evaluación y tratamiento de riesgos` | `ver. [versión] del [fecha]` | `Página 2 de 7`
> *©2015 Plantilla para clientes de EPPS Services Ltd. www.iso27001standard.com, según Contrato de licencia.*

---
## Notas y comentarios de la plantilla

[^c1]: **Dejan Kosutic:** Para aprender a completar este documento consulte este **tutorial en vídeo "**How to Write the ISO 27001 Risk Assessment Methodology": - Si ha comprado el paquete, lo encontrará en el Portal del Cliente ISO 27001 & ISO 22301: [https://epps.customerhub.net/](https://epps.customerhub.net/) - Si usted no ha comprado el paquete, aquí encontrará una vista previa del tutorial: http://www.iso27001standard.com/tutorial/video-tutorial-how-to-write-the-iso-27001-risk-assessment-methodology/
[^c2]: **Dejan Kosutic:** Para ver cómo redactar la metodología, lea estos artículos: - 6 pasos básicos para la evaluación y tratamiento de riesgos en ISO 27001 http://www.iso27001standard.com/blog/2011/11/22/iso-27001-risk-assessment-treatment-6-basic-steps/ - Cómo redacta la metodología de evaluación de riesgos en ISO 27001 http://www.iso27001standard.com/blog/2014/09/15/write-iso-27001-risk-assessment-methodology/
[^c3]: **Dejan Košutić:** Se deben completar todos los campos de este documento que estén marcados con corchetes [ ].
[^c4]: **Dejan Košutić:** El sistema de codificación del documento debe coincidir con el sistema actual de codificación de documentos de la organización. En el caso que no exista ese sistema, se puede eliminar esta línea.
[^c5]: **Dejan Kosutic:** Borrar si no utilizará esta política
[^c6]: **Dejan Košutić:** Se debe modificar esta Metodología si fuera necesario debido a requerimientos legales o normativos o a obligaciones contractuales.
[^c7]: **Dejan Kosutic:** Para simplificar el proceso, usted puede definir que el propietario del activo para cada riesgo también será el propietario del riesgo.
[^c8]: **Dejan Košutić:** Agregar también otros tipos de activos no incluidos en esta lista.
[^c9]: **Dejan Kosutic:** Para simplificar el proceso, usted puede definir que el propietario del activo para cada riesgo también será el propietario del riesgo.
[^c10]: **Dejan Kosutic:** Borrar si no utilizará esta política
[^c11]: **Dejan Košutić:** Si, por algún motivo, esta aceptación de riesgos no forma parte de la Declaración de aplicabilidad (por ej., demasiadas personas tienen acceso a la Declaración), es necesario indicar aquí el nombre del documento (decisión) mediante el cual la dirección aceptará los riesgos residuales.
[^c12]: **Dejan Kosutic:** Esto es sólo una recomendación; ajustar la frecuencia según sea necesario.
[^c13]: **Dejan Kosutic:** En esta columna ingrese datos que reflejen sus necesidades reales.
[^c14]: **Dejan Košutić:** Esto es sólo una recomendación; ajustar la frecuencia según sea necesario.
[^c15]: **Dejan Košutić:** Sólo es necesario si el Procedimiento para control de documentos y registros establece que los documentos en papel deben ser firmados.
