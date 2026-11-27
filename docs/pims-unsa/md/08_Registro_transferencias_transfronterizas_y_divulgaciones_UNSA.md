> **Encabezado:** `Universidad Nacional de San Agustín de Arequipa (UNSA)` | `Uso Interno`

**Universidad Nacional de San Agustín de Arequipa (UNSA)**

# Registro de transferencias transfronterizas y divulgaciones a terceros[^c2]

| Campo | Valor |
| --- | --- |
| Código: | `PIMS-UNSA-REG-02` |
| Versión: | `1.0` |
| Fecha de la versión: | `24-11-2026` |
| Creado por: | Oficial de Datos Personales (ODP) / Oficina de Asesoría Jurídica (`04.01`) / `05.03 OTI` |
| Aprobado por: | Dr. Richar Paredes Orue — Rector (`01.03 Rectorado`) |
| Nivel de confidencialidad: | Uso Interno |
| Rol PIMS aplicable: | Responsable del tratamiento (`PII Controller`) — ISO/IEC 27701:2025 (`A.1.2.7`, `A.1.5.2`–`A.1.5.5`) |

---

## Historial de modificaciones

| **Fecha** | **Versión** | **Creado por** | **Descripción de la modificación** |
| --- | --- | --- | --- |
| `24-11-2026` | `1.0` | Equipo PIMS UNSA (`AudiCode` + `GESTITEL`) | Levantamiento inicial de flujos internacionales, divulgaciones legales/operativas y encargados del tratamiento de la UNSA tras auditoría de Políticas 2021, TUPA, ROF y procesos `E1–S6`. |

## Tabla de contenido

