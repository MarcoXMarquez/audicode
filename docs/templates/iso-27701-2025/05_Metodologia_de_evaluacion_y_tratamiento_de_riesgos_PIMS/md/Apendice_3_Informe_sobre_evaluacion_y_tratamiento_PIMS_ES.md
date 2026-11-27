> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c1]**

**[nombre de la organización]**

# Apéndice 3: Formulario — Informe sobre evaluación y tratamiento de riesgos PIMS[^c1]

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
- [3. Proceso de evaluación y tratamiento de riesgos de privacidad](#3-proceso-de-evaluación-y-tratamiento-de-riesgos-de-privacidad)
  - [3.1. Objetivo de la gestión de riesgos de privacidad](#31-objetivo-de-la-gestión-de-riesgos-de-privacidad)
  - [3.2. Alcance y rol PIMS evaluado (PII Controller / PII Processor)](#32-alcance-y-rol-pims-evaluado-pii-controller-pii-processor)
  - [3.3. Período de tiempo](#33-período-de-tiempo)
  - [3.4. Participantes en el proceso y recolección de información](#34-participantes-en-el-proceso-y-recolección-de-información)
  - [3.5. Breve resumen de la metodología aplicada (doble impacto)](#35-breve-resumen-de-la-metodología-aplicada-doble-impacto)
  - [3.6. Resumen de impactos a los titulares de PII (PII principals)](#36-resumen-de-impactos-a-los-titulares-de-pii-pii-principals)
  - [3.7. Resumen de los documentos utilizados y resultados consolidados](#37-resumen-de-los-documentos-utilizados-y-resultados-consolidados)
- [4. Validez y gestión de documentos](#4-validez-y-gestión-de-documentos)
- [5. Apéndices](#5-apéndices)

---

## 1. Objetivo, alcance y usuarios

El objetivo del presente documento es presentar un informe consolidado del proceso, resultados y documentación generada durante la evaluación y el tratamiento de los riesgos de privacidad en [nombre de la organización] durante el período [especificar el período], en cumplimiento de las cláusulas **8.2** y **8.3** de **ISO/IEC 27701:2025**.

La evaluación y tratamiento se aplicaron a todo el alcance del Sistema de Gestión de la Privacidad de la Información (PIMS).

Este informe está dirigido a la alta dirección de [nombre de la organización], al [cargo responsable del PIMS / DPO], a los propietarios de riesgos y activos de PII, y a todas las personas involucradas en la planificación, operación, evaluación y mejora continua del PIMS.

## 2. Documentos de referencia

- Norma **ISO/IEC 27701:2025**, cláusulas **6.1.2**, **6.1.3**, **8.2** y **8.3**, Anexo A y Anexo B.
- Norma **ISO/IEC 27557** (gestión organizacional de riesgos de privacidad).
- Documento sobre el alcance del PIMS (incluyendo determinación de rol *PII Controller* / *PII Processor*).
- Política de privacidad y Política de seguridad de la información.
- Metodología de evaluación y tratamiento de riesgos PIMS.

## 3. Proceso de evaluación y tratamiento de riesgos de privacidad

Todo el proceso de evaluación y tratamiento de riesgos se ejecutó conforme a la *Metodología de evaluación y tratamiento de riesgos PIMS*.

### 3.1. Objetivo de la gestión de riesgos de privacidad

El objetivo de la evaluación de riesgos (cláusula 8.2) es identificar los procesos de PII y activos asociados, sus amenazas y vulnerabilidades, y estimar su criticidad considerando tanto a la organización como a los titulares de PII (*PII principals*). El objetivo del tratamiento de riesgos (cláusula 8.3) es definir e implementar controles y medidas sistemáticas para reducir los riesgos no aceptables a niveles aceptables.

### 3.2. Alcance y rol PIMS evaluado (PII Controller / PII Processor)

| Aspecto | Detalle de la evaluación |
| --- | --- |
| Unidades organizativas y procesos incluidos | [indicar unidades organizativas y procesos de tratamiento de PII] |
| Rol(es) PIMS evaluado(s) (cláusula 4.1) | [ ] Responsable del tratamiento (*PII Controller*) — Tabla A.1<br>[ ] Encargado del tratamiento (*PII Processor*) — Tabla A.2<br>[ ] Ambos roles de forma separada (Tablas A.1 y A.2) + Tabla A.3 |
| Categorías de titulares de PII cubiertos | [clientes, empleados, usuarios finales, menores, proveedores, etc.] |
| Transferencias internacionales evaluadas | [indicar países/organizaciones o "No aplica"] |

### 3.3. Período de tiempo

La evaluación de riesgos (8.2) se llevó a cabo entre el [dd/mm/aaaa] y el [dd/mm/aaaa]. El tratamiento de riesgos (8.3) se ejecutó/planificó entre el [dd/mm/aaaa] y el [dd/mm/aaaa]. El presente informe fue elaborado el [dd/mm/aaaa].

### 3.4. Participantes en el proceso y recolección de información

El proceso fue dirigido por [nombre y cargo], con la participación de [propietarios de procesos de PII, propietarios de activos, propietarios de riesgos y/o asesoría externa].

La información se recopiló mediante [cuestionarios, entrevistas, revisión de registros de tratamiento, talleres y/o análisis técnico][^c2].

### 3.5. Breve resumen de la metodología aplicada (doble impacto)

En síntesis, el proceso siguió las etapas exigidas por ISO/IEC 27701:2025:

- Se identificaron los activos, procesos de PII, rol aplicable (*Controller*/*Processor*) y sus propietarios.
- Se identificaron las amenazas de privacidad/seguridad y vulnerabilidades asociadas, asignando un propietario a cada riesgo.
- Se evaluó el **doble impacto** (escala 0–2) tanto para la **organización** como para los **titulares de PII (*PII principals*)**, adoptando `Consecuencia Máxima = MAX(Org., Titulares PII)`.
- Se evaluó la probabilidad realista (0–2) y se calculó el nivel de riesgo (`0–4`), clasificando los valores `3` y `4` como riesgos no aceptables.
- Para cada riesgo no aceptable se seleccionó la opción de tratamiento y los controles correspondientes del **Anexo A** (Tablas A.1, A.2 y A.3), considerando la orientación del **Anexo B** y el programa de seguridad de la información (6.1.3 c)).
- Se revaluaron los riesgos residuales y se actualizaron la Declaración de aplicabilidad y el Plan de tratamiento de riesgos PIMS.

### 3.6. Resumen de impactos a los titulares de PII (PII principals)

| Categoría de titulares de PII | Escenarios de riesgo identificados con impacto potencial sobre titulares (Valor 1 o 2) | Controles / salvaguardas clave aplicados (Anexo A) | Nivel de riesgo residual |
| --- | --- | --- | :---: |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

### 3.7. Resumen de los documentos utilizados y resultados consolidados

| Indicador del ciclo de evaluación y tratamiento | Cantidad / Resultado |
| --- | :---: |
| Total de escenarios de riesgo evaluados (Apéndice 1) | [ ] |
| Escenarios de riesgo aceptables (niveles 0, 1 y 2) | [ ] |
| Escenarios de riesgo no aceptables (niveles 3 y 4) trasladados a tratamiento (Apéndice 2) | [ ] |
| Escenarios en los que `Consecuencia Titulares PII` determinó la `Consecuencia Máxima` | [ ] |
| Escenarios con riesgo residual aceptable tras controles planificados/implementados | [ ] |
| Escenarios con riesgo residual ≥ 3 que requieren aceptación formal expresa (6.1.3 g)) | [ ] |

Documentos vinculados:

- Cuadro de evaluación de riesgos PIMS (Apéndice 1)
- Cuadro de tratamiento de riesgos PIMS (Apéndice 2)
- Declaración de aplicabilidad PIMS y Plan de tratamiento de riesgos PIMS

## 4. Validez y gestión de documentos

Este documento es válido hasta el [fecha]. El propietario de este documento es el [cargo].

## 5. Apéndices

- Apéndice 1: Cuadro de evaluación de riesgos PIMS
- Apéndice 2: Cuadro de tratamiento de riesgos PIMS

[cargo]

[nombre]

_________________________

[firma]

---
> **Pie de página:** `Apéndice 3: Informe sobre evaluación y tratamiento de riesgos PIMS` | `ver. [versión] del [fecha]` | `Página 1 de 1`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Reemplace todos los campos entre corchetes `[ ]` con los resultados reales del ciclo de evaluación y tratamiento (8.2 y 8.3).
[^c2]: **Marco Marquez:** Especifique si se utilizaron talleres de análisis, entrevistas, inventarios automatizados o cuestionarios de EIPD/PIA.
[^c4]: **Marco Marquez:** Métodos de recolección: Especifique si se utilizaron talleres de análisis, entrevistas, inventarios automatizados o cuestionarios de EIPD/PIA.
[^c5]: **Marco Marquez:** Reemplace por el nombre oficial de la organización.
[^c6]: **Marco Marquez:** Resuma los riesgos críticos/altos detectados en el Apéndice 1, destacando aquellos con alto impacto sobre titulares de PII.
[^c7]: **Marco Marquez:** Especifique claramente si el informe cubre tratamientos bajo el rol PII Controller, PII Processor o ambos.
[^c8]: **Marco Marquez:** Los propietarios de riesgos y la Alta Dirección deben aprobar formalmente los riesgos residuales (6.1.3 y 8.3).
