> **Encabezado:** `Universidad Nacional de San Agustín de Arequipa (UNSA)` | `Público / Uso Interno`

**Universidad Nacional de San Agustín de Arequipa (UNSA)**

# Procedimiento y Formulario de Atención de Derechos de Titulares (ARCO / DSAR)[^c2]

| Campo | Valor |
| --- | --- |
| Código: | `PIMS-UNSA-PRO-03` |
| Versión: | `1.0` |
| Fecha de la versión: | `24-11-2026` |
| Creado por: | Oficial de Datos Personales (ODP) / Secretaría General (`05.01`) / Equipo PIMS (`AudiCode` + `GESTITEL`) |
| Aprobado por: | Dr. Richar Paredes Orue — Rector (`01.03 Rectorado`) |
| Nivel de confidencialidad: | Público / Uso Interno |
| Rol PIMS aplicable: | Responsable del tratamiento (`PII Controller`) — ISO/IEC 27701:2025 (`A.1.3.2`, `A.1.3.5`–`A.1.3.11`) |

---

## Historial de modificaciones

| **Fecha** | **Versión** | **Creado por** | **Descripción de la modificación** |
| --- | --- | --- | --- |
| `24-11-2026` | `1.0` | Equipo PIMS UNSA (`AudiCode` + `GESTITEL`) | Emisión inicial para adecuar los derechos ARCO, portabilidad, revocación simétrica gratuita y revisión humana al D.S. N.º 016-2024-JUS e ISO/IEC 27701:2025, remediando brechas de la Política UNSA 2021 e INFOUNSA. |

## Tabla de contenido