- [1. Propósito y alcance del registro](#1-propósito-y-alcance-del-registro)
- [2. Hoja: Transferencias internacionales](#2-hoja-transferencias-internacionales)
- [3. Hoja: Divulgaciones a terceros](#3-hoja-divulgaciones-a-terceros)
- [4. Hoja: Encargados y DPA](#4-hoja-encargados-y-dpa)
- [5. Notas de implementación para libro Excel (.xlsx)](#5-notas-de-implementación-para-libro-excel-xlsx)
- [6. Control del registro y aprobación](#6-control-del-registro-y-aprobación)
- [Notas y comentarios de la plantilla](#notas-y-comentarios-de-la-plantilla)

---

## 1. Propósito y alcance del registro

Este registro permite a la **Universidad Nacional de San Agustín de Arequipa (UNSA)**, en calidad de **Responsable del tratamiento (`PII Controller`)**, inventariar, evaluar y controlar los flujos transfronterizos de datos personales (Art. 15 de la Ley N.º 29733 y D.S. N.º 016-2024-JUS), las divulgaciones operativas, auditorías y requerimientos legales hacia terceros, así como la conformidad contractual de los encargados del tratamiento (`PII Processors`), en cumplimiento de **ISO/IEC 27701:2025** (`A.1.2.7`, `A.1.5.2`, `A.1.5.3`, `A.1.5.4` y `A.1.5.5`) y de la validación automática del **Agente de Consentimiento (`AudiCode` — `pii-transfer-auditor` y `R-015`)**.

---

## 2. Hoja: Transferencias internacionales

> Registra países y organizaciones internacionales de destino (`A.1.5.3`), la base jurídica de la transferencia (`A.1.5.2`) y la trazabilidad de flujos con terceros para futuras solicitudes de titulares (`A.1.5.4`).

| **ID Transferencia** | **ID Actividad ROPA** | **Entidad receptora (Exportador / Importador)** | **País / Organización internacional de destino (`A.1.5.3`)** | **Categorías de PII transferidas** | **Base / Mecanismo de transferencia (`A.1.5.2`)** | **¿Requiere revisión de autoridad? (`B.1.5.2`)** | **Canal de cooperación para derechos (`A.1.3.8`, `A.1.5.4`)** | **Controles de transmisión (`A.1.4.10`)** | **Estado** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `TRF-UNSA-001` | `ROPA-M1-04` / `ROPA-S4-01` | UNSA (`05.03 OTI`) → **Google LLC** (*Google Workspace for Education*: correo `@unsa.edu.pe`, Drive, Classroom, Meet) | **Estados Unidos** (y centros de datos globales de subprocesadores Google) | Identificación, correo institucional, actividad académica, trabajos de estudiantes, comunicaciones y grabaciones eventuales | Cláusulas Contractuales Tipo (SCC) incorporadas en *Cloud Data Processing Addendum* de Google + Art. 15 Ley N.º 29733 | **Sí** — Verificar inscripción de flujo transfronterizo ante ANPDP y adecuación D.S. N.º 016-2024-JUS | Consola Google Admin + canal `privacy-support` Google + `odp@unsa.edu.pe` | TLS 1.3 en tránsito, cifrado AES-256 en reposo, SSO/MFA (`A.3.23`) | **Activo** *(en adecuación DPA local)* |
| `TRF-UNSA-002` | `ROPA-M1-09` / `ROPA-M3-02` | UNSA (`06.12.02 CENDOC` / `06.03 Posgrado`) → **ORCID Inc. / Elsevier (Scopus) / Clarivate (Web of Science) / Revistas indizadas internacionales** *(TUPA Proc. 47, 48, 73; ROF Art. 159.3)* | **Estados Unidos**, **Países Bajos** y **Reino Unido** (sedes editoriales e índices) | Nombres y apellidos de tesistas e investigadores, código ORCID, filiación UNSA, correo académico y producción científica | Ejecución de relación científica/académica (Art. 14.5 Ley N.º 29733) y consentimiento expreso informado para difusión adicional en portales abiertos | **No** (cuando es relación científica o consentimiento expreso documentado; sí informar en aviso Art. 18) | Portal de autores ORCID/editorial y enlace `06.12.02` con `odp@unsa.edu.pe` | HTTPS/TLS, API autenticada con OAuth2 en ORCID | **Activo** *(reforzar aviso Art. 18 en TUPA 47–48 y 73)* |
| `TRF-UNSA-003` | `ROPA-E6-02` | UNSA (Portal Web Institucional / `04.05 OCEÍI`) → **Meta Platforms, Inc.** *(Botón social "Recomendar" de Facebook declarado en Política UNSA 2021, línea 71)* | **Estados Unidos / Irlanda** | Dirección IP, identificador de cookie, sistema operativo, navegador y ruta URL de navegación del visitante | **Sin base legal válida (Brecha detectada):** Política 2021 informa transmisión automática sin consentimiento previo (`A.1.2.5`) ni verificación de países/garantías | **Sí** — Riesgo sancionable por ANPDP bajo D.S. N.º 016-2024-JUS | Formulario de privacidad Meta / Bloqueo CMP en portal web | HTTPS; carece de banner CMP bloqueante previo | **En remediación** *(retiro o bloqueo por CMP `AudiCode`)* |
| `TRF-UNSA-004` | `ROPA-E5-01` | UNSA (`04.03 Cooperación y Relaciones Internacionales`) → **Universidades extranjeras socias y organismos de movilidad** *(Convenios de intercambio, `AEI 01.05`)* | **España, México, Chile, Colombia, Alemania, Estados Unidos** (y organismos internacionales de becas) | Identidad, pasaporte, récord académico, CV y **datos sensibles de salud/seguro médico** del estudiante o docente en movilidad | Convenio interinstitucional + Ejecución de movilidad solicitada (Art. 14.5) + **Consentimiento expreso y por escrito** para datos de salud (Art. 13.5 y Art. 15 Ley N.º 29733) | **Sí** — Revisar cláusulas de protección de datos en cada convenio (`04.01` y `04.03`) | Punto focal de movilidad de universidad receptora designado en convenio | Envío cifrado por correo institucional / plataforma de movilidad con acceso restringido | **Activo** *(requiere adenda estándar de privacidad)* |
| `TRF-UNSA-005` | `ROPA-M3-03` | UNSA (`06.12.02 CENDOC`) → **ResearchGate GmbH / Google Scholar** *(ROF Art. 159.3)* | **Alemania** (UE — nivel adecuado) y **Estados Unidos** | Nombre de investigador (docente/estudiante), afiliación UNSA, artículos publicados y métricas | Consentimiento del investigador titular para apertura/vinculación de perfil público o fuentes accesibles científicas | **No** (si lo gestiona el investigador con consentimiento previo; sí documentar país en aviso) | Configuración de perfil del investigador + correo `06.12.02` | HTTPS/TLS | **En regularización** |
| `TRF-UNSA-006` | `ROPA-M1-05` / `ROPA-S4-03` | UNSA (`05.03.01 OTI`) → **Proveedor de Cloud Hosting / CDN para Aula Virtual Moodle y Portales** | **Estados Unidos / Brasil** (nodos cloud regionales) | Nombres, código CUI, correo `@unsa.edu.pe`, calificaciones parciales, archivos de tareas y logs de conexión | Cláusulas Contractuales Tipo (SCC) + Contrato DPA pendiente de adecuación integral Tabla A.2 (`R-015`) | **Sí** — Regularizar DPA y registro ante ANPDP | Contacto técnico/DPO del proveedor cloud definido en contrato | TLS 1.2/1.3, VPN administrativa, copias cifradas (`A.3.24`) | **Activo** *(brecha DPA en curso de cierre)* |

---

## 3. Hoja: Divulgaciones a terceros

> Bitácora de divulgaciones realizadas durante operaciones normales, auditorías externas o requerimientos legales (`A.1.5.5`, guía `B.1.5.5`)[^c4].

| **ID Divulgación** | **Fecha y hora (`A.1.5.5`)** | **PII divulgada (categorías, minimizada)** | **Destinatario / Tercero** | **Tipo de divulgación (`Operativa` / `Requerimiento legal` / `Auditoría`)** | **Fuente de la divulgación (`B.1.5.5`)** | **Fuente de autoridad / Base legal (`B.1.5.5`)** | **¿Notificado al titular? (`Sí/No/Restringido`)** | **Autorizado por** | **Evidencia / Expediente** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `DIV-UNSA-001` | `15-10-2026 10:15` (lote mensual) | Nombres, DNI, código universitario, grado/título otorgado y fotografía de carné (sin datos de salud ni socioeconómicos) | **SUNEDU** — Superintendencia Nacional de Educación Superior Universitaria | `Operativa` (Mandato legal recurrente) | `05.01.04 Unidad de Grados y Títulos` y `06.07 DSA` | Ley N.º 30220 (Arts. 11, 44, 73, 2.ª DCM); ROF Arts. 62.5 y 142.6; Art. 14.1 Ley N.º 29733 | **Sí** (en Política de Privacidad y aviso TUPA) | Secretario General (`05.01`) / Director DSA (`06.07`) | Oficio de remisión mensual `OF-SG-UGT-2026-104` y acuse SIU-SUNEDU |
| `DIV-UNSA-002` | `20-10-2026 16:40` | Padrón depurado de matriculados y egresados (identificación y programa académico) | **MINEDU** — Ministerio de Educación (DIGESU) | `Operativa` (Mandato legal) | `06.07 Dirección de Servicios Académicos` (`DSA`) | Ley N.º 30220; R.M. N.º 051-2026-MINEDU; Art. 14.1 Ley N.º 29733 | **Sí** (en aviso institucional `M1`) | Vicerrectorado Académico (`01.04`) / `06.07 DSA` | Acta de carga plataforma SIRIES-MINEDU `2026-II` |
| `DIV-UNSA-003` | `30-10-2026 14:20` (mensual) | Datos identificativos, remunerativos, tributarios y descansos médicos para subsidios de trabajadores y pensionistas | **SUNAT (`PLAME`/`RECAS`), MEF (`AIRHSP`) y ESSALUD** | `Operativa` (Mandato legal) | `05.02.01.01 Subunidad de Remuneraciones y Pensiones` | Ley N.º 26790; D.L. N.º 20530; D.U. N.º 044-2019; ROF Art. 68.1–68.7; Art. 14.1 Ley N.º 29733 | **Sí** (aviso laboral y boletas) | Jefe de `05.02.01 Unidad de Recursos Humanos` | Constancias PDT-PLAME y registro `AIRHSP-2026-10` |
| `DIV-UNSA-004` | `02-11-2026 09:05` (diaria) | Nombres, DNI/código de pago y concepto TUPA/matrícula (sin notas ni historial clínico) | **Banco de la Nación (cta. `101202992`) y BCP (`215-1588792-0-19` / `215-2242827-0-33`)** | `Operativa` | `05.02.03 Unidad de Tesorería` (`S2`) | `RCU N.º 0262-2020`; Directiva de Tesorería N.º 001-2007-EF/77.15; Art. 14.5 Ley N.º 29733 | **Sí** (en comprobante y orden de pago) | Jefe de `05.02.03 Unidad de Tesorería` | Bitácora SFTP de conciliación bancaria `TES-2026-1102` |
| `DIV-UNSA-005` | `06-11-2026 11:30` | CV resumido, datos de contacto académico y especialidad de **3 egresados sintéticos** (`DNI 70000010`, `70000011`, `70000012`) | **Empresas empleadoras registradas en Bolsa de Trabajo UNSA** *(y entidades receptoras de prácticas TUPA 40)* | `Operativa` (con consentimiento previo) | `06.04.01 Unidad de Desarrollo Estudiantil, del Egresado y Graduado` | ROF Art. 126.10–126.13; Consentimiento expreso `'O'` verificado en `AudiCode` (o TUPA Proc. 40 en prácticas) | **Sí** (el titular postula y consiente explícitamente por empresa) | Jefa de `06.04.01` / Dirección de Bienestar (`06.04`) | Registro `ce_consent` (`hash SHA-256` verificado `R-004`) |
| `DIV-UNSA-006` | `09-11-2026 08:50` | Ficha de evaluación clínica formativa, vacunas/aptitud médica y datos de contacto de internos de Medicina *(TUPA Proc. 37)* | **Hospitales y Centros de Salud convenidos (MINSA / EsSalud Arequipa)** | `Operativa` | `06.02 Facultad de Medicina` / `06.04.03 Unidad de Salud` | Convenio docente-asistencial; Ley N.º 30220; Art. 14.5 y Art. 13.5 Ley N.º 29733 (consentimiento para ficha médica) | **Sí** (informado al inscribirse en internado) | Decano de Facultad de Medicina (`06.02`) | Relación nominal cifrada `MED-INT-2026-II` |
| `DIV-UNSA-007` | `12-11-2026 15:10` | Resolución administrativa y relación de plazas docentes **anonimizando DNI, domicilio y teléfono personal** | **Ciudadano solicitante de Acceso a la Información Pública** *(Caso sintético `EXP-AIP-2026-041`)* | `Requerimiento legal` (Transparencia TUPA 3) | `05.01 Secretaría General` (Coordinación de Acceso a la Información) | Constitución Art. 2.5; TUO Ley N.º 27806 (`D.S. N.º 021-2019-JUS`); Art. 14.12 Ley N.º 29733 | **No requiere** (datos personales íntimos disociados; solo información pública) | **Msc. Richard Santos Huaman Flores** (Resp. Acceso Info) | Cargo electrónico `AIP-UNSA-2026-041` |
| `DIV-UNSA-008` | `18-11-2026 12:00` | Constancia de haberes y retención judicial de trabajador sintético (`DNI 70000008`) | **Juzgado de Paz Letrado / Familia de Arequipa** *(y auditoría eventual `OCI 03.01`)* | `Requerimiento legal` | `05.02.01.01 Subunidad de Remuneraciones` / `04.01 Asesoría Jurídica` | Mandato judicial expreso (ROF Art. 68.11); Ley N.º 27785 (para `OCI`); Art. 14.1 Ley N.º 29733 | **Sí** (mediante boleta de pago; salvo reserva expresa en denuncias `OCI`) | Jefe de `05.02.01` + V.B. `04.01 Asesoría Jurídica` | Oficio judicial `EXP-JUD-2026-019` |

---

## 4. Hoja: Encargados y DPA

> Control contractual con Encargados del tratamiento (`A.1.2.7`) y verificación de cobertura de controles de Tabla A.2 (`B.1.2.7`)[^c5].

| **ID Encargado** | **Razón social del Encargado (`PII Processor`)** | **Servicio contratado** | **Fecha firma DPA (`A.1.2.7`)** | **Vigencia / Renovación** | **¿Cubre todos los controles de Tabla A.2? (`B.1.2.7`)** | **Exclusiones justificadas (`6.1.3`)** | **Subencargados declarados (`A.2.5.7`)** | **Países de procesamiento / transferencia (`A.1.5.3`)** | **Fecha última auditoría / evaluación (`A.3.10`)** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ENC-UNSA-001` | **Google LLC** | Google Workspace for Education (correo institucional, Drive, Meet, Classroom) | `15-03-2023` *(DPA estándar en línea)* | Renovación anual automática | **Parcial (No completo)** | Pendiente adenda específica de adecuación a D.S. N.º 016-2024-JUS y plazo de notificación de brechas ≤ 48 h (`R-015`). | Lista pública de subprocesadores de Google Cloud / Workspace | Estados Unidos, UE y centros globales Google | `10-11-2026` (revisión documental `AudiCode`) |
| `ENC-UNSA-002` | **Proveedor de Cloud Hosting y Soporte LMS Moodle** *(contrato de infraestructura `S1`/`S4`)* | Alojamiento de Aula Virtual Moodle, portales académicos y copias externas | *(Sin DPA formal firmado — Brecha `R-015`)* | Contrato vence `31-12-2026` | **No** | **Sin exclusiones válidas:** requiere firma urgente de Adenda DPA con las 8 cláusulas mínimas (`R-015`) y Tabla A.2 antes de renovación. | Centro de datos tier-III en nube regional (no formalizado en contrato) | Perú / Estados Unidos / Brasil | `12-11-2026` (Hallazgo de auditoría) |
| `ENC-UNSA-003` | **Proveedor de Mantenimiento de Equipos Biométricos y Control de Acceso** *(Seguridad `05.02.06.04` y Comedor `06.04.04`)* | Suministro, calibración y soporte técnico de lectores de huella/biometría y torniquetes | *(Sin DPA formal firmado — Brecha `R-010`/`R-015`)* | Orden de servicio vigente `2026` | **No** | **Sin exclusiones válidas:** debe suscribir DPA estricto por acceso potencial a plantillas biométricas (datos sensibles) y NDA (`A.3.18`). | Ninguno declarado | Perú (en campus UNSA) | `12-11-2026` (Hallazgo de auditoría) |
| `ENC-UNSA-004` | **Proveedor de Plataforma / Procesamiento de Exámenes de Admisión** (`06.06 Dirección de Admisión`) | Soporte técnico de inscripción, lectura óptica/digital y procesamiento de pruebas (`Art. 140.11` ROF) | `01-08-2025` *(cláusula básica de reserva en TdR)* | Por proceso de admisión (`2026`–`2027`) | **Parcial (No completo)** | Faltan cláusulas de eliminación/retorno certificado de archivos temporales (`A.2.4.2`, `A.2.4.3`) y auditoría (`A.2.2.6`). | Ninguno declarado | Perú | `14-11-2026` |
| `ENC-UNSA-005` | **Empresa de Impresión y Digitalización Documental** (`05.01` / `04.05.01`) | Impresión de diplomas/exámenes y digitalización de archivos físicos | *(Solo acuerdo de confidencialidad físico)* | Contratos anuales por adjudicación | **No** | **Sin exclusiones válidas:** aunque no opera SaaS, trata PII en papel/medios extraíbles (`A.3.20`) y requiere adenda DPA completa de custodia y destrucción segura (`A.2.4.3`). | Ninguno declarado | Perú (Arequipa) | `14-11-2026` |
| `ENC-UNSA-006` | **Operación Interna `05.03 OTI` — Ecosistema `GESTITEL` + `AudiCode`** *(Equipo PIMS interno)* | Gestión integral SGSI/PIMS (`GESTITEL`) y auditoría determinista de consentimiento (`AudiCode`) | `No aplica DPA externo` *(Acuerdo interno + NDA `A.3.18`)* | Permanente (sistema institucional On-Premise) | **Sí (equivalencia interna)** | No aplica como tercero `PII Processor` externo; opera dentro del perímetro institucional `05.03 OTI`. | Ninguno (modelos locales Ollama o API bajo control de llaves Fernet) | Perú (servidores UNSA) | `20-11-2026` (`pytest` + verificación PIMS) |
| `ENC-UNSA-007` | **Terceros "Socios Comerciales" referidos en Política INFOUNSA** | Envío de publicidad comercial y estudios de mercado *(declarado en Política INFOUNSA líneas 33 y 53)* | *(Inexistente — Brecha Crítica `R-011`/`R-015`)* | **Uso suspendido por auditoría** | **No** | **Prohibida la compartición:** no existen contratos DPA ni consentimientos libres válidos; toda entrega a socios comerciales queda bloqueada hasta regularización. | Desconocidos | Perú / Exterior (no especificado en Política INFOUNSA) | `15-11-2026` (Bloqueo inmediato recomendado) |

---

## 5. Notas de implementación para libro Excel (.xlsx)

Para compilar la versión `.xlsx` de este registro (homologada con la plantilla oficial en `GESTITEL/server/resource/`), implemente las siguientes pestañas y controles:

1. **Pestañas**: `Transferencias internacionales`, `Divulgaciones a terceros`, `Encargados y DPA` y una pestaña auxiliar `Catálogos` (mecanismos de transferencia: Cláusulas Contractuales Tipo, Nivel adecuado, Consentimiento explícito Art. 15, Relación científica/contractual Art. 14.5, Sin base legal — Brecha; y estados: `Activo`, `En remediación`, `En regularización`, `Suspendido`).
2. **Fórmulas sugeridas de resumen (en cabecera o pestaña Resumen)**:
   - Total transferencias activas: `=CONTAR.SI('Transferencias internacionales'!J2:J100,"Activo")`
   - Transferencias en remediación/brecha: `=CONTAR.SI('Transferencias internacionales'!J2:J100,"En remediación")`
   - Encargados sin DPA firmado: `=CONTAR.SI('Encargados y DPA'!D2:D100,"*Sin DPA*")`
   - Encargados con cobertura completa Tabla A.2: `=SI.ERROR(CONTAR.SI('Encargados y DPA'!F2:F100,"Sí")/CONTARA('Encargados y DPA'!A2:A100),0)`
   - Total divulgaciones por requerimiento legal: `=CONTAR.SI('Divulgaciones a terceros'!E2:E100,"Requerimiento legal")`
3. **Formato condicional**:
   - Alertar en rojo si `¿Cubre todos los controles de Tabla A.2? = "No"` o `"Parcial (No completo)"` y si `Estado` en `Transferencias internacionales` es `"En remediación"`.
   - Alertar en rojo si la `Vigencia / Renovación` del DPA está vencida (`<HOY()`).
4. **Minimización (`B.1.5.4`)**: La bitácora no debe almacenar copias de la PII divulgada; registre únicamente las categorías y códigos de expediente o hash de evidencia.

---

## 6. Control del registro y aprobación

| **Nombre del registro** | **Ubicación de archivo** | **Responsable del archivo** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Registro de transferencias transfronterizas y divulgaciones a terceros (`PIMS-UNSA-REG-02`) | Repositorio `GESTITEL` (`core_document`) y libro `.xlsx` en carpeta segura PIMS (`05.03 OTI`) | Oficial de Datos Personales (ODP) / Oficina de Asesoría Jurídica (`04.01`) | Acceso restringido RBAC (`A.3.9`), bitácora de modificaciones (`A.3.25` / `core_securitylog`) y cifrado en reposo (`A.3.26`). | 5 años desde la extinción de la transferencia o contrato DPA |

**Aprobación del documento:**

Rector de la Universidad Nacional de San Agustín de Arequipa (`01.03 Rectorado`)

**Dr. Richar Paredes Orue**

_________________________

*Firma y sello institucional*

---
> **Pie de página:** `Registro de transferencias transfronterizas y divulgaciones a terceros` | `ver. 1.0 del 24-11-2026` | `Página 1 de 1`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición) — UNSA (Agente de Consentimiento AudiCode + GESTITEL).*

---

## Notas y comentarios de la plantilla

[^c2]: **Marco Marquez:** Esta plantilla implementa **ISO/IEC 27701:2025, Tabla A.1, controles A.1.2.7, A.1.5.2, A.1.5.3, A.1.5.4 y A.1.5.5** y sus respectivas guías en el Anexo B, integrándose con el validador determinista `AudiCode` (`pii-transfer-auditor` y regla `R-015`).
[^c4]: **Marco Marquez:** De acuerdo con `B.1.5.5`, se registran tanto las divulgaciones operativas recurrentes (SUNEDU, MINEDU, SUNAT/MEF/ESSALUD, BN/BCP, hospitales, empleadores) como las derivadas de requerimientos legales (transparencia AIP y mandatos judiciales), preservando la confidencialidad y disociación de titulares.
[^c5]: **Marco Marquez:** Según `B.1.2.7`, por defecto se asumen aplicables todos los controles de la Tabla A.2; las brechas identificadas en `ENC-UNSA-001` a `ENC-UNSA-005` y `ENC-UNSA-007` se trasladan al Plan de Tratamiento de Riesgos de Privacidad y al bloque `A.1.2.7` de la Declaración de Aplicabilidad (`PIMS-UNSA-SOA-01`).
[^c6]: **Marco Marquez:** TRF-UNSA-003 (Portal Web / Redes): brecha bloqueante R-011 por envío de IP/cookies a terceros sin base legal ni mecanismo internacional documentado.
[^c7]: **Marco Marquez:** Trazabilidad cruzada obligatoria con los códigos de actividad del ROPA Controller (03_ROPA_Controller_UNSA_Consentimiento.xlsx).
[^c8]: **Marco Marquez:** Revisar pestaña 3 (Encargados y DPA) donde figuran brechas críticas R-015 por falta de DPA formal en Moodle cloud y soporte biométrico.
