> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c1]**

**[nombre de la organización]**

# Plan de Comunicación y Gestión de Cambios del PIMS[^c2]

| Campo | Valor |
| --- | --- |
| Código[^c3]: | `[código del documento]` |
| Versión: | `[versión]` |
| Fecha de la versión: | `[DD-MM-AAAA]` |
| Creado por: | `[nombre y cargo]` |
| Aprobado por: | `[nombre y cargo]` |
| Nivel de confidencialidad: | `[nivel de confidencialidad]` |
| Rol PIMS aplicable: | Común — Responsable (PII Controller) y Encargado (PII Processor) — ISO/IEC 27701:2025 (`6.3`, `7.4`, `8.1`) |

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

- [1. Objetivo, alcance y referencias](#1-objetivo-alcance-y-referencias)
- [2. Matriz de Comunicación Interna y Externa del PIMS (7.4)](#2-matriz-de-comunicación-interna-y-externa-del-pims-74)
- [3. Procedimiento de Planificación y Control de Cambios (6.3 y 8.1)](#3-procedimiento-de-planificación-y-control-de-cambios-63-y-81)
- [4. Registro de Solicitudes y Evaluación de Cambios del PIMS](#4-registro-de-solicitudes-y-evaluación-de-cambios-del-pims)
- [5. Control de Procesos, Productos y Servicios Provistos Externamente (8.1)](#5-control-de-procesos-productos-y-servicios-provistos-externamente-81)
- [6. Gestión de registros y aprobación](#6-gestión-de-registros-y-aprobación)
- [Notas y comentarios de la plantilla](#notas-y-comentarios-de-la-plantilla)

---

## 1. Objetivo, alcance y referencias

Este documento establece el marco operativo para gestionar:
1. Las **comunicaciones internas y externas** relevantes para el PIMS conforme a la cláusula **`7.4`** de **ISO/IEC 27701:2025**.
2. La **planificación y el control de cambios** del PIMS (incluidos cambios no previstos) conforme a las cláusulas **`6.3`** y **`8.1`**.
3. El **control de procesos, productos o servicios provistos externamente** que resulten relevantes para el PIMS conforme al párrafo final de la cláusula **`8.1`**.

Aplica a todas las áreas, procesos, roles y terceros vinculados al alcance del PIMS (`4.3`) de `[nombre de la organización]`.

---

## 2. Matriz de Comunicación Interna y Externa del PIMS (`7.4`)

> Define los cuatro elementos obligatorios de la cláusula **`7.4`**: **qué** comunicar, **cuándo**, **a quién** y **cómo**[^c4].

| **ID** | **Tipo (`Interna` / `Externa`)** | **Qué se comunica (`7.4`)** | **Cuándo se comunica (`7.4`)** | **A quién se comunica (`7.4`)** | **Cómo se comunica (Canal / Formato `7.4`)** | **Responsable de comunicar** | **Registro / Evidencia** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `COM-01` | Interna | Política de Privacidad (`5.2`) y Objetivos de Privacidad (`6.2 e`) | Al ingreso, actualización anual o cambio significativo | Todo el personal bajo control de la organización (`7.3`) | `[Intranet, correo corporativo, inducción]` | `[cargo]` | `[acuse / log de lectura]` |
| `COM-02` | Interna | Resultados de auditorías, brechas y Revisión por la Dirección (`9.2`, `9.3`) | Tras cada ciclo de revisión o incidente | Alta Dirección, propietarios de procesos y riesgos | `[reunión ejecutiva, acta formal]` | `[cargo]` | `[minuta de revisión]` |
| `COM-03` | Interna | Cambios planificados al PIMS y nuevos controles operacionales (`6.3`, `8.1`) | Previo a la entrada en vigor del cambio | Equipos técnicos, operativos y DPO | `[boletín interno, sistema de tickets]` | `[cargo]` | `[registro de cambio]` |
| `COM-04` | Externa | Información de tratamiento y Avisos de Privacidad (`A.1.3.3`–`A.1.3.4`) | Antes o en el momento de recolección y ante ampliación de finalidad | Titulares de PII (*PII Principals*) | `[sitio web, formularios, correo electrónico]` | `[cargo]` | `[versión publicada]` |
| `COM-05` | Externa | Notificación de brechas de PII (`A.3.12`, `B.3.12`) | Sin dilación indebida / dentro del plazo legal o DPA | Autoridad supervisora, titulares y/o Clientes (*Controllers*) | `[portal regulatorio, correo oficial cifrado]` | `[DPO / CISO]` | `[constancia de envío]` |
| `COM-06` | Externa | Cambios en subencargados (`A.2.5.9`) o transferencias (`A.2.5.2`) | Con antelación mínima de `[X días]` al cambio | Clientes (*PII Controllers*) | `[notificación contractual por escrito / portal]` | `[cargo]` | `[aviso enviado]` |
| `COM-07` | Externa | `[otra comunicación relevante, p. ej., consultas de autoridad o proveedores]` | `[frecuencia / evento]` | `[destinatario]` | `[canal]` | `[cargo]` | `[evidencia]` |
| `COM-08` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` |

---

## 3. Procedimiento de Planificación y Control de Cambios (`6.3` y `8.1`)

1. **Iniciación y evaluación previa (`6.3`, `8.1`, `8.2`)**: Todo cambio que afecte el alcance del PIMS (`4.3`), procesos de tratamiento de PII, sistemas, arquitectura, proveedores o requisitos legales debe documentarse antes de ejecutarse. Se evaluará si el cambio requiere actualizar el **ROPA (`A.1.2.9` / `A.2.2.7`)**, ejecutar una **EIPD/DPIA (`A.1.2.6`)** o realizar una nueva **evaluación de riesgos de privacidad (`8.2`)**.
2. **Aprobación y criterios operacionales (`8.1`)**: Los cambios planificados solo se implementarán tras verificar los criterios de aceptación definidos y contar con la aprobación del propietario del proceso y del DPO/Responsable del PIMS.
3. **Gestión de cambios no previstos (`8.1`)**: Cuando ocurra un cambio no planificado (p. ej., falla operativa, emergencia, cambio unilateral de un proveedor o incidente), el responsable del área revisará inmediatamente sus **consecuencias sobre la privacidad y seguridad de la PII**, ejecutará acciones de mitigación de efectos adversos y documentará el evento en el registro de cambios (y en `10.2` si generó no conformidad).

---

## 4. Registro de Solicitudes y Evaluación de Cambios del PIMS

| **ID Cambio** | **Fecha** | **Tipo (`Planificado 6.3` / `No previsto 8.1`)** | **Descripción del cambio e impacto en PII** | **¿Requiere EIPD (`A.1.2.6`) o Eval. Riesgos (`8.2`)?** | **Efectos adversos identificados y acciones de mitigación (`8.1`)** | **¿Requiere actualización de ROPA / SoA / Contratos?** | **Aprobado por** | **Fecha implementación y verificación** | **Estado** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |

---

## 5. Control de Procesos, Productos y Servicios Provistos Externamente (`8.1`)

En cumplimiento del párrafo final de la cláusula **`8.1`** (y en coordinación con `A.1.2.7`, `A.2.5.7`–`A.2.5.9` y `A.3.10`), `[nombre de la organización]` asegura el control sobre cualquier proceso, producto o servicio externo relevante para el PIMS mediante el siguiente registro de seguimiento[^c5]:

| **ID Proveedor / Proceso externo** | **Proveedor / Tercero** | **Proceso, producto o servicio provisto externamente (`8.1`)** | **Rol / Impacto sobre PII (`Encargado` / `Subencargado` / `Soporte TI`)** | **Criterios de control operacional y seguridad (`8.1`, `A.3.10`)** | **Instrumento contractual (DPA / SLA / NDA `A.3.18`)** | **Mecanismo y frecuencia de monitoreo / auditoría (`A.3.15`)** | **Responsable interno** | **Estado de conformidad** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |

---

## 6. Gestión de registros y aprobación

| **Nombre del registro** | **Ubicación de archivo** | **Responsable** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Matriz `7.4`, Registro de Cambios `6.3`/`8.1` y Control Externo `8.1` | `[repositorio documental PIMS]` | `[cargo del responsable del PIMS]` | Acceso restringido (`A.3.9`), control de versiones (`7.5.3`) y copias de respaldo (`A.3.24`). | `[p. ej., mínimo 3 a 5 años]` |

**Aprobación del documento:**

`[cargo del aprobador]`

`[nombre del aprobador]`

_________________________

`[firma]`

---
> **Pie de página:** `Plan de Comunicación y Gestión de Cambios del PIMS` | `ver. [versión] del [fecha]` | `Página [X] de [Y]`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Inserte aquí el logotipo oficial de la organización.
[^c2]: **Marco Marquez:** Esta plantilla implementa las cláusulas **6.3** (*Planning of changes*), **7.4** (*Communication*) y **8.1** (*Operational planning and control*, incluido el control de procesos/servicios provistos externamente) de **ISO/IEC 27701:2025**.
[^c3]: **Marco Marquez:** Asigne un código único conforme al procedimiento de control de información documentada (`7.5.2`).
[^c4]: **Marco Marquez:** Adapte y amplíe las filas de esta matriz de acuerdo con las partes interesadas identificadas en la cláusula `4.2`.
[^c5]: **Marco Marquez:** Incluya tanto proveedores que procesan PII directamente (encargados/subencargados) como proveedores críticos de infraestructura, nube o desarrollo externalizado (`A.3.30`) que afecten al PIMS.
[^c6]: **Marco Marquez:** Complete con la denominación oficial de la organización.
[^c7]: **Marco Marquez:** Incluya comunicaciones internas (políticas, roles, brechas) y externas (avisos a titulares, notificaciones a autoridades o clientes).
[^c8]: **Marco Marquez:** Requisito nuevo de ISO/IEC 27701:2025: todo cambio planificado al PIMS debe evaluar consecuencias potenciales, recursos y reasignación de responsabilidades.
[^c9]: **Marco Marquez:** Documente cada cambio relevante (nuevo sistema, transferencia internacional, cambio normativo o de subencargado) antes de su despliegue.
[^c10]: **Marco Marquez:** Verifique criterios de control operacional y DPA vigentes para todo proveedor que trate PII o soporte procesos críticos del PIMS (8.1).