- [1. Objetivo, alcance y canales de recepción (A.1.3.2)](#1-objetivo-alcance-y-canales-de-recepción-a132)
- [2. Verificación de identidad y plazos de respuesta (A.1.3.10)](#2-verificación-de-identidad-y-plazos-de-respuesta-a1310)
- [3. Flujo de atención según tipo de derecho (A.1.3.5 – A.1.3.11)](#3-flujo-de-atención-según-tipo-de-derecho-a135--a1311)
- [4. Notificación a terceros y encargados (A.1.3.8)](#4-notificación-a-terceros-y-encargados-a138)
- [5. Registro de Solicitudes de Derechos de Titulares (DSAR)](#5-registro-de-solicitudes-de-derechos-de-titulares-dsar)
- [6. Gestión de registros y aprobación](#6-gestión-de-registros-y-aprobación)
- [7. Apéndice: Formulario de Solicitud de Derechos de Titulares (ARCO / DSAR)](#7-apéndice-formulario-de-solicitud-de-derechos-de-titulares-arco--dsar)
- [Notas y comentarios de la plantilla](#notas-y-comentarios-de-la-plantilla)

---

## 1. Objetivo, alcance y canales de recepción (`A.1.3.2`)

Este procedimiento define los pasos, plazos legales, criterios de validación y responsabilidades para recibir, tramitar, ejecutar y responder las solicitudes legítimas ejercidas por los titulares de PII (estudiantes, postulantes, egresados, graduados, docentes, personal administrativo, pensionistas, pacientes universitarios, visitantes, proveedores personas naturales y administrados) frente a la **Universidad Nacional de San Agustín de Arequipa (UNSA)**, con domicilio legal en **Calle Santa Catalina N.º 117, Cercado de Arequipa**, en su rol de **Responsable del tratamiento (`PII Controller`)**, en cumplimiento de **ISO/IEC 27701:2025** (`A.1.3.2`, `A.1.3.5`–`A.1.3.11`), la **Ley N.º 29733** y su Reglamento aprobado por **D.S. N.º 016-2024-JUS**.

### Canales gratuitos y sin asimetría técnica (`B.1.3.2`, `R-013`)

Con el fin de subsanar la asimetría y las exigencias onerosas detectadas en la auditoría sobre la Política UNSA de marzo 2021 (que remitía al derogado D.S. N.º 003-2013-JUS mencionando *"pago de la contraprestación"* y firma presencial) y la ausencia total de canal en INFOUNSA, la UNSA habilita **tres canales equivalentes y 100 % gratuitos** respetando el principio de simetría (quien proporcionó o consintió por vía digital puede ejercer sus derechos o revocar por vía digital inmediata, sin firma manuscrita ni trámite presencial):

1. **Canal Digital Autoservicio — Portal PIMS `GESTITEL` / Agente de Consentimiento (`AudiCode`):** Módulo web `ARCO / DSAR` (`arcop_routes.py`) y panel de gestión de consentimientos en Campus Virtual, Aula Virtual e INFOUNSA (incluye botón directo de revocación y enlace *"Dejar de recibir"* para comunicaciones institucionales no esenciales).
2. **Correo Electrónico Institucional de Privacidad (ODP):** `odp@unsa.edu.pe`, atendido directamente por el Oficial de Datos Personales (ODP) en coordinación con Secretaría General (`05.01`) y registrado automáticamente en `GESTITEL` (`core_arcorequest`).
3. **Mesa de Partes Virtual y Presencial (Secretaría General `05.01.01` y Filiales `07.01`):**
   - Sede Central: **Calle San Agustín N.º 115, Cercado de Arequipa** (atención presencial gratuita utilizando el formulario del Apéndice 7, de distribución libre sin pago de tasa TUPA).
   - Filiales Desconcentradas (`07.01`): Mesas de Partes de **Camaná**, **Caylloma (Pedregal)** e **Islay (Mollendo)**.

> **Distinción normativa:** Las solicitudes de **Acceso a la Información Pública** de terceros ciudadanos sobre gestión universitaria se tramitan por el **Procedimiento TUPA N.º 3 (`RCU N.º 0262-2020`, Ley N.º 27806)** a cargo del Responsable designado (**Msc. Richard Santos Huaman Flores**), mientras que las quejas sobre servicios se canalizan vía Libro de Reclamaciones (`D.S. N.º 007-2020-PCM`, ROF Art. 56.15). El presente procedimiento rige exclusivamente los **derechos del titular sobre sus propios datos personales (ARCO, portabilidad, revocación y revisión humana)**; no obstante, si un titular ingresa una petición ARCO por Mesa de Partes o AIP por error de formato, Secretaría General (`05.01.01`) la reconduce internamente sin exigir nueva presentación ni costo.

---

## 2. Verificación de identidad y plazos de respuesta (`A.1.3.10`)

1. **Verificación proporcional de identidad:**
   - **Titulares con cuenta institucional activa:** Autenticación mediante identidad institucional (`@unsa.edu.pe` / SSO Campus Virtual) o envío desde el correo registrado previamente en `06.07 DSA` o `05.02.01 RR.HH.`, evitando exigir copia escaneada del DNI si la identidad ya está verificada (`A.1.4.2`, `B.1.3.9`).
   - **Titulares externos, egresados o ex trabajadores:** Consignación del número de DNI / Carnet de Extranjería / Pasaporte y validación cotejada contra el registro de origen o exhibición simple en Mesa de Partes.
   - **Menores de 18 años o representantes legales:** Acreditación de la patria potestad o tutela mediante DNI del padre/madre/apoderado y partida de nacimiento o documento acreditativo (conforme al **D.S. N.º 016-2024-JUS** y regla `AudiCode R-007`), o carta poder simple para mayores de edad.
   - En caso de insuficiencia o duda razonable, se requiere subsanación mínima dentro de los **5 días hábiles** siguientes, suspendiéndose el cómputo del plazo hasta su recepción.
2. **Plazos legales de atención (Ley N.º 29733 y D.S. N.º 016-2024-JUS):**
   - **Acuse de recibo:** **Inmediato** (automático en portal `GESTITEL` / correo `odp@unsa.edu.pe`) o dentro de **1 día hábil** en Mesa de Partes presencial, generando número de radicado `ARCO-UNSA-AAAA-NNN`.
   - **Derecho de Información (Art. 18):** Respuesta máxima dentro de **8 días hábiles** contados desde el día siguiente de la presentación.
   - **Derecho de Acceso y Copia / Portabilidad (Arts. 19 y 27 / `A.1.3.7`, `A.1.3.9`):** Respuesta máxima dentro de **20 días hábiles** contados desde el día siguiente de la presentación (o subsanación).
   - **Derechos de Rectificación, Cancelación/Supresión, Oposición y Revocación de Consentimiento (`A.1.3.5`–`A.1.3.7`):** Respuesta y ejecución máxima dentro de **10 días hábiles** contados desde el día siguiente de la presentación. En revocación de envíos promocionales o consentimientos opcionales gestionados por `AudiCode`, el bloqueo técnico opera en **tiempo real (≤ 24 horas)**.
   - **Prórroga excepcional:** De existir causa justificada por volumen o complejidad, el plazo podrá ampliarse por **una sola vez y hasta por un plazo igual al original**, comunicando por escrito los motivos al titular antes del vencimiento del plazo inicial (`B.1.3.10`).
3. **Gratuidad, improcedencia motivada y vía de tutela ante la ANPDP:**
   - El ejercicio de todos los derechos es **estrictamente gratuito** (prohibición expresa de cobrar tasas TUPA).
   - Si la solicitud resulta improcedente total o parcialmente por mandato legal (p. ej., solicitud de supresión de actas oficiales de notas o legajos disciplinarios vigentes bajo obligación de conservación de la Ley N.º 30220 / Ley N.º 25323), se emite resolución motivada dentro del plazo legal informando al titular su **derecho a presentar reclamación ante la Autoridad Nacional de Protección de Datos Personales (ANPDP — DGTAIPD del MINJUS)**.

---

## 3. Flujo de atención según tipo de derecho (`A.1.3.5` – `A.1.3.11`)

| **Derecho / Control ISO/IEC 27701:2025** | **Acciones operativas requeridas en UNSA (`GESTITEL` + `AudiCode`)** | **Responsable** | **Criterio de cierre** |
| --- | --- | --- | --- |
| **Acceso y copia de PII** (`A.1.3.7`, `A.1.3.9`) | Consultar bases aplicables (`06.07 DSA`, `05.02.01 RR.HH.`, `06.04 Bienestar`, `06.12.02 CENDOC`, `05.01.04 Grados`), confirmar tratamiento, detallar finalidades/destinatarios/plazos y entregar copia en formato electrónico estructurado (`JSON`/`CSV`/`PDF` seguro) o físico a elección del titular (`B.1.3.9`). | ODP UNSA + Propietario del proceso (`DSA` / `RR.HH.` / `Bienestar`) | Copia entregada por canal cifrado (`A.1.4.10`) y registrada en `core_arcorequest` |
| **Rectificación / Corrección** (`A.1.3.7`) | Verificar documentación sustentatoria (p. ej., sentencia/acta notarial en TUPA N.º 4 o actualización de domicilio/correo), actualizar el registro maestro en los sistemas UNSA (`DSA`, `RR.HH.`, `05.01.04`) y notificar a terceros receptores (`A.1.3.8`). Si la rectificación requiere trámite registral TUPA N.º 4 (cambio de nombre por mandato judicial), guiar sin trabas la vinculación del expediente. | ODP UNSA + `06.07 DSA` / `05.02.01 RR.HH.` / `05.01` | Dato corregido en BD maestra y acuse de terceros (`A.1.3.8`) |
| **Supresión / Cancelación** (`A.1.3.7`) | Evaluar si subsiste obligación legal de conservación (Ley N.º 30220, Ley N.º 25323, Art. 26.17 ROF OCI 10 años, tributario/laboral). De proceder, eliminar o anonimizar irreversiblemente (`A.1.4.6`) en producción, copias temporales (`A.1.4.7`), galería web `OCEÍI` o repositorio INFOUNSA, y notificar a terceros (`A.1.3.8`). Si existe deber legal de guarda, aplicar bloqueo restringido y motivar la negativa. | ODP UNSA + `05.03 OTI` + `04.05 OCEÍI` / INFOUNSA | Log técnico de supresión/bloqueo en `GESTITEL` o resolución motivada |
| **Oposición** (`A.1.3.6`) | Evaluar motivo fundado y legítimo cuando el tratamiento se base en interés legítimo o misión pública no obligatoria, o ejecutar **cese inmediato e incondicional** cuando se trate de prospección comercial, publicidad (INFOUNSA) o difusión no esencial (`OCEÍI`). Registrar restricción en sistemas. | ODP UNSA + INFOUNSA / `04.05 OCEÍI` | Estado de oposición registrado y cese verificado |
| **Modificación / Revocación de consentimiento** (`A.1.3.5`) | Aplicar **simetría de canal (`R-013`)**: actualizar el estado a `'R'` (Revocado) en `AudiCode` (`ce_consent_history`) y `GESTITEL` (`core_consenthistory`), registrando fecha y motivo (`R-003`, `R-017`). Detener tratamientos facultativos (biometría en comedor si eligió alternativa de carné, encuestas opcionales, comunicaciones promocionales, publicaciones no obligatorias). | Agente `AudiCode` (automático) + ODP UNSA + Propietario del proceso | Transición `'O' → 'R'` trazable en `core_consenthistory` sin efecto retroactivo |
| **Portabilidad / Transferencia directa** (`A.1.3.9`) | Cuando el tratamiento sea automatizado y se funde en consentimiento o contrato, entregar datos proporcionados por el titular en formato interoperable (`CSV`/`JSON`/`XML`) o transmitirlos directamente al responsable designado por el titular si es técnicamente factible (`D.S. N.º 016-2024-JUS`). | ODP UNSA + `05.03 OTI` + `06.07 DSA` | Archivo estructurado entregado o transmisión verificada |
| **Decisiones automatizadas** (`A.1.3.11`) | En evaluaciones socioeconómicas automatizadas (becas de comedor `06.04.01`, fraccionamiento TUPA 23), baremaciones o filtros algorítmicos de admisión/evaluación, informar los criterios/lógica aplicada y garantizar el derecho del titular a impugnar la decisión y exigir **intervención y revisión humana** por trabajador social, comité o autoridad académica. | ODP UNSA + `06.04 Bienestar` / `06.06 Admisión` | Acta de revisión humana emitida y notificada |

---

## 4. Notificación a terceros y encargados (`A.1.3.8`)

Toda rectificación, supresión, oposición o revocación de consentimiento declarada procedente deberá comunicarse dentro de los **3 días hábiles** siguientes a los **encargados del tratamiento (`A.1.2.7`) y terceros receptores** identificados en el **Registro de Transferencias Transfronterizas y Divulgaciones (`PIMS-UNSA-REG-02`)** (incluyendo, según corresponda, Google Workspace, proveedores de hosting/Moodle, centros de salud convenidos, entidades financieras, empresas de Bolsa de Empleo, editoriales/ORCID o socios de INFOUNSA). El ODP conservará evidencia del envío y del **acuse de recibo y confirmación de ejecución** en el expediente de `GESTITEL` (`core_arcoattachment` / `core_arcohistory`) conforme a `B.1.3.8`.

---

## 5. Registro de Solicitudes de Derechos de Titulares (DSAR)

*(Se consignan 5 registros modelo con titulares y documentos **100 % sintéticos** (`DNI 70000001`–`70000005`) para demostración operativa en `GESTITEL` [`core_arcorequest`] y `AudiCode`):*

| **ID Solicitud** | **Fecha recepción** | **Canal** | **Tipo de derecho (`A.1.3.5`–`A.1.3.11`)** | **Identidad verificada (Sí/No)** | **Fecha límite legal** | **¿Notificación a terceros (`A.1.3.8`)?** | **Fecha respuesta final** | **Sentido de resolución** | **Responsable** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ARCO-UNSA-2026-001` | `05-10-2026` | Portal Web `GESTITEL` (SSO `@unsa.edu.pe`) | Acceso y Copia estructurada (`A.1.3.7`, `A.1.3.9`) — Titular sintético: *Lucía Fernández Quispe* (`DNI 70000001`, estudiante pregrado) | **Sí** (SSO institucional) | `02-11-2026` (20 días hábiles) | No aplica | `19-10-2026` | **Procedente total.** Entregado paquete PDF/JSON cifrado con historial académico `06.07 DSA`, registros de biblioteca `06.12.02` y consentimientos vigentes. | ODP UNSA / `06.07 DSA` |
| `ARCO-UNSA-2026-002` | `12-10-2026` | Correo `odp@unsa.edu.pe` | Rectificación (`A.1.3.7`) — Titular sintético: *Carlos Alberto Mendoza Paredes* (`DNI 70000002`, egresado) | **Sí** (cotejo DNI y diploma) | `26-10-2026` (10 días hábiles) | **Sí** (Notificado a `SUNEDU` y Plataforma de Bolsa de Empleo; acuse `23-10-2026`) | `22-10-2026` | **Procedente total.** Corregido segundo apellido en base de datos de `05.01.04 Grados y Títulos` y `06.04.01` conforme a partida rectificada. | ODP UNSA / `05.01.04 Grados y Títulos` |
| `ARCO-UNSA-2026-003` | `19-10-2026` | Mesa de Partes Presencial (`Calle San Agustín 115`) | Supresión / Cancelación (`A.1.3.7`) — Titular sintético: *Valeria Sofía Huamán Ccahuana* (`DNI 70000003`, ciudadana asistente a evento cultural `M4`) | **Sí** (exhibición de DNI) | `02-11-2026` (10 días hábiles) | **Sí** (Notificado retiro de publicación en CDN/redes `OCEÍI`; acuse `29-10-2026`) | `30-10-2026` | **Procedente total.** Retiradas 4 fotografías del portal web y archivo digital de `04.05 OCEÍI` por ausencia de consentimiento expreso de imagen. | ODP UNSA / `04.05 OCEÍI` |
| `ARCO-UNSA-2026-004` | `03-11-2026` | Botón de baja digital `AudiCode` (Portal INFOUNSA) | Revocación de consentimiento (`A.1.3.5`) y Oposición (`A.1.3.6`) — Titular sintético: *Diego Armando Rojas Alpaca* (`DNI 70000004`, alumno curso libre INFOUNSA) | **Sí** (sesión autenticada + URL/IP `R-009`) | `17-11-2026` (10 días hábiles; cese < 24 h) | **Sí** (Notificado cese a lista de difusión externa; sin socios comerciales activos) | `04-11-2026` | **Procedente total.** Transición automática `'O' → 'R'` registrada en `ce_consent_history` (`R-017`) con bloqueo inmediato de envíos comerciales. | `AudiCode` (auto) / Dirección INFOUNSA |
| `ARCO-UNSA-2026-005` | `10-11-2026` | Portal Web `GESTITEL` | Revisión humana de decisión automatizada (`A.1.3.11`) — Titular sintético: *Mateo Sebastián Condori Mamani* (`DNI 70000005`, postulante a beca de comedor TUPA 24) | **Sí** (SSO `@unsa.edu.pe`) | `24-11-2026` (10 días hábiles) | No aplica | `20-11-2026` | **Procedente parcial.** Se explicó algoritmo de puntaje socioeconómico y Trabajadora Social (`06.04.01`) realizó revisión humana presencial de boletas familiares adjuntas, recalificando a beneficiario. | ODP UNSA / `06.04.01 Bienestar Universitario` |

---

## 6. Gestión de registros y aprobación

| **Nombre del registro** | **Ubicación de archivo** | **Responsable** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Formularios y Registro de Solicitudes DSAR (`core_arcorequest`, `core_arcohistory`, `core_arcoattachment`) | Base de datos PostgreSQL de `GESTITEL` (servidor `05.03 OTI`) y archivo físico reservado de Secretaría General (`05.01`) | Oficial de Datos Personales (ODP) / Secretaría General (`05.01`) | Control de acceso RBAC restringido (`A.3.9`), cifrado en tránsito TLS y en reposo (`A.3.26`), logs de auditoría (`A.3.25`), minimización de copias de DNI (`A.1.4.2`). | 4 años desde la resolución firme (plazo prescriptorio administrativo y de fiscalización ANPDP) |

**Aprobación del documento:**

Rector de la Universidad Nacional de San Agustín de Arequipa (`01.03 Rectorado`)

**Dr. Richar Paredes Orue**

_________________________

*Firma y sello institucional*

---

## 7. Apéndice: Formulario de Solicitud de Derechos de Titulares (ARCO / DSAR)

<table>
  <tr>
    <th colspan="4">UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA (UNSA) — SOLICITUD DE EJERCICIO DE DERECHOS SOBRE DATOS PERSONALES (ARCO / DSAR) — N.º de Radicado: ARCO-UNSA-[AAAA]-[___]</th>
  </tr>
  <tr>
    <td colspan="2"><strong>Fecha de recepción:</strong> [DD-MM-AAAA]</td>
    <td colspan="2"><strong>Canal de ingreso (gratuito):</strong> [ ] Portal GESTITEL/AudiCode &nbsp; [ ] Correo odp@unsa.edu.pe &nbsp; [ ] Mesa de Partes (San Agustín 115 / Filial)</td>
  </tr>
  <tr>
    <th colspan="4">1. Datos del Titular (PII Principal)</th>
  </tr>
  <tr>
    <td colspan="2"><strong>Nombres y apellidos completos:</strong></td>
    <td colspan="2"><strong>Documento de identidad (DNI / CE / Pasaporte) / N.º:</strong></td>
  </tr>
  <tr>
    <td colspan="2"><strong>Correo electrónico para notificación:</strong></td>
    <td colspan="2"><strong>Teléfono de contacto (opcional):</strong></td>
  </tr>
  <tr>
    <td colspan="2"><strong>Vínculo con la UNSA / Código CUI (si aplica):</strong> [ ] Estudiante [ ] Postulante [ ] Egresado [ ] Docente [ ] Admin. [ ] Externo</td>
    <td colspan="2"><strong>Sede / Dependencia vinculada:</strong> [ ] Arequipa [ ] Camaná [ ] Pedregal [ ] Mollendo [ ] INFOUNSA</td>
  </tr>
  <tr>
    <td colspan="4"><strong>Actúa mediante representante legal o padre/tutor (obligatorio para menores de 18 años):</strong> [ ] No &nbsp;&nbsp; [ ] Sí — Nombres, DNI del representante y documento acreditativo adjunto:</td>
  </tr>
  <tr>
    <th colspan="4">2. Derecho(s) que ejerce (marcar con X — Ley N.º 29733, D.S. N.º 016-2024-JUS e ISO/IEC 27701:2025)</th>
  </tr>
  <tr>
    <td>[ ] Información previa (Art. 18 — 8 d.h.)</td>
    <td>[ ] Acceso (<code>A.1.3.7</code> — 20 d.h.)</td>
    <td>[ ] Copia / Portabilidad (<code>A.1.3.9</code> — 20 d.h.)</td>
    <td>[ ] Rectificación (<code>A.1.3.7</code> — 10 d.h.)</td>
  </tr>
  <tr>
    <td>[ ] Supresión / Cancelación (<code>A.1.3.7</code> — 10 d.h.)</td>
    <td>[ ] Oposición (<code>A.1.3.6</code> — 10 d.h.)</td>
    <td>[ ] Revocación de consentimiento (<code>A.1.3.5</code> — 10 d.h. / ≤ 24 h digital)</td>
    <td>[ ] Revisión humana de decisión automatizada (<code>A.1.3.11</code> — 10 d.h.)</td>
  </tr>
  <tr>
    <th colspan="4">3. Detalle claro y preciso de la solicitud</th>
  </tr>
  <tr>
    <td colspan="4"><em>(Especifique los datos afectados, el sistema o banco de datos UNSA, la corrección solicitada, el formato electrónico de copia deseado [PDF/CSV/JSON] o los motivos de oposición/revisión humana):</em><br><br><br></td>
  </tr>
  <tr>
    <td colspan="4"><strong>Aviso informativo (Art. 18 Ley N.º 29733):</strong> Sus datos serán tratados por la UNSA (Calle Santa Catalina N.º 117, Arequipa) en el banco de datos "Administrados" con la única finalidad de tramitar su solicitud ARCO/DSAR y conservar evidencia de cumplimiento por 4 años. El trámite es <strong>100 % gratuito</strong>. Si su pedido no es atendido en el plazo legal o es denegado, puede acudir en reclamación ante la <strong>Autoridad Nacional de Protección de Datos Personales (MINJUS)</strong>.</td>
  </tr>
  <tr>
    <td colspan="4"><strong>Firma del titular / solicitante<sup>[c4]</sup>:</strong> _____________________________ &nbsp;&nbsp; <strong>Fecha:</strong> [DD-MM-AAAA]</td>
  </tr>
  <tr>
    <th colspan="4">4. Uso exclusivo de la UNSA (Gestión interna ODP / Secretaría General / GESTITEL — A.1.3.8 y A.1.3.10)</th>
  </tr>
  <tr>
    <td><strong>Identidad verificada:</strong><br>[ ] Sí &nbsp; [ ] No &nbsp; [ ] Subsanación</td>
    <td><strong>Método de verificación:</strong><br>[SSO / Correo reg. / DNI / Tutor]</td>
    <td><strong>Fecha límite de respuesta:</strong><br>[DD-MM-AAAA]</td>
    <td><strong>Responsable asignado:</strong><br>[ODP / Oficina ROF]</td>
  </tr>
  <tr>
    <td colspan="4"><strong>Terceros / Encargados notificados (<code>A.1.3.8</code>) y fecha de acuse de recibo:</strong><br>[Indicar proveedores/entidades notificadas del Registro PIMS-UNSA-REG-02 o "No aplica"]</td>
  </tr>
  <tr>
    <td colspan="3"><strong>Resolución final adoptada y resumen de respuesta enviada:</strong><br>[ ] Procedente total &nbsp; [ ] Procedente parcial &nbsp; [ ] Improcedente (motivo legal e indicación de vía ANPDP):</td>
    <td><strong>Fecha de cierre y firma ODP:</strong><br>[DD-MM-AAAA]<br>___________________</td>
  </tr>
</table>

---
> **Pie de página:** `Procedimiento y Formulario de Atención de Derechos de Titulares (ARCO / DSAR)` | `ver. 1.0 del 24-11-2026` | `Página 1 de 1`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición) — UNSA (Agente de Consentimiento AudiCode + GESTITEL).*

---

## Notas y comentarios de la plantilla

[^c2]: **Marco Marquez:** Este documento implementa los controles **A.1.3.2** y **A.1.3.5** a **A.1.3.11** de **ISO/IEC 27701:2025** (Tabla A.1 y Anexo B), en concordancia con la Ley N.º 29733 y el D.S. N.º 016-2024-JUS.
[^c3]: **Marco Marquez:** No es necesario recabar firma manuscrita cuando la solicitud ingrese por medios electrónicos autenticados (Portal GESTITEL, botón de baja AudiCode o correo electrónico del titular) conforme a A.1.3.2 y el principio de simetría (R-013).
[^c4]: **Marco Marquez:** Procedimiento oficial ARCO-P / DSAR UNSA conectado al módulo Solicitudes ARCO-P de GESTITEL (demo.core_arcorequest y core_arcohistory).
[^c5]: **Marco Marquez:** Aplica estrictamente los plazos del D.S. N.º 016-2024-JUS: 20 días hábiles para Acceso y 10 días hábiles para Rectificación, Cancelación, Oposición y Revocación.
[^c6]: **Marco Marquez:** Cumple el control A.1.3.8 garantizando trazabilidad cuando un titular rectifica, cancela o revoca su consentimiento.
[^c7]: **Marco Marquez:** Formulario descargable pre-llenado por cada ticket ARCO-2026-XXXX en GESTITEL; conserva placeholders de llenado para el ciudadano.
