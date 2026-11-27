> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c1]**

**[nombre de la organización]**

# Procedimiento y Registro de Consentimiento y Aviso de Privacidad[^c2]

| Campo | Valor |
| --- | --- |
| Código[^c3]: | `[código del documento]` |
| Versión: | `[versión]` |
| Fecha de la versión: | `[DD-MM-AAAA]` |
| Creado por: | `[nombre y cargo]` |
| Aprobado por: | `[nombre y cargo]` |
| Nivel de confidencialidad: | `[nivel de confidencialidad]` |
| Rol PIMS aplicable: | Responsable del tratamiento (PII Controller) — ISO/IEC 27701:2025 (`A.1.2.4`, `A.1.2.5`, `A.1.3.3`–`A.1.3.5`) |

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
- [2. Reglas de obtención, granularidad y prueba del consentimiento (A.1.2.4 – A.1.2.5)](#2-reglas-de-obtención-granularidad-y-prueba-del-consentimiento-a124--a125)
- [3. Simetría y gestión de modificación o revocación (A.1.3.5)](#3-simetría-y-gestión-de-modificación-o-revocación-a135)
- [4. Requisitos mínimos del Aviso de Privacidad (A.1.3.3 – A.1.3.4)](#4-requisitos-mínimos-del-aviso-de-privacidad-a133--a134)
- [5. Plantilla de Aviso de Privacidad en blanco](#5-plantilla-de-aviso-de-privacidad-en-blanco)
- [6. Registro de Evidencias de Consentimiento (Consent Ledger)](#6-registro-de-evidencias-de-consentimiento-consent-ledger)
- [7. Gestión de registros y aprobación](#7-gestión-de-registros-y-aprobación)
- [Notas y comentarios de la plantilla](#notas-y-comentarios-de-la-plantilla)

---

## 1. Objetivo, alcance y referencias

Este documento establece las reglas operativas para determinar cuándo y cómo obtener el consentimiento de los titulares de PII, registrar sus evidencias, habilitar su modificación o revocación y redactar avisos de privacidad transparentes conforme a **ISO/IEC 27701:2025** (`A.1.2.4`, `A.1.2.5`, `A.1.3.3`, `A.1.3.4` y `A.1.3.5`).

Aplica a todos los puntos de captura de PII (formularios web, aplicaciones móviles, contratos físicos, atención telefónica o presencial) operados por `[nombre de la organización]` como Responsable del tratamiento.

## 2. Reglas de obtención, granularidad y prueba del consentimiento (`A.1.2.4` – `A.1.2.5`)

Cuando la base legal identificada en el ROPA (`A.1.2.3`) sea el **consentimiento**, deberá cumplirse obligatoriamente con lo siguiente:

1. **Consentimiento libre y sin condicionamiento indebido**: No se condicionará la prestación de un servicio o ejecución de un contrato a la aceptación de finalidades secundarias (p. ej., publicidad o cesiones comerciales) no necesarias para el servicio (`A.1.2.4`).
2. **Acción afirmativa clara (Opt-in)**: Quedan prohibidas las casillas premarcadas, el silencio o la inacción como señal de aceptación (`A.1.4.2` privacidad por defecto).
3. **Granularidad por finalidad**: Cada finalidad distinta (p. ej., comunicaciones comerciales, perfilado, cesión a socios) deberá contar con un selector independiente.
4. **Capacidad y verificación**: Si el tratamiento involucra menores de edad según la jurisdicción aplicable, deberá recabarse y verificarse la autorización del titular de la patria potestad o tutela.
5. **Trazabilidad demostrable (`A.1.2.5`)**: Todo consentimiento obtenido deberá quedar registrado con identificador de titular, versión exacta del Aviso de Privacidad aceptado, finalidad específica, fecha/hora (timestamp), canal y evidencia técnica o documental.

## 3. Simetría y gestión de modificación o revocación (`A.1.3.5`)

1. **Principio de simetría de canal**: Retirar o modificar el consentimiento debe ser tan sencillo como otorgarlo y utilizar el mismo canal o uno equivalente (p. ej., si se recabó por sitio web o correo electrónico, la revocación debe habilitarse por sitio web o correo electrónico, sin exigir llamadas telefónicas ni fax, conforme a `B.1.3.5`).
2. **Plazo de atención**: Toda solicitud de revocación o restricción será ejecutada en un plazo máximo de `[X días hábiles / horas]` y registrada en el *Consent Ledger* de manera equivalente al otorgamiento inicial.
3. **Efectos y notificación a terceros (`A.1.3.8`)**: La revocación no afecta la licitud del tratamiento previo, pero prohíbe cualquier nuevo tratamiento o uso de resultados previos (p. ej., perfiles ya generados) y obliga a notificar a los terceros o encargados receptores de la PII.

## 4. Requisitos mínimos del Aviso de Privacidad (`A.1.3.3` – `A.1.3.4`)

De acuerdo con `A.1.3.3`, `A.1.3.4` y la guía `B.1.3.3`–`B.1.3.4`, la información proporcionada al titular debe ser concisa, transparente, inteligible, en lenguaje claro y **permanentemente accesible** antes o en el momento de la recolección:

| **N.º** | **Elemento obligatorio del Aviso (`B.1.3.3`)** | **Verificación** |
| --- | --- | --- |
| 1 | Identidad y datos de contacto del Responsable del tratamiento y, si aplica, de su representante o DPO. | `[ ]` |
| 2 | Finalidades específicas del tratamiento (`A.1.2.2`). | `[ ]` |
| 3 | Base legal de cada tratamiento (`A.1.2.3`) y, si es interés legítimo, su descripción. | `[ ]` |
| 4 | Origen de la PII (si no se obtuvo directamente del titular). | `[ ]` |
| 5 | Carácter obligatorio o facultativo del suministro de PII y consecuencias de no proporcionarla. | `[ ]` |
| 6 | Destinatarios o categorías de destinatarios de la PII. | `[ ]` |
| 7 | Transferencias internacionales previstas, países/organizaciones y garantías (`A.1.5.2`–`A.1.5.3`). | `[ ]` |
| 8 | Plazo de conservación o criterios para determinarlo (`A.1.4.8`). | `[ ]` |
| 9 | Derechos del titular (`A.1.3.6`–`A.1.3.9`) y canal accesible para ejercerlos (`A.1.3.2`). | `[ ]` |
| 10 | Derecho y mecanismo de revocación del consentimiento (`A.1.3.5`). | `[ ]` |
| 11 | Existencia de decisiones automatizadas o elaboración de perfiles (`A.1.3.11`). | `[ ]` |
| 12 | Derecho a presentar una reclamación ante la autoridad de control competente y forma de hacerlo. | `[ ]` |
| 13 | Momento/frecuencia de provisión ("just-in-time" o actualización ante cambios de finalidad). | `[ ]` |

---

## 5. Plantilla de Aviso de Privacidad en blanco

> *Texto base editable para publicación en web, formularios o contratos (`A.1.3.4`):*

**AVISO DE PRIVACIDAD — `[nombre de la organización]`** *(Versión `[versión]` — Vigente desde `[DD-MM-AAAA]`)*

1. **Identidad y contacto del Responsable (`A.1.3.4`)**: `[razón social completa]`, con domicilio en `[dirección física]`, correo de privacidad `[correo@organizacion.com]` y Oficial de Protección de Datos / Contacto PIMS en `[contacto DPO]`.
2. **Datos personales que tratamos y su origen**: Tratamos las siguientes categorías de PII: `[enumerar categorías de PII]`. Cuando los datos no se obtienen directamente de usted, proceden de `[fuente / categoría de origen]`.
3. **Finalidades y bases legales (`A.1.2.2` – `A.1.2.3`)**:
   - Finalidad primaria: `[describir finalidad]` — Base legal: `[p. ej., ejecución de contrato / obligación legal]`. *(Suministro obligatorio; sin estos datos no es posible `[consecuencia]`).*
   - Finalidad secundaria (opcional): `[p. ej., envío de promociones / analítica]` — Base legal: Consentimiento expreso del titular.
4. **Destinatarios y transferencias internacionales (`A.1.5.2`–`A.1.5.3`)**: Sus datos podrán compartirse con `[categorías de destinatarios / encargados]`. En caso de transferencia hacia `[países / organizaciones internacionales]`, aplicamos `[mecanismo legal: cláusulas contractuales tipo / decisión de adecuación / normas corporativas vinculantes]`.
5. **Plazo de conservación (`A.1.4.8`)**: Conservaremos sus datos durante `[plazo o criterio de conservación]`, tras lo cual serán suprimidos o anonimizados de forma segura (`A.1.4.6`).
6. **Decisiones automatizadas (`A.1.3.11`)**: `[Indicar si existen decisiones basadas únicamente en tratamiento automatizado, su lógica aplicada y el derecho a solicitar intervención humana, o indicar "No realizamos decisiones basadas únicamente en tratamiento automatizado"]`.
7. **Sus derechos y revocación del consentimiento (`A.1.3.5` – `A.1.3.10`)**: Puede acceder, rectificar, suprimir, oponerse, solicitar copia/portabilidad o **modificar/revocar su consentimiento en cualquier momento** escribiendo a `[correo o enlace web de autoservicio]` (canal equivalente al de recolección).
8. **Reclamaciones**: Si considera vulnerados sus derechos, puede presentar una reclamación ante `[nombre y enlace de la autoridad de protección de datos]`.
9. **Actualizaciones del Aviso**: Cualquier ampliación de finalidades será notificada oportunamente por `[canal de notificación]` antes de aplicar el nuevo tratamiento.

---

## 6. Registro de Evidencias de Consentimiento (*Consent Ledger*)

| **ID Evidencia** | **ID Titular (seudonimizado)** | **Finalidad específica (`A.1.2.2`)** | **Versión del Aviso aceptado** | **Estado (`Otorgado` / `Modificado` / `Revocado`)** | **Fecha y hora (UTC/Local)** | **Canal de captura / revocación** | **Evidencia técnica / documental (log, hash, formulario)** | **Terceros notificados tras revocación (`A.1.3.8`)** | **Responsable** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |

---

## 7. Gestión de registros y aprobación

| **Nombre del registro** | **Ubicación de archivo** | **Responsable** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Registro de Evidencias de Consentimiento (*Consent Ledger*) | `[base de datos / repositorio PIMS]` | `[cargo del responsable]` | Integridad mediante registros inmutables (`A.3.25`), acceso restringido (`A.3.9`) y respaldo (`A.3.24`). | `[duración del consentimiento + plazo legal de prescripción]` |
| Versiones históricas de Avisos de Privacidad | `[repositorio documental]` | `[cargo del responsable]` | Control de versiones (`7.5.3`) e historial de vigencia. | `[plazo legal de prescripción]` |

**Aprobación del documento:**

`[cargo del aprobador]`

`[nombre del aprobador]`

_________________________

`[firma]`

---
> **Pie de página:** `Procedimiento y Registro de Consentimiento y Aviso de Privacidad` | `ver. [versión] del [fecha]` | `Página [X] de [Y]`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Inserte aquí el logotipo oficial de la organización.
[^c2]: **Marco Marquez:** Esta plantilla implementa los controles **A.1.2.4**, **A.1.2.5**, **A.1.3.3**, **A.1.3.4** y **A.1.3.5** de **ISO/IEC 27701:2025** (Tabla A.1 y Anexo B).
[^c3]: **Marco Marquez:** Asigne un código único conforme al procedimiento de control de información documentada (`7.5.2`).
[^c4]: **Marco Marquez:** Indique la razón social completa de la organización Responsable del tratamiento.
[^c5]: **Marco Marquez:** No solicite consentimiento cuando exista otra base legal aplicable (obligación legal o ejecución contractual), para evitar el sobre-consentimiento.
[^c6]: **Marco Marquez:** Toda casilla de aceptación debe mostrarse desmarcada por defecto y requerir acción afirmativa explícita (opt-in).
[^c7]: **Marco Marquez:** Verifique la edad mínima legal aplicable en su jurisdicción y recabe autorización verificable del padre o tutor cuando corresponda.
[^c8]: **Marco Marquez:** Revocar el consentimiento debe ser igual de fácil y accesible que otorgarlo, usando el mismo canal o uno equivalente (A.1.3.5).
[^c9]: **Marco Marquez:** Defina un plazo operativo breve (p. ej., 24 a 48 horas o máximo 5 días hábiles) para cesar el tratamiento tras la revocación.
[^c10]: **Marco Marquez:** Adapte este texto base para cada proceso o formulario específico, asignando un código de versión único (p. ej., AVISO-WEB-v1.0).
[^c11]: **Marco Marquez:** Conserve evidencia probatoria inmutable (timestamp, versión exacta del aviso aceptado, canal y hash SHA-256 o acta firmada).
[^c12]: **Marco Marquez:** Registre aquí la fecha y evidencia de notificación a terceros cesionarios o encargados cuando un titular revoque su consentimiento (A.1.3.8).
