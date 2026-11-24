# CATÁLOGO DE NORMATIVA VERIFICADA: CONSENTIMIENTO Y PRIVACIDAD PIMS
## Proyecto: Auditoría de Sistemas 2026-B (EPIS - UNSA)
### Marcos Normativos: ISO/IEC 27701:2025 · Ley N.° 29733 (Perú) · D.S. N.° 003-2013-JUS

---

## 1. Mapeo Oficial de Controles ISO/IEC 27701 (Edición 2025 vs Edición 2019)

La 2.ª edición de ISO/IEC 27701:2025 reestructura la norma como estándar de gestión autónomo. Los controles de consentimiento de PII Controllers (antes en la cláusula 7.2 de la edición 2019) se ubican en el **Anexo A (A.1.2 y A.1.3)**:

| Control ISO 27701:2025 | Control ISO 27701:2019 | Título del Control | Requisito Normativo Esencial | Regla AudiCode |
| :---: | :---: | :--- | :--- | :---: |
| **A.1.2.2** | 7.2.1 | Identify and document purpose | Identificar y documentar las finalidades explícitas y legítimas antes de iniciar el tratamiento. | **R-001** |
| **A.1.2.3** | 7.2.1 | Identify lawful basis | Determinar y documentar la base legal pertinente (consentimiento, contrato, obligación legal). | **R-010, R-016** |
| **A.1.2.4** | 7.2.2 | Determine when and how consent is to be obtained | Documentar el proceso formal para demostrar cuándo, cómo y bajo qué condiciones se recaba el consentimiento. | **R-007, R-011** |
| **A.1.2.5** | 7.2.3 | Obtain and record consent | Obtener y registrar de forma inmutable el consentimiento libre, específico, informado e inequívoco. | **R-004, R-009** |
| **A.1.3.3** | 7.2.4 | Providing information to PII principals | Proveer a los titulares información clara y oportuna al momento de recabar los datos personales. | **R-014** |
| **A.1.3.4** | 7.2.4 | Determining information to PII principals | Definir los elementos mandatorios del aviso (identidad, finalidades, destinatarios, derechos ARCO). | **R-006, R-018** |
| **A.1.3.5** | 7.2.8 | Mechanism to modify or withdraw consent | Disponer de mecanismos sencillos, accesibles y simétricos para modificar o revocar el consentimiento. | **R-003, R-013, R-017** |
| **A.1.4.8** | 7.2.8 | Disposal of PII | Supresión o bloqueo de datos una vez alcanzada la finalidad o vencido el plazo de expiración. | **R-002, R-005** |
| **A.1.5.2** | 7.5.1 | Transfer of PII between jurisdictions | Reglas y consentimientos expresos para transferencias transfronterizas de datos personales. | **R-015** |

---

## 2. Marco Legal Peruano: Ley N.° 29733 y D.S. N.° 003-2013-JUS

| Artículo Legal | Disposición Específica | Impacto Técnico en AudiCode |
| :--- | :--- | :--- |
| **Art. 12 Ley 29733** | **Principio de Finalidad:** Los datos deben ser recopilados para una finalidad determinada, explícita y lícita. No pueden usarse para fines incompatibles. | **R-001** prohíbe finalidades genéricas ("fines varios", "mejorar el servicio"). |
| **Art. 13.1 - 13.4 Ley 29733** | **Requisitos del Consentimiento:** Debe ser previo, informado, expreso e inequívoco, y libre. No se admite consentimiento tácito ni presunto. | **R-011** prohíbe casillas premarcadas (`default_checked=true`). **R-012** prohíbe consentimientos atados. |
| **Art. 13.5 Ley 29733** | **Datos Sensibles y Biométricos:** El consentimiento para el tratamiento de datos sensibles debe otorgarse **por escrito** mediante firma manuscrita o digital. | **R-010** exige consentimiento expreso otorgado para biometría (`PROC-UNSA-02`). |
| **Art. 13.6 Ley 29733** | **Revocación del Consentimiento:** El consentimiento puede ser revocado en cualquier momento sin efectos retroactivos ni exigencia de expresión de causa onerosa. | **R-013** penaliza asimetría en la revocación. **R-003** y **R-017** auditan la trazabilidad. |
| **Art. 14 Ley 29733** | **Excepciones al Consentimiento:** No se requiere consentimiento cuando los datos se recopilan por mandato legal o para la ejecución de una relación contractual. | **R-016** detecta sobre-consentimiento en matrícula regular (`PROC-UNSA-01`) y selección docente (`PROC-UNSA-05`). |
| **Art. 18 Ley 29733** | **Deber de Información:** Todo titular debe ser informado de: (1) identidad y domicilio del responsable, (2) finalidad, (3) destinatarios, (4) existencia del banco de datos, (5) carácter facultativo u obligatorio, (6) consecuencias de la negativa, y (7) derechos ARCO. | **R-014** analiza exhaustivamente las 6 cláusulas mínimas en los avisos de privacidad Markdown. |
| **Art. 27 Reglamento D.S. 003-2013-JUS** | **Tratamiento de Datos de Menores:** El consentimiento para menores de edad debe ser otorgado por los titulares de la patria potestad o tutela legal, acreditando DNI y parentesco. | **R-007** bloquea consentimientos de menores (`PROC-UNSA-06` CEPRUNSA) sin tutor acreditado. |

