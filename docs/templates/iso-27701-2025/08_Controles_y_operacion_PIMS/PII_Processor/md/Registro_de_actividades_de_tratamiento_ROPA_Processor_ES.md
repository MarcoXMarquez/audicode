> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c1]**

**[nombre de la organización]**

# Registro de actividades de tratamiento (ROPA) — Encargado del tratamiento (PII Processor)[^c2]

| Campo | Valor |
| --- | --- |
| Código[^c3]: | `[código del documento]` |
| Versión: | `[versión]` |
| Fecha de la versión: | `[DD-MM-AAAA]` |
| Creado por: | `[nombre y cargo]` |
| Aprobado por: | `[nombre y cargo]` |
| Nivel de confidencialidad: | `[nivel de confidencialidad]` |
| Rol PIMS aplicable: | Encargado del tratamiento (PII Processor) — ISO/IEC 27701:2025 Tabla A.2 (`A.2.2.7`) |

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

- [1. Propósito y alcance del registro](#1-propósito-y-alcance-del-registro)
- [2. Hoja: ROPA Processor](#2-hoja-ropa-processor)
- [3. Hoja: Subencargados autorizados](#3-hoja-subencargados-autorizados)
- [4. Hoja: Resumen KPIs](#4-hoja-resumen-kpis)
- [5. Notas de implementación para libro Excel (.xlsx)](#5-notas-de-implementación-para-libro-excel-xlsx)
- [6. Control del registro y aprobación](#6-control-del-registro-y-aprobación)
- [Notas y comentarios de la plantilla](#notas-y-comentarios-de-la-plantilla)

---

## 1. Propósito y alcance del registro

Este registro mantiene el inventario oficial de las operaciones de tratamiento de PII ejecutadas por `[nombre de la organización]` en calidad de **Encargado del tratamiento (PII Processor)** por cuenta de sus clientes (*PII Controllers* u otros *PII Processors*), cumpliendo con **ISO/IEC 27701:2025**:

- **`A.2.2.7`** (*Records related to processing PII*): mantener registros necesarios para demostrar el cumplimiento de las obligaciones contractuales de tratamiento por cuenta de un cliente.
- **`A.2.2.2`** y **`A.2.2.3`**: referencia al contrato/DPA vigente y a las instrucciones documentadas del cliente.
- **`A.2.4.3`**: condiciones de retorno, transferencia o eliminación segura de la PII al término del servicio.
- **`A.2.5.2`**, **`A.2.5.3`** y **`A.2.5.7`**: base de transferencias internacionales, países u organizaciones destinatarias y subencargados autorizados.

---

## 2. Hoja: ROPA Processor

> Propietario del inventario[^c4]: `[cargo del responsable del ROPA Processor]`

| **ID** | **Cliente (Controller / Customer)** | **Contrato / DPA (`A.2.2.2`)** | **Instrucciones documentadas (`A.2.2.3`)** | **Categorías de tratamiento por cuenta del cliente (`B.2.2.7`)** | **Categorías de PII y titulares tratados** | **Subencargados involucrados (`A.2.5.7`)** | **Transferencias internacionales y mecanismo (`A.2.5.2`–`A.2.5.3`)** | **Medidas técnicas y organizativas (`A.3`)** | **Retorno / Eliminación al término (`A.2.4.3`)** | **Estado** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |

---

## 3. Hoja: Subencargados autorizados

> Listado maestro de subencargados declarados y autorizados por los clientes conforme a `A.2.5.7`, `A.2.5.8` y `A.2.5.9`[^c5].

| **ID Subencargado** | **Razón social del subencargado** | **Servicio / Operación subcontratada** | **Clientes vinculados (ID ROPA)** | **País / Organización internacional de procesamiento (`A.2.5.3`)** | **Tipo de autorización cliente (`Específica` / `General escrita`)** | **Fecha notificación / autorización (`A.2.5.7`–`A.2.5.9`)** | **Contrato con controles Tabla A.2 (`B.2.5.8`)** | **Fecha última revisión (`A.3.10`)** | **Estado** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |

---

## 4. Hoja: Resumen KPIs

> Tablero de métricas vinculado a `ROPA Processor` y `Subencargados autorizados`[^c6].

| **Indicador (KPI)** | **Fórmula Excel sugerida** | **Valor actual** | **Meta objetivo** | **Semáforo / Observaciones** |
| --- | --- | --- | --- | --- |
| Total de tratamientos por cuenta de clientes | `=CONTARA('ROPA Processor'!A2:A100)` | `[calculado]` | `100% clientes cubiertos` | `[estado]` |
| Contratos/DPA activos con instrucciones documentadas (`A.2.2.3`) | `=CONTAR.SI.CONJUNTO('ROPA Processor'!K2:K100,"Activo",'ROPA Processor'!D2:D100,"<>")` | `[calculado]` | `100%` | `[estado]` |
| % Tratamientos con cláusula de retorno/eliminación definida (`A.2.4.3`) | `=SI.ERROR(CONTARA('ROPA Processor'!J2:J100)/CONTARA('ROPA Processor'!A2:A100),0)` | `[calculado %]` | `100%` | `[estado]` |
| Total de subencargados activos autorizados (`A.2.5.7`–`A.2.5.8`) | `=CONTAR.SI('Subencargados autorizados'!J2:J100,"Activo")` | `[calculado]` | `100% con autorización` | `[estado]` |
| % Subencargados con cobertura contractual Tabla A.2 (`B.2.5.8`) | `=SI.ERROR(CONTAR.SI('Subencargados autorizados'!H2:H100,"Sí")/CONTARA('Subencargados autorizados'!A2:A100),0)` | `[calculado %]` | `100%` | `[estado]` |
| Tratamientos con transferencias internacionales (`A.2.5.3`) | `=CONTAR.SI.CONJUNTO('ROPA Processor'!H2:H100,"<>No aplica",'ROPA Processor'!H2:H100,"<>")` | `[calculado]` | `100% informadas al cliente` | `[estado]` |

---

## 5. Notas de implementación para libro Excel (.xlsx)

1. **Pestañas obligatorias**: `ROPA Processor`, `Subencargados autorizados` y `Resumen KPIs` (más una pestaña auxiliar `Catálogos` si se requiere desplegar tipos de autorización, países y estados).
2. **Validación de datos**:
   - En `ROPA Processor` columna `Estado` (`K`): `Activo,En transición,Finalizado - PII devuelta/eliminada,Suspendido`.
   - En `Subencargados autorizados` columna `Tipo de autorización` (`F`): `Específica,General escrita`; columna `Tabla A.2` (`H`): `Sí,Sí con exclusiones justificadas,Pendiente`; columna `Estado` (`J`): `Activo,En evaluación,Notificado cambio,Retirado`.
3. **Formato condicional**:
   - Resaltar en rojo filas de `ROPA Processor` sin `Contrato / DPA` o sin `Instrucciones documentadas`.
   - Resaltar en rojo filas de `Subencargados autorizados` donde `Contrato con controles Tabla A.2` sea `Pendiente`.
4. **Fórmulas**: Emplear `CONTARA`, `CONTAR.SI`, `CONTAR.SI.CONJUNTO` y `SI.ERROR` en `Resumen KPIs`.

---

## 6. Control del registro y aprobación

| **Nombre del registro** | **Ubicación de archivo** | **Responsable del archivo** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Registro de actividades de tratamiento (ROPA Processor) | `[repositorio seguro PIMS]` | `[cargo del responsable]` | Control de acceso (`A.3.9`), cifrado, registro de auditoría (`A.3.25`) y respaldos (`A.3.24`). | `[duración del contrato + plazo legal aplicable]` |

**Aprobación del documento:**

`[cargo del aprobador]`

`[nombre del aprobador]`

_________________________

`[firma]`

---
> **Pie de página:** `Registro de actividades de tratamiento (ROPA) — PII Processor` | `ver. [versión] del [fecha]` | `Página [X] de [Y]`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Inserte aquí el logotipo oficial de la organización.
[^c2]: **Marco Marquez:** Esta plantilla responde a **ISO/IEC 27701:2025, Tabla A.2, control A.2.2.7** (*Records related to processing PII*) y guía **B.2.2.7**, integrando además trazabilidad de `A.2.2.2`, `A.2.2.3`, `A.2.4.3`, `A.2.5.2`, `A.2.5.3` y `A.2.5.7`.
[^c3]: **Marco Marquez:** Asigne un código único conforme al procedimiento de control de información documentada (`7.5.2`).
[^c4]: **Marco Marquez:** Debe existir un responsable designado de verificar que el registro refleje fielmente los contratos e instrucciones vigentes de cada cliente.
[^c5]: **Marco Marquez:** De acuerdo con `B.2.5.7`, cuando la divulgación pública de subencargados incremente el riesgo de seguridad por encima de límites aceptables, la lista podrá entregarse bajo acuerdo de confidencialidad (NDA) o a petición del cliente; no obstante, la lista de países de transferencia debe estar disponible en todo caso.
[^c6]: **Marco Marquez:** Las fórmulas usan sintaxis de Excel en español; adáptelas a inglés (`COUNTA`, `COUNTIF`, `COUNTIFS`, `IFERROR`) si su suite ofimática está configurada en inglés.
