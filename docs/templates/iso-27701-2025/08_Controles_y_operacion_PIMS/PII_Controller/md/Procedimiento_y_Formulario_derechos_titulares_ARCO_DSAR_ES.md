> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c1]**

**[nombre de la organización]**

# Procedimiento y Formulario de Atención de Derechos de Titulares (ARCO / DSAR)[^c2]

| Campo | Valor |
| --- | --- |
| Código[^c3]: | `[código del documento]` |
| Versión: | `[versión]` |
| Fecha de la versión: | `[DD-MM-AAAA]` |
| Creado por: | `[nombre y cargo]` |
| Aprobado por: | `[nombre y cargo]` |
| Nivel de confidencialidad: | `[nivel de confidencialidad]` |
| Rol PIMS aplicable: | Responsable del tratamiento (PII Controller) — ISO/IEC 27701:2025 (`A.1.3.2`, `A.1.3.6`–`A.1.3.11`) |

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

- [1. Objetivo, alcance y canales de recepción (A.1.3.2)](#1-objetivo-alcance-y-canales-de-recepción-a132)
- [2. Verificación de identidad y plazos de respuesta (A.1.3.10)](#2-verificación-de-identidad-y-plazos-de-respuesta-a1310)
- [3. Flujo de atención según tipo de derecho (A.1.3.6 – A.1.3.11)](#3-flujo-de-atención-según-tipo-de-derecho-a136--a1311)
- [4. Notificación a terceros y encargados (A.1.3.8)](#4-notificación-a-terceros-y-encargados-a138)
- [5. Registro de Solicitudes de Derechos de Titulares (DSAR)](#5-registro-de-solicitudes-de-derechos-de-titulares-dsar)
- [6. Gestión de registros y aprobación](#6-gestión-de-registros-y-aprobación)
- [7. Apéndice: Formulario de Solicitud de Derechos de Titulares (ARCO / DSAR)](#7-apéndice-formulario-de-solicitud-de-derechos-de-titulares-arco--dsar)
- [Notas y comentarios de la plantilla](#notas-y-comentarios-de-la-plantilla)

---

## 1. Objetivo, alcance y canales de recepción (`A.1.3.2`)

Este procedimiento define los pasos, plazos y responsabilidades para recibir, validar, ejecutar y responder las solicitudes legítimas ejercidas por los titulares de PII frente a `[nombre de la organización]` en su rol de **Responsable del tratamiento (PII Controller)**, en cumplimiento de **ISO/IEC 27701:2025** (`A.1.3.2` y `A.1.3.6`–`A.1.3.11`).

Los canales habilitados serán coherentes con el canal usado para recolectar los datos (`B.1.3.2`): `[portal web / correo electrónico de privacidad / formulario físico en sede]`.

## 2. Verificación de identidad y plazos de respuesta (`A.1.3.10`)

1. **Verificación proporcional de identidad**: Antes de divulgar, modificar o eliminar PII, el responsable asignado verificará que el solicitante es el titular (o su representante legal acreditado) evitando solicitar datos adicionales excesivos (`B.1.3.9`). En caso de duda razonable sobre la identidad, se suspenderá el plazo hasta recibir validación mínima.
2. **Plazos de atención**:
   - **Acuse de recibo**: Dentro de `[X horas / días hábiles]` desde la recepción.
   - **Respuesta ordinaria**: Dentro de `[X días hábiles / calendario según ley aplicable]` desde la verificación de identidad.
   - **Prórroga excepcional**: Hasta `[X días adicionales]` por complejidad o volumen de solicitudes, notificando motivadamente al titular antes del vencimiento del plazo inicial (`B.1.3.10`).
3. **Gratuidad y solicitudes infundadas/excesivas**: El ejercicio de derechos es gratuito, salvo solicitudes manifiestamente infundadas o repetitivas en las que la ley permita aplicar un cargo administrativo o denegación motivada (`B.1.3.10`).

## 3. Flujo de atención según tipo de derecho (`A.1.3.6` – `A.1.3.11`)

| **Derecho / Control ISO/IEC 27701:2025** | **Acciones operativas requeridas** | **Responsable** | **Criterio de cierre** |
| --- | --- | --- | --- |
| **Acceso y copia de PII** (`A.1.3.7`, `A.1.3.9`) | Confirmar si se tratan datos, entregar detalle del tratamiento y copia en formato estructurado, de uso común y lectura mecánica cuando aplique portabilidad (`B.1.3.9`). Si los datos ya fueron eliminados por retención (`A.1.4.8`), informar al titular. | `[cargo]` | Copia entregada por canal seguro (`A.1.4.10`) |
| **Rectificación / Corrección** (`A.1.3.7`) | Verificar inexactitud o carácter incompleto, actualizar sistemas internos y comunicar cambios (o razones de negativa en caso de disputa) al titular (`B.1.3.7`). | `[cargo]` | Dato actualizado y terceros informados (`A.1.3.8`) |
| **Supresión / Eliminación** (`A.1.3.7`) | Verificar que no exista obligación legal de conservación, suprimir o anonimizar (`A.1.4.6`) en producción, copias temporales (`A.1.4.7`) y notificar a terceros (`A.1.3.8`). | `[cargo]` | Acta/log de supresión o negativa motivada |
| **Oposición** (`A.1.3.6`) | Evaluar motivo legítimo del titular (o cese inmediato e incondicional si es marketing directo) y registrar la restricción en sistemas (`B.1.3.6`). | `[cargo]` | Cese del tratamiento registrado |
| **Modificación / Revocación de consentimiento** (`A.1.3.5`) | Aplicar simetría de canal, detener nuevos tratamientos y actualizar el *Consent Ledger* (`A.1.2.5`). | `[cargo]` | Consentimiento actualizado en sistema |
| **Portabilidad / Transferencia directa** (`A.1.3.9`) | Cuando sea técnicamente factible y lo solicite el titular, transmitir copia estructurada directamente a otro responsable (`B.1.3.9`). | `[cargo]` | Transferencia verificada |
| **Decisiones automatizadas** (`A.1.3.11`) | Informar existencia y lógica aplicada, permitir impugnación, oposición y garantizar **intervención humana** para revisar la decisión (`B.1.3.11`). | `[cargo]` | Revisión humana documentada |

## 4. Notificación a terceros y encargados (`A.1.3.8`)

Toda rectificación, supresión, oposición o revocación de consentimiento deberá comunicarse sin demora a los **encargados del tratamiento (`A.1.2.7`) y terceros receptores** identificados en el Registro de Transferencias (`A.1.5.4`) y Divulgaciones (`A.1.5.5`). Deberá conservarse evidencia del **acuse de recibo y confirmación de ejecución** por parte del tercero (`B.1.3.8`).

## 5. Registro de Solicitudes de Derechos de Titulares (DSAR)

| **ID Solicitud** | **Fecha recepción** | **Canal** | **Tipo de derecho (`A.1.3.5`–`A.1.3.11`)** | **Identidad verificada (Sí/No)** | **Fecha límite legal** | **¿Notificación a terceros (`A.1.3.8`)?** | **Fecha respuesta final** | **Sentido de resolución** | **Responsable** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |

## 6. Gestión de registros y aprobación

| **Nombre del registro** | **Ubicación de archivo** | **Responsable** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Formularios y Registro de Solicitudes DSAR | `[repositorio seguro PIMS]` | `[cargo]` | Acceso restringido (`A.3.9`), cifrado, minimización de copias de documentos de identidad (`A.1.4.2`). | `[plazo legal de prescripción]` |

**Aprobación del documento:**

`[cargo del aprobador]`

`[nombre del aprobador]`

_________________________

`[firma]`

---

## 7. Apéndice: Formulario de Solicitud de Derechos de Titulares (ARCO / DSAR)

<table>
  <tr>
    <th colspan="4">SOLICITUD DE EJERCICIO DE DERECHOS SOBRE PII — N.º de Radicado: [________]</th>
  </tr>
  <tr>
    <td colspan="2"><strong>Fecha de recepción:</strong> [DD-MM-AAAA]</td>
    <td colspan="2"><strong>Canal de ingreso:</strong> [Web / Correo / Presencial]</td>
  </tr>
  <tr>
    <th colspan="4">1. Datos del Titular (PII Principal)</th>
  </tr>
  <tr>
    <td colspan="2"><strong>Nombres y apellidos completos:</strong></td>
    <td colspan="2"><strong>Documento de identidad / N.º:</strong></td>
  </tr>
  <tr>
    <td colspan="2"><strong>Correo electrónico para respuesta:</strong></td>
    <td colspan="2"><strong>Teléfono de contacto:</strong></td>
  </tr>
  <tr>
    <td colspan="4"><strong>Actúa mediante representante legal:</strong> [ ] No &nbsp;&nbsp; [ ] Sí (Nombre del representante y documento acreditativo adjunto):</td>
  </tr>
  <tr>
    <th colspan="4">2. Derecho(s) que ejerce (marcar con X — ISO/IEC 27701:2025)</th>
  </tr>
  <tr>
    <td>[ ] Acceso (<code>A.1.3.7</code>)</td>
    <td>[ ] Copia / Portabilidad (<code>A.1.3.9</code>)</td>
    <td>[ ] Rectificación (<code>A.1.3.7</code>)</td>
    <td>[ ] Supresión / Cancelación (<code>A.1.3.7</code>)</td>
  </tr>
  <tr>
    <td>[ ] Oposición (<code>A.1.3.6</code>)</td>
    <td>[ ] Revocación de consentimiento (<code>A.1.3.5</code>)</td>
    <td colspan="2">[ ] Revisión humana de decisión automatizada (<code>A.1.3.11</code>)</td>
  </tr>
  <tr>
    <th colspan="4">3. Detalle claro y preciso de la solicitud</th>
  </tr>
  <tr>
    <td colspan="4"><em>(Especifique los datos afectados, la corrección solicitada, el formato deseado de copia o los motivos de oposición/impugnación):</em><br><br><br></td>
  </tr>
  <tr>
    <td colspan="4"><strong>Firma del titular / solicitante<sup>[c4]</sup>:</strong> _____________________________ &nbsp;&nbsp; <strong>Fecha:</strong> [DD-MM-AAAA]</td>
  </tr>
  <tr>
    <th colspan="4">4. Uso exclusivo de la organización (Gestión interna y control A.1.3.8 / A.1.3.10)</th>
  </tr>
  <tr>
    <td><strong>Identidad verificada:</strong><br>[ ] Sí &nbsp; [ ] No</td>
    <td><strong>Método de verificación:</strong><br>[____________________]</td>
    <td><strong>Fecha límite de respuesta:</strong><br>[DD-MM-AAAA]</td>
    <td><strong>Responsable asignado:</strong><br>[Nombre y cargo]</td>
  </tr>
  <tr>
    <td colspan="4"><strong>Terceros / Encargados notificados (<code>A.1.3.8</code>) y fecha de acuse de recibo:</strong><br>[Indicar proveedores/terceros notificados o "No aplica"]</td>
  </tr>
  <tr>
    <td colspan="3"><strong>Resolución final adoptada y resumen de respuesta enviada:</strong><br>[ ] Procedente total &nbsp; [ ] Procedente parcial &nbsp; [ ] Improcedente (motivo):</td>
    <td><strong>Fecha de cierre y firma DPO/Resp.:</strong><br>[DD-MM-AAAA]<br>___________________</td>
  </tr>
</table>

---
> **Pie de página:** `Procedimiento y Formulario de Atención de Derechos de Titulares (ARCO / DSAR)` | `ver. [versión] del [fecha]` | `Página [X] de [Y]`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Inserte aquí el logotipo oficial de la organización.
[^c2]: **Marco Marquez:** Esta plantilla implementa los controles **A.1.3.2** y **A.1.3.6** a **A.1.3.11** (incluyendo **A.1.3.5** para revocación) de **ISO/IEC 27701:2025** (Tabla A.1 y Anexo B).
[^c3]: **Marco Marquez:** Asigne un código único conforme al procedimiento de control de información documentada (`7.5.2`).
[^c4]: **Marco Marquez:** Marco Marquez: Nota guía c4.
[^c5]: **Marco Marquez:** Indique el nombre oficial de la organización.
[^c6]: **Marco Marquez:** Verifique la identidad del solicitante antes de entregar o modificar PII, evitando solicitar datos excesivos adicionales.
[^c7]: **Marco Marquez:** Ajuste los plazos máximos de respuesta (p. ej., 20 días para Acceso y 10 días para Rectificación/Cancelación/Oposición en Perú, o según su legislación).
[^c8]: **Marco Marquez:** Si rectifica, suprime o revoca PII compartida con terceros o encargados, debe notificarles formalmente para que repliquen la acción.
[^c9]: **Marco Marquez:** Si existen decisiones automatizadas o perfilado, garantice el derecho del titular a solicitar revisión e intervención humana.
[^c10]: **Marco Marquez:** Habilite este formulario tanto en formato digital como presencial para asegurar accesibilidad sin barreras (A.1.3.2).