---

## 3. Matriz de Cobertura de las 18 Reglas Deterministas de AudiCode

| Regla | Nombre Corto | Nivel Severidad | Base Normativa Exacta | Condición de Disparo |
| :---: | :--- | :---: | :--- | :--- |
| **R-001** | Finalidad vacía o genérica | `ERROR` | Ley 29733 Art. 12 · ISO 27701 A.1.2.2 | Finalidad < 8 caracteres o contiene términos ambiguos ("fines varios"). |
| **R-002** | Expirado pero figura Otorgado | `ERROR` | ISO 27701 A.1.4.8 · Art. 12 Ley 29733 | `status == 'O'` y `expires_at < fecha_actual`. |
| **R-003** | Revocado sin constancia | `WARNING` | Ley 29733 Art. 13.6 · ISO 27701 A.1.3.5 | `status == 'R'` sin fecha o justificación en observaciones. |
| **R-004** | Otorgado sin hash de evidencia | `ERROR` | ISO 27701 A.1.2.5 · ISO 27001 A.8.15 | `status == 'O'` y `evidence_hash` no es SHA-256 de 64 hex. |
| **R-005** | Incoherencia temporal de fechas | `ERROR` | ISO 27701 A.1.2.5 | `expires_at < granted_at` o `revoked_at < granted_at`. |
| **R-006** | Aviso de privacidad inexistente | `ERROR` | ISO 27701 A.1.3.4 · Ley 29733 Art. 18 | `privacy_notice_version` no existe en el catálogo documental. |
| **R-007** | Menor sin tutor acreditado | `ERROR` | D.S. 003-2013-JUS Art. 27 | Menor de edad sin nombre y DNI del padre o tutor. |
| **R-008** | Duplicado contradictorio | `ERROR` | ISO 27701 A.1.2.5 | Mismo titular y proceso con estados 'O' y 'N' simultáneos. |
| **R-009** | Captura web sin telemetría | `WARNING` | ISO 27701 A.1.2.5 | Captura web ('W') sin constancia de IP ni URL del formulario. |
| **R-010** | Biometría sin consentimiento | `ERROR` | Ley 29733 Art. 13.5 | Proceso biométrico/sensible con estado de consentimiento != 'O'. |
| **R-011** | Casilla premarcada (opt-out) | `ERROR` | Ley 29733 Art. 13.3 · ISO 27701 A.1.2.4 | Evidencia de aceptación por omisión o casilla premarcada. |
| **R-012** | Consentimiento agrupado/atado | `WARNING` | ISO 27701 A.1.2.4 · RGPD Considerando 43 | Consentimiento atado a términos y condiciones generales. |
| **R-013** | Revocación asimétrica | `WARNING` | ISO 27701 A.1.3.5 | Consentimiento digital que exige trámite presencial u oneroso para revocar. |
| **R-014** | Aviso sin 6 elementos mínimos | `WARNING` | Ley 29733 Art. 18 | Omisión de identidad, finalidad, destinatarios o derechos ARCO. |
| **R-015** | Contrato DPA sin 8 cláusulas | `ERROR` | ISO 27701 Tabla A.2 · Art. 21 Ley 29733 | Contrato con encargado omite deber de confidencialidad o notificación de brechas. |
| **R-016** | Sobre-consentimiento | `WARNING` | Ley 29733 Art. 14 · Ley Universitaria 30220 | Consentimiento solicitado en procesos amparados en obligación legal o contrato esencial. |
| **R-017** | Transición sin registro historial | `ERROR` | ISO 27701 A.1.3.5 | Cambio a 'N' o 'R' sin entrada en `ce_consent_history`. |
| **R-018** | Aviso en borrador u obsoleto | `ERROR` | ISO 27701 A.1.3.4 | Aviso asociado se encuentra en estado 'B' (Borrador) u 'O' (Obsoleto). |
