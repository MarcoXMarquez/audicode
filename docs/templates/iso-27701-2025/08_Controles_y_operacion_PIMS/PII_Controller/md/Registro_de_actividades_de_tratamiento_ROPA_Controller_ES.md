> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c1]**

**[nombre de la organización]**

# Registro de actividades de tratamiento (ROPA) — Responsable del tratamiento (PII Controller)[^c2]

| Campo | Valor |
| --- | --- |
| Código[^c3]: | `[código del documento]` |
| Versión: | `[versión]` |
| Fecha de la versión: | `[DD-MM-AAAA]` |
| Creado por: | `[nombre y cargo]` |
| Aprobado por: | `[nombre y cargo]` |
| Nivel de confidencialidad: | `[nivel de confidencialidad]` |
| Rol PIMS aplicable: | Responsable del tratamiento (PII Controller) — ISO/IEC 27701:2025 Tabla A.1 (`A.1.2.9`) |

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
- [2. Hoja: ROPA Controller](#2-hoja-ropa-controller)
- [3. Hoja: Bases legales y categorías](#3-hoja-bases-legales-y-categorías)
- [4. Hoja: Resumen KPIs](#4-hoja-resumen-kpis)
- [5. Notas de implementación para libro Excel (.xlsx)](#5-notas-de-implementación-para-libro-excel-xlsx)
- [6. Control del registro y aprobación](#6-control-del-registro-y-aprobación)
- [Notas y comentarios de la plantilla](#notas-y-comentarios-de-la-plantilla)

---

## 1. Propósito y alcance del registro

Este registro documenta el inventario oficial de actividades de tratamiento de Información Personal Identificable (PII) realizadas por `[nombre de la organización]` en calidad de **Responsable del tratamiento (PII Controller)**, en cumplimiento de los controles de la Norma **ISO/IEC 27701:2025**:

- **`A.1.2.9`** (*Records related to processing PII*): mantener registros necesarios y seguros que respalden el cumplimiento de las obligaciones del tratamiento de PII.
- **`A.1.2.2`** (*Identify and document purpose*) y **`A.1.2.3`** (*Identify lawful basis*): identificación y documentación de finalidades específicas y bases legales aplicables.
- **`A.1.2.8`** (*Joint PII controller*): identificación de corresponsables cuando existan roles compartidos.
- **`A.1.4.8`** (*Retention*): definición de plazos de conservación de la PII.
- **`A.1.5.2`** y **`A.1.5.3`**: base jurídica de transferencias internacionales y países u organizaciones internacionales destinatarias.

---

## 2. Hoja: ROPA Controller

> Propietario del inventario[^c4]: `[cargo del responsable del ROPA, p. ej., Oficial de Protección de Datos / Responsable de Privacidad]`

| **ID** | **Proceso / Actividad de tratamiento** | **Responsable / Corresponsable (`A.1.2.8`)** | **Finalidad del tratamiento (`A.1.2.2`)** | **Base legal (`A.1.2.3`)** | **Categorías de titulares (PII principals)** | **Categorías de PII (normales / sensibles)** | **Origen de los datos** | **Destinatarios / Encargados (`A.1.2.7`)** | **Transferencias internacionales y mecanismo (`A.1.5.2`–`A.1.5.3`)** | **Plazo de conservación (`A.1.4.8`)** | **Medidas técnicas y organizativas (`A.3`)** | **¿Requiere DPIA? (`A.1.2.6`)** | **Estado** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |

---

## 3. Hoja: Bases legales y categorías

> Catálogo de referencia para validación de datos (listas desplegables en `.xlsx`)[^c5].

### 3.1. Catálogo de bases legales (`A.1.2.3`)

| **Código** | **Base legal** | **Descripción / Criterio de aplicación** | **¿Requiere registro de consentimiento? (`A.1.2.5`)** | **Requisito legal / Jurisdicción aplicable** |
| --- | --- | --- | --- | --- |
| `BL-01` | Consentimiento del titular | Manifestación libre, específica, informada e inequívoca del titular | Sí | `[referencia normativa]` |
| `BL-02` | Ejecución de contrato | Necesario para ejecutar un contrato o medidas precontractuales con el titular | No | `[referencia normativa]` |
| `BL-03` | Obligación legal | Cumplimiento de mandato legal aplicable al responsable | No | `[referencia normativa]` |
| `BL-04` | Interés vital | Protección de la vida o integridad física del titular u otra persona | No | `[referencia normativa]` |
| `BL-05` | Interés público / Autoridad | Misión realizada en interés público o ejercicio de poderes públicos | No | `[referencia normativa]` |
| `BL-06` | Interés legítimo | Interés legítimo ponderado frente a derechos del titular (evaluación documentada) | No | `[referencia normativa]` |

### 3.2. Catálogo de categorías de titulares, PII y estados

| **Tipo de catálogo** | **Código** | **Valor permitido** | **Nivel de sensibilidad / Observación** |
| --- | --- | --- | --- |
| Categoría de titulares | `TIT-01` | `[p. ej., Clientes / Usuarios]` | `[estándar / vulnerable]` |
| Categoría de titulares | `TIT-02` | `[p. ej., Empleados / Candidatos]` | `[estándar / laboral]` |
| Categoría de titulares | `TIT-03` | `[p. ej., Menores de edad]` | `[protección reforzada]` |
| Categoría de titulares | `TIT-04` | `[p. ej., Proveedores / Contactos]` | `[estándar]` |
| Categoría de PII | `PII-N` | `[PII estándar: identificación, contacto, facturación]` | Normal |
| Categoría de PII | `PII-S` | `[PII especial/sensible: salud, biometría, origen, creencias]` | Sensible (`A.1.2.6`) |
| Requisito DPIA | `DPIA-VAL` | `Sí - Pendiente` / `Sí - Completada` / `No aplica` | Umbral de alto riesgo |
| Estado del registro | `EST-VAL` | `Activo` / `En revisión` / `Suspendido` / `Retirado` | Ciclo de vida |

---

## 4. Hoja: Resumen KPIs

> Tablero automático vinculado a la hoja `ROPA Controller` mediante fórmulas Excel[^c6].

| **Indicador (KPI)** | **Fórmula Excel sugerida** | **Valor actual** | **Meta objetivo** | **Semáforo / Observaciones** |
| --- | --- | --- | --- | --- |
| Total de actividades de tratamiento registradas | `=CONTARA('ROPA Controller'!A2:A100)` | `[calculado]` | `[N/A - Inventario completo]` | `[estado]` |
| Actividades activas | `=CONTAR.SI('ROPA Controller'!N2:N100,"Activo")` | `[calculado]` | `100% actualizadas` | `[estado]` |
| Actividades con base legal documentada (`A.1.2.3`) | `=CONTARA('ROPA Controller'!E2:E100)` | `[calculado]` | `100%` | `[estado]` |
| % Actividades con DPIA completada (sobre las que requieren) | `=SI.ERROR(CONTAR.SI('ROPA Controller'!M2:M100,"Sí - Completada")/CONTAR.SI('ROPA Controller'!M2:M100,"Sí*"),1)` | `[calculado %]` | `100%` | `[estado]` |
| Actividades con transferencias internacionales (`A.1.5.2`) | `=CONTAR.SI.CONJUNTO('ROPA Controller'!J2:J100,"<>No aplica",'ROPA Controller'!J2:J100,"<>")` | `[calculado]` | `100% con mecanismo válido` | `[estado]` |
| Actividades con plazo de conservación definido (`A.1.4.8`) | `=CONTARA('ROPA Controller'!K2:K100)` | `[calculado]` | `100%` | `[estado]` |

---

## 5. Notas de implementación para libro Excel (.xlsx)

Para generar o mantener la versión en hoja de cálculo `.xlsx` de esta plantilla, aplique las siguientes reglas:

1. **Pestañas obligatorias**: `ROPA Controller`, `Bases legales y categorías` y `Resumen KPIs`.
2. **Validación de datos**:
   - Columna `Base legal` (`E`): lista desplegable vinculada al rango `'Bases legales y categorías'!$B$2:$B$7`.
   - Columna `¿Requiere DPIA?` (`M`): lista `Sí - Pendiente,Sí - Completada,No aplica`.
   - Columna `Estado` (`N`): lista `Activo,En revisión,Suspendido,Retirado`.
3. **Formato condicional**:
   - Resaltar en rojo las filas donde `¿Requiere DPIA? = "Sí - Pendiente"`.
   - Resaltar en ámbar las filas donde `Estado = "En revisión"` o falte el `Plazo de conservación`.
4. **Fórmulas**: Usar referencias estructuradas o rangos dinámicos (`CONTARA`, `CONTAR.SI`, `CONTAR.SI.CONJUNTO`, `SI.ERROR`) en la hoja `Resumen KPIs`.
5. **Protección (`A.3.14`)**: Habilitar control de versiones y restringir la edición de la hoja `Bases legales y categorías` y las celdas con fórmulas en `Resumen KPIs`.

---

## 6. Control del registro y aprobación

| **Nombre del registro** | **Ubicación de archivo** | **Responsable del archivo** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Registro de actividades de tratamiento (ROPA Controller) | `[ruta en repositorio / Intranet segura]` | `[cargo del responsable]` | Control de acceso basado en roles (`A.3.9`), cifrado en reposo, registro de cambios (`A.3.25`) y copias de seguridad (`A.3.24`). | `[p. ej., mientras dure el tratamiento + X años según ley]` |

**Aprobación del documento:**

`[cargo del aprobador]`

`[nombre del aprobador]`

_________________________

`[firma]`

---
> **Pie de página:** `Registro de actividades de tratamiento (ROPA) — PII Controller` | `ver. [versión] del [fecha]` | `Página [X] de [Y]`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Inserte aquí el logotipo oficial de la organización. En documentos electrónicos de uso interno puede omitirse si el encabezado corporativo ya lo incluye.
[^c2]: **Marco Marquez:** Esta plantilla responde a **ISO/IEC 27701:2025, Tabla A.1, control A.1.2.9** (*Records related to processing PII*) y guía **B.1.2.9**. Debe mantenerse actualizada cada vez que se incorpore un nuevo tratamiento o se modifique uno existente.
[^c3]: **Marco Marquez:** Asigne un código único conforme al procedimiento de control de información documentada (cláusula `7.5.2`).
[^c4]: **Marco Marquez:** De acuerdo con la guía `B.1.2.9`, el inventario debe contar con un propietario designado responsable de su exactitud e integridad.
[^c5]: **Marco Marquez:** Adapte los códigos y referencias legales de esta hoja a la jurisdicción o jurisdicciones aplicables a la organización (cláusula `4.2` y control `A.3.13`).
[^c6]: **Marco Marquez:** Las fórmulas mostradas utilizan sintaxis de Excel en español (`CONTARA`, `CONTAR.SI`, `SI.ERROR`). En entornos en inglés utilice `COUNTA`, `COUNTIF`, `COUNTIFS` e `IFERROR`.
