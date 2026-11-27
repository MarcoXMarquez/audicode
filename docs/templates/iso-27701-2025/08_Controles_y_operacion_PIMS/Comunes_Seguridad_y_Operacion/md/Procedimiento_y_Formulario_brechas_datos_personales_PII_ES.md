> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c1]**

**[nombre de la organización]**

# Procedimiento y Formulario de Gestión de Brechas de Datos Personales (PII)[^c2]

| Campo | Valor |
| --- | --- |
| Código[^c3]: | `[código del documento]` |
| Versión: | `[versión]` |
| Fecha de la versión: | `[DD-MM-AAAA]` |
| Creado por: | `[nombre y cargo]` |
| Aprobado por: | `[nombre y cargo]` |
| Nivel de confidencialidad: | `[nivel de confidencialidad]` |
| Rol PIMS aplicable: | Común — Responsable (PII Controller) y Encargado (PII Processor) — ISO/IEC 27701:2025 (`A.3.11`, `A.3.12`, Guía `B.3.11`–`B.3.12`) |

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

- [1. Objetivo, alcance y preparación (A.3.11)](#1-objetivo-alcance-y-preparación-a311)
- [2. Detección, triaje y contención inicial (A.3.12)](#2-detección-triaje-y-contención-inicial-a312)
- [3. Evaluación de riesgo para los titulares](#3-evaluación-de-riesgo-para-los-titulares)
- [4. Protocolo de notificación según rol PIMS (B.3.12)](#4-protocolo-de-notificación-según-rol-pims-b312)
- [5. Preservación de evidencias y registro forense (B.3.12)](#5-preservación-de-evidencias-y-registro-forense-b312)
- [6. Gestión de registros y aprobación](#6-gestión-de-registros-y-aprobación)
- [7. Apéndice: Formulario de Registro y Notificación de Brecha de PII](#7-apéndice-formulario-de-registro-y-notificación-de-brecha-de-pii)
- [Notas y comentarios de la plantilla](#notas-y-comentarios-de-la-plantilla)

---

## 1. Objetivo, alcance y preparación (`A.3.11`)

Este procedimiento define el proceso de planificación, detección, contención, evaluación, notificación y registro de incidentes de seguridad que involucren o puedan involucrar una **brecha de PII** (destrucción, pérdida, alteración, divulgación o acceso no autorizado), conforme a **ISO/IEC 27701:2025** (`A.3.11`, `A.3.12` y guías `B.3.11`–`B.3.12`).

Aplica a todo el personal, sistemas, instalaciones, encargados y subencargados de `[nombre de la organización]`. Conforme a `A.3.11`, la organización mantiene un equipo designado de respuesta (`[CSIRT / Comité de Respuesta a Brechas]`), canales de reporte interno 24/7 (`[correo / teléfono / mesa de ayuda]`) y simulacros periódicos.

## 2. Detección, triaje y contención inicial (`A.3.12`)

1. **Reporte inmediato**: Cualquier empleado, proveedor o subencargado que detecte un evento sospechoso con potencial impacto sobre PII debe reportarlo de inmediato (en un máximo de `[X horas]`) al canal de incidentes.
2. **Triaje: evento vs. brecha de PII (`B.3.12` Nota 1)**: El equipo de incidentes determinará si se trata de un evento de seguridad sin compromiso real ni probabilidad significativa de acceso no autorizado a PII (p. ej., escaneo de puertos o intentos fallidos bloqueados) o si constituye una **brecha de PII** que activa este procedimiento.
3. **Contención técnica**: Aislar sistemas afectados, revocar credenciales comprometidas (`A.3.8`–`A.3.9`), bloquear accesos externos y preservar logs y memoria volátil (`A.3.25`).

## 3. Evaluación de riesgo para los titulares

Para cada brecha confirmada, el DPO/Privacidad y el Responsable de Seguridad evaluarán el nivel de riesgo sobre los derechos y libertades de los titulares considerando:

| **Factor de evaluación** | **Criterios a analizar** | **Nivel resultante** |
| --- | --- | --- |
| Tipo y sensibilidad de la PII | Categorías normales vs. sensibles (salud, biometría, financieros, credenciales, menores). | `[Bajo/Medio/Alto]` |
| Facilidad de identificación y volumen | Número aproximado de titulares y registros afectados (`B.3.12` Nota 2). | `[Bajo/Medio/Alto]` |
| Circunstancias de la brecha | Indisponibilidad, pérdida, divulgación o alteración (`B.3.12`); si los datos estaban cifrados (`A.3.26`) con claves intactas. | `[Bajo/Medio/Alto]` |
| Consecuencias probables | Robo de identidad, fraude financiero, discriminación, daño físico o reputacional. | `[Bajo/Medio/Alto]` |

## 4. Protocolo de notificación según rol PIMS (`B.3.12`)

### 4.1. Cuando la organización actúa como Responsable del tratamiento (*PII Controller*)
1. **Notificación a la autoridad supervisora**: Si la brecha conlleva un riesgo para los derechos y libertades de los titulares (o según exija la ley aplicable), notificar dentro del plazo legal (p. ej., `[72 horas]` desde que se tenga constancia) mediante el canal oficial de `[autoridad competente]`. Si no se dispone de toda la información, se realizarán entregas escalonadas.
2. **Comunicación a los titulares**: Si el riesgo es **alto**, comunicar sin dilación indebida en lenguaje claro y sencillo (`B.3.12` Nota 2), salvo que existan exenciones legales (p. ej., cifrado eficaz previo o medidas posteriores que eliminen el alto riesgo).
3. **Contenido mínimo de la notificación (`B.3.12` Nota 2)**: punto de contacto (DPO/Privacidad), descripción y consecuencias probables de la brecha, número aproximado de individuos y registros afectados, y medidas adoptadas o previstas para mitigar efectos adversos.

### 4.2. Cuando la organización actúa como Encargado del tratamiento (*PII Processor*)
1. **Notificación obligatoria al Cliente (*Controller*)**: Notificar al Cliente **sin dilación indebida** tan pronto como se descubra la brecha y dentro del plazo máximo pactado en el DPA (`[X horas]`), proporcionando toda la información necesaria para que el Cliente cumpla sus obligaciones de notificación ante autoridades y titulares (`B.3.12`).
2. **Exclusiones contractuales (`B.3.12`)**: Documentar si la brecha se originó en componentes bajo responsabilidad exclusiva del Cliente o del propio titular, prestando igualmente la colaboración acordada.

## 5. Preservación de evidencias y registro forense (`B.3.12`)

De acuerdo con la guía `B.3.12`, toda brecha de PII deberá quedar documentada en un registro protegido con validez regulatoria y forense (`ISO/IEC 27035`), asegurando cadena de custodia de logs (`A.3.25`), copias forenses y comunicaciones enviadas.

## 6. Gestión de registros y aprobación

| **Nombre del registro** | **Ubicación de archivo** | **Responsable** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Formularios de brechas de PII, bitácora y evidencias forenses | `[bóveda segura de incidentes / PIMS]` | `[cargo del DPO / CISO]` | Cifrado fuerte (`A.3.26`), acceso estrictamente restringido (`A.3.9`), inmutabilidad y hash de integridad. | `[plazo legal de prescripción / mínimo 5 años]` |

**Aprobación del documento:**

`[cargo del aprobador]`

`[nombre del aprobador]`

_________________________

`[firma]`

---

## 7. Apéndice: Formulario de Registro y Notificación de Brecha de PII

<table>
  <tr>
    <th colspan="4">REGISTRO Y NOTIFICACIÓN DE BRECHA DE DATOS PERSONALES (PII) — Código de Incidente: [BRE-AAAA-NNN]</th>
  </tr>
  <tr>
    <td colspan="2"><strong>Rol PIMS de la organización:</strong><br>[ ] PII Controller &nbsp;&nbsp; [ ] PII Processor (Cliente: ____________)</td>
    <td colspan="2"><strong>Clasificación de impacto (<code>B.3.12</code>):</strong><br>[ ] Indisponibilidad &nbsp; [ ] Pérdida &nbsp; [ ] Divulgación &nbsp; [ ] Alteración</td>
  </tr>
  <tr>
    <th colspan="4">1. Detección y reporte inicial (Campos obligatorios B.3.12)</th>
  </tr>
  <tr>
    <td><strong>Fecha/hora de ocurrencia (aprox.):</strong><br>[DD-MM-AAAA HH:MM]</td>
    <td><strong>Fecha/hora de detección:</strong><br>[DD-MM-AAAA HH:MM]</td>
    <td><strong>Nombre de quien reporta:</strong><br>[Nombre y cargo/entidad]</td>
    <td><strong>A quién se reportó:</strong><br>[Nombre/Equipo receptor]</td>
  </tr>
  <tr>
    <td colspan="4"><strong>Descripción detallada del incidente y periodo temporal:</strong><br>[Sistemas/servicios involucrados, causa raíz preliminar, vector de ataque o error humano y duración del incidente]<br><br></td>
  </tr>
  <tr>
    <th colspan="4">2. PII comprometida, alcance y evaluación de riesgo</th>
  </tr>
  <tr>
    <td colspan="2"><strong>Descripción de la PII comprometida (si se conoce):</strong><br>[Categorías normales / sensibles, estado de cifrado]</td>
    <td><strong>N.º aprox. de titulares afectados:</strong><br>[________]</td>
    <td><strong>N.º aprox. de registros afectados:</strong><br>[________]</td>
  </tr>
  <tr>
    <td colspan="2"><strong>Consecuencias reales o probables del incidente:</strong><br>[Impacto para titulares y para la organización/cliente]</td>
    <td colspan="2"><strong>Nivel de riesgo para los titulares:</strong><br>[ ] Bajo &nbsp; [ ] Medio &nbsp; [ ] Alto (Notificación obligatoria)</td>
  </tr>
  <tr>
    <th colspan="4">3. Contención, resolución y recuperación (B.3.12)</th>
  </tr>
  <tr>
    <td colspan="3"><strong>Pasos tomados para contener, resolver el incidente y recuperar los datos:</strong><br>[Acciones técnicas/organizativas, datos recuperados y estado de preservación de evidencias forenses]<br><br></td>
    <td><strong>Persona a cargo de la resolución:</strong><br>[Nombre y cargo]</td>
  </tr>
  <tr>
    <th colspan="4">4. Trazabilidad de notificaciones realizadas (Autoridad / Titulares / Cliente — B.3.12)</th>
  </tr>
  <tr>
    <td><strong>Notificación a Autoridad Supervisora (Controller):</strong><br>[ ] Sí &nbsp; [ ] No aplica<br>Fecha/hora: [________]<br>N.º Ref.: [________]</td>
    <td><strong>Notificación a Titulares (Controller):</strong><br>[ ] Sí &nbsp; [ ] No aplica<br>Fecha/hora: [________]<br>Canal: [________]</td>
    <td><strong>Notificación al Cliente (Processor):</strong><br>[ ] Sí &nbsp; [ ] No aplica<br>Fecha/hora: [________]<br>SLA cumplido: [ ] Sí [ ] No</td>
    <td><strong>Punto de contacto informado en avisos:</strong><br>[Nombre/Correo/Teléfono DPO]</td>
  </tr>
  <tr>
    <th colspan="4">5. Cierre, lecciones aprendidas y firmas</th>
  </tr>
  <tr>
    <td colspan="4"><strong>Acciones correctivas vinculadas (cláusula <code>10.2</code>) y evidencias archivadas:</strong><br>[ID de medida correctiva / ruta de archivo forense]<br></td>
  </tr>
  <tr>
    <td colspan="2"><strong>Responsable de Seguridad / Incidentes:</strong><br>Nombre: [________________]<br>Firma: _____________________ &nbsp; Fecha: [DD-MM-AAAA]</td>
    <td colspan="2"><strong>DPO / Responsable de Privacidad:</strong><br>Nombre: [________________]<br>Firma: _____________________ &nbsp; Fecha: [DD-MM-AAAA]</td>
  </tr>
</table>

---
> **Pie de página:** `Procedimiento y Formulario de Gestión de Brechas de Datos Personales (PII)` | `ver. [versión] del [fecha]` | `Página [X] de [Y]`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Inserte aquí el logotipo oficial de la organización.
[^c2]: **Marco Marquez:** Esta plantilla implementa **ISO/IEC 27701:2025, Tabla A.3, controles A.3.11 y A.3.12** y su guía detallada en **B.3.11 y B.3.12** (tanto para *PII Controllers* como para *PII Processors*).
[^c3]: **Marco Marquez:** Asigne un código único conforme al procedimiento de control de información documentada (`7.5.2`).
[^c4]: **Marco Marquez:** Indique la razón social de la organización.
[^c5]: **Marco Marquez:** Ajuste el plazo máximo de notificación a la autoridad de supervisión y/o al cliente Controller según la legislación nacional aplicable y los DPA vigentes.
[^c6]: **Marco Marquez:** Asegure la coordinación inmediata entre el equipo de respuesta a incidentes de seguridad (CSIRT/TI) y el DPO/Oficial de Privacidad.
[^c7]: **Marco Marquez:** Conserve evidencia forense inalterada (logs, hashes, cronología) para demostrar diligencia ante auditorías o autoridades.
[^c8]: **Marco Marquez:** Complete un formulario por cada incidente confirmado o sospecha grave que involucre PII.
[^c9]: **Marco Marquez:** Especifique volumen aproximado de titulares afectados y si incluye datos sensibles o menores de edad.
[^c10]: **Marco Marquez:** Registre acciones inmediatas (revocación de credenciales, aislamiento, bloqueo de accesos) y plan de remediación.
