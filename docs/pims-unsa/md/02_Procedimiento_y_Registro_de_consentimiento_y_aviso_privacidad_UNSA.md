> **Encabezado:** `Universidad Nacional de San Agustín de Arequipa (UNSA)` | `Uso Interno / Público (Sección 5)`

**Escudo Institucional de la Universidad Nacional de San Agustín de Arequipa (UNSA)**

**Universidad Nacional de San Agustín de Arequipa (UNSA)**

# Procedimiento y Registro de Consentimiento y Aviso de Privacidad

| Campo | Valor |
| --- | --- |
| Código: | `UNSA-PIMS-PRO-002` |
| Versión: | `2.0` |
| Fecha de la versión: | `24-11-2026` |
| Creado por: | Equipo Técnico PIMS (Agente de Consentimiento — AudiCode + GESTITEL) / OTI (`05.03`) y Secretaría General (`05.01`) |
| Aprobado por: | Rectorado — Dr. Richar Paredes Orue (`01.03`) / Consejo Universitario (`01.02`) — `[Pendiente de firma]` |
| Nivel de confidencialidad: | Uso Interno (Secciones 1–4, 6–7) / Público (Sección 5: Aviso de Privacidad v2.0 y Cláusula FUT) |
| Rol PIMS aplicable: | Responsable del tratamiento (*PII Controller*) — ISO/IEC 27701:2025 (`A.1.2.4`, `A.1.2.5`, `A.1.3.3`–`A.1.3.5`) |
| Oficial de Datos Personales (ODP): | `[Pendiente de designación formal por Resolución Rectoral e incorporación en el ROF]` · Canal operativo: `odp@unsa.edu.pe` |

---

## Historial de modificaciones

| **Fecha** | **Versión** | **Creado por** | **Descripción de la modificación** |
| --- | --- | --- | --- |
| 01-03-2021 | 1.0 | Secretaría General / Administración UNSA | Emisión de Política 2021 sin procedimiento operativo de consentimiento, sin *Consent Ledger* y sin cláusula informativa en el FUT (`RCU N.º 0262-2020`). |
| 24-11-2026 | 2.0 | Equipo Técnico PIMS (AudiCode + GESTITEL) / OTI (`05.03`) | Creación del procedimiento integral bajo **ISO/IEC 27701:2025**, **Ley N.º 29733**, **D.S. N.º 016-2024-JUS** y reglas **AudiCode `R-001`–`R-018`**. Incluye Aviso de Privacidad v2.0 corregido, Cláusula Correctiva para el FUT y *Consent Ledger* sintético de 12 registros con hashes SHA-256 reales. |

## Tabla de contenido

- [1. Objetivo, alcance y referencias](#1-objetivo-alcance-y-referencias)
- [2. Reglas de obtención, granularidad y prueba del consentimiento (A.1.2.4 – A.1.2.5)](#2-reglas-de-obtención-granularidad-y-prueba-del-consentimiento-a124--a125)
- [3. Simetría y gestión de modificación o revocación (A.1.3.5)](#3-simetría-y-gestión-de-modificación-o-revocación-a135)
- [4. Requisitos mínimos del Aviso de Privacidad (A.1.3.3 – A.1.3.4)](#4-requisitos-mínimos-del-aviso-de-privacidad-a133--a134)
- [5. Aviso de Privacidad Institucional UNSA v2.0 y Cláusula Correctiva FUT](#5-aviso-de-privacidad-institucional-unsa-v20-y-cláusula-correctiva-fut)
  - [5.1. Aviso de Privacidad Institucional UNSA v2.0 (Corregido)](#51-aviso-de-privacidad-institucional-unsa-v20-corregido)
  - [5.2. Cláusula Informativa Correctiva para insertar en el FUT (RCU N.º 0262-2020)](#52-cláusula-informativa-correctiva-para-insertar-en-el-fut-rcu-nº-0262-2020)
- [6. Registro de Evidencias de Consentimiento (Consent Ledger sintético)](#6-registro-de-evidencias-de-consentimiento-consent-ledger-sintético)
  - [6.1. Matriz de cobertura de reglas deterministas AudiCode (R-001 a R-018)](#61-matriz-de-cobertura-de-reglas-deterministas-audicode-r-001-a-r-018)
- [7. Gestión de registros y aprobación](#7-gestión-de-registros-y-aprobación)

---

## 1. Objetivo, alcance y referencias

Este documento establece las reglas operativas de la **Universidad Nacional de San Agustín de Arequipa (UNSA)** para determinar cuándo procede recabar el consentimiento frente a otras bases legales (`A.1.2.3`), cómo obtenerlo de forma válida, registrar su evidencia criptográfica, habilitar su modificación o revocación simétrica y emitir avisos de privacidad conformes a **ISO/IEC 27701:2025** (`A.1.2.4`, `A.1.2.5`, `A.1.3.3`, `A.1.3.4`, `A.1.3.5`), **Ley N.º 29733**, **D.S. N.º 016-2024-JUS**, **Ley Universitaria N.º 30220** y **D.L. N.º 1412**.

Aplica a todos los puntos de captura de PII físicos y digitales de la UNSA: Campus Virtual, Aula Virtual, Sistema de Matrícula (`06.07` Dirección de Servicios Académicos), portales de **Admisión (`06.06`)** y CEPRUNSA, **Comedor Universitario y Salud (`06.04`)**, **Bolsa de Trabajo (`06.04.01`)**, **Repositorio y Bibliotecas (`06.12.02` Unidad de Gestión de la Información)**, portales de **INFOUNSA**, eventos de **OCEÍI (`04.05`)** y **Mesa de Partes física/virtual (`05.01.01` Unidad de Trámite Documentario y Atención al Usuario)** mediante el **FUT (`RCU N.º 0262-2020`)**.

---

## 2. Reglas de obtención, granularidad y prueba del consentimiento (`A.1.2.4` – `A.1.2.5`)

Antes de diseñar cualquier formulario o flujo de captura en los sistemas de la UNSA, el propietario del proceso verificará en el ROPA (`UNSA-PIMS-ROPA-003`, columna `Dictamen SK-C01`) si el tratamiento se encuentra amparado en el **Art. 14 de la Ley N.º 29733** (obligación legal, potestad pública universitaria o ejecución contractual) o si exige **consentimiento**. Cuando proceda consentimiento, se aplican de manera obligatoria las siguientes reglas, auditadas automáticamente por el motor **AudiCode (`R-001`–`R-018`)**:

1. **Prohibición de sobre-consentimiento (`R-016` / `A.1.2.3`):** No se solicitará consentimiento en trámites cuya base legal sea mandato de la Ley N.º 30220 o relación contractual esencial (p. ej., Matrícula Regular `PROC-UNSA-01`, Concurso Público Docente `PROC-UNSA-05`, expedición de grados/títulos `05.01.04` o Acceso a la Información Pública TUPA N.º 3), proveyéndose únicamente el **Deber de Información (Art. 18)**.
2. **Finalidad determinada, explícita y no genérica (`R-001` / `A.1.2.2`):** Quedan prohibidas las finalidades abiertas (*"fines varios"*, *"cualquier finalidad conexa"*, *"uso interno"*). Toda cláusula debe describir un objetivo específico y medible de al menos 8 caracteres vinculado a un proceso del Mapa `RCU N.º 0103-2026`.
3. **Consentimiento libre, granular y sin ataduras (`R-012` / `A.1.2.4`):** No se condicionará un servicio universitario o educativo a la aceptación de finalidades secundarias (publicidad de cursos en INFOUNSA, cesión de CV a empresas en Bolsa de Trabajo, publicación voluntaria en portal o envío de avisos por WhatsApp). Cada finalidad distinta dispondrá de su propia casilla independiente, prohibiéndose el consentimiento ómnibus unido a términos generales.
4. **Acción afirmativa clara y prohibición de *opt-out* (`R-011` / `A.1.4.2`):** Todas las casillas de consentimiento deben presentarse **desmarcadas por defecto**. Queda prohibido el consentimiento presunto, tácito o por *opt-out* (como la antigua cláusula de cambio unilateral de finalidad de INFOUNSA).
5. **Consentimiento expreso y por escrito para datos sensibles (`R-010` / Art. 13.5 Ley N.º 29733):** El tratamiento de datos biométricos (huella/facial en torniquetes del Comedor Universitario `PROC-UNSA-02`), salud/psicopedagogía (`06.04.03`) o fichas médicas voluntarias requiere consentimiento expreso **por escrito** (firma manuscrita o firma/autenticación electrónica verificable). En el Comedor Universitario deberá ofrecerse siempre una alternativa no biométrica (verificación física mediante carné universitario y DNI).
6. **Protección reforzada de menores de 18 años (`R-007` / D.S. N.º 016-2024-JUS):** Remediando la brecha de la política 2021, todo consentimiento relativo a menores de **18 años** (postulantes escolares en **CEPRUNSA `PROC-UNSA-06`**, talleres `UPACDR`, actividades culturales) deberá ser otorgado por el padre, madre o tutor legal debidamente acreditado, registrando obligatoriamente su **nombre completo y número de DNI** en el *Consent Ledger*.
7. **Vigencia del aviso asociado (`R-006`, `R-018` / `A.1.3.4`):** Ningún formulario en producción podrá vincularse a un aviso inexistente, en estado **Borrador (`B`)** (p. ej., `POL-BORRADOR-CEPRUNSA-v0.9`) ni **Obsoleto (`O`)**.
8. **Trazabilidad probatoria, telemetría e integridad (`R-002`, `R-004`, `R-005`, `R-008`, `R-009` / `A.1.2.5`):** Todo registro en el *Consent Ledger* debe contener identificador seudonimizado, versión exacta del aviso exhibido, marca temporal coherente (`granted_at <= expires_at`), telemetría digital (`ip_address` y `evidence_url` en capturas web `'W'`), ausencia de duplicados contradictorios simultáneos (`'O'` vs `'N'/'R'`) y un **hash criptográfico SHA-256 íntegro (64 caracteres hexadecimales)** de la evidencia capturada.

---

## 3. Simetría y gestión de modificación o revocación (`A.1.3.5`)

1. **Principio de simetría de canal y gratuidad absoluta (`R-013` / D.S. N.º 016-2024-JUS):** Retirar o modificar el consentimiento debe ser tan sencillo y gratuito como otorgarlo. Si el consentimiento se otorgó mediante Campus Virtual, formulario web o correo electrónico, su revocación estará habilitada por el mismo portal web (botón de gestión de preferencias) o por correo electrónico simple a **`odp@unsa.edu.pe`**, quedando **estrictamente prohibido** exigir trámite presencial obligatorio, carta notarial, firma legalizada o pago de tasa administrativa. Adicionalmente, permanece disponible la Mesa de Partes presencial en **Calle San Agustín N.º 115, Cercado de Arequipa** y la Mesa de Partes Virtual (`05.01.01`).
2. **Plazo de atención:** Toda solicitud de revocación o restricción se ejecutará operativamente en un plazo máximo de **48 horas hábiles** en plataformas digitales administradas por **OTI (`05.03`)**, sin exceder nunca el límite legal máximo de **10 días hábiles** previsto en el **D.S. N.º 016-2024-JUS** (y **20 días hábiles** para solicitudes de Acceso).
3. **Bitácora inmutable de transiciones (`R-003`, `R-017`) y notificación a terceros (`A.1.3.8`):** Todo cambio a estado `Revocado` (`R`) o `No Otorgado` (`N`) exige fecha explícita, constancia del motivo u observación y registro obligatorio en la bitácora histórica (`ce_consent_history`). La revocación no afecta la licitud del tratamiento previo, pero obliga al cese inmediato del tratamiento futuro y a notificar dentro de **48 horas hábiles** a los encargados y terceros receptores (p. ej., proveedor biométrico bajo `DPA-BIOM-2026`, empresas en Bolsa de Trabajo bajo `DPA-EMPLEO-2026`, consorcios internacionales).

---

## 4. Requisitos mínimos del Aviso de Privacidad (`A.1.3.3` – `A.1.3.4`)

De acuerdo con `A.1.3.3`, `A.1.3.4`, la guía `B.1.3.3`–`B.1.3.4` y el **Art. 18 de la Ley N.º 29733** (`R-014`), el Aviso de Privacidad UNSA v2.0 cumple íntegramente los 13 elementos obligatorios:

| **N.º** | **Elemento obligatorio del Aviso (`B.1.3.3` / Art. 18 Ley N.º 29733)** | **Verificación** |
| :---: | --- | --- |
| 1 | Identidad y datos de contacto del Responsable del tratamiento y de su ODP (incluyendo brecha en ROF). | Cumplido (Aviso v2.0, Sec. 1) |
| 2 | Finalidades específicas y determinadas del tratamiento (`A.1.2.2`, sin cláusulas genéricas `R-001`). | Cumplido (Aviso v2.0, Sec. 3) |
| 3 | Base legal de cada tratamiento (`A.1.2.3`): diferenciación Art. 14 vs. Consentimiento Art. 13/15. | Cumplido (Aviso v2.0, Sec. 3) |
| 4 | Origen de la PII (cuando no se obtiene directamente del titular, p. ej., RENIEC/MINEDU/SUNEDU). | Cumplido (Aviso v2.0, Sec. 2) |
| 5 | Carácter obligatorio o facultativo del suministro de PII y consecuencias de la negativa. | Cumplido (Aviso v2.0, Sec. 3) |
| 6 | Destinatarios o categorías de destinatarios de la PII y denominación de bancos de datos. | Cumplido (Aviso v2.0, Sec. 2 y 4) |
| 7 | Transferencias internacionales previstas, países/organizaciones y garantías (`A.1.5.2`–`A.1.5.3`). | Cumplido (Aviso v2.0, Sec. 4) |
| 8 | Plazo de conservación concreto o criterios para determinarlo (`A.1.4.8`, sin indefinición). | Cumplido (Aviso v2.0, Sec. 5) |
| 9 | Derechos ARCO y copia/portabilidad (`A.1.3.6`–`A.1.3.9`), canales gratuitos y plazos D.S. `016-2024-JUS`. | Cumplido (Aviso v2.0, Sec. 7) |
| 10 | Derecho y mecanismo simétrico de revocación del consentimiento (`A.1.3.5`). | Cumplido (Aviso v2.0, Sec. 7) |
| 11 | Existencia de decisiones automatizadas o elaboración de perfiles (`A.1.3.11`). | Cumplido (Aviso v2.0, Sec. 6) |
| 12 | Derecho a presentar reclamación ante la Autoridad Nacional (ANPDP — MINJUSDH) y canal. | Cumplido (Aviso v2.0, Sec. 8) |
| 13 | Momento de provisión ("just-in-time") y regla de notificación ante cambios sustanciales. | Cumplido (Aviso v2.0, Sec. 9) |

---

## 5. Aviso de Privacidad Institucional UNSA v2.0 y Cláusula Correctiva FUT

### 5.1. Aviso de Privacidad Institucional UNSA v2.0 (Corregido)

> *Texto oficial vigente para publicación en portal institucional, sistemas académicos, Campus/Aula Virtual, INFOUNSA y enlace desde formularios (`A.1.3.4`):*

**AVISO DE PRIVACIDAD — UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA (UNSA)** *(Código `UNSA-AVISO-GRAL-v2.0` — Versión `2.0` — Vigente desde `24-11-2026`)*

1. **Identidad y contacto del Responsable (`A.1.3.4`):** La **Universidad Nacional de San Agustín de Arequipa (UNSA)**, identificada con RUC `20163646499` y domicilio legal en **Calle Santa Catalina N.º 117, Cercado de Arequipa, Perú**, es responsable del tratamiento de sus datos personales. Puede contactar para asuntos de privacidad a través del correo **`odp@unsa.edu.pe`**, de la Mesa de Partes Virtual institucional o presencialmente en **Calle San Agustín N.º 115, Cercado de Arequipa** (atención de Secretaría General). *Nota de transparencia institucional:* La designación formal del Oficial de Datos Personales (ODP) por Resolución Rectoral y su incorporación en el ROF (`RCU N.º 0306-2022`) se encuentra en trámite (`[Pendiente de designación formal por Resolución Rectoral]`), operando el buzón `odp@unsa.edu.pe` como canal oficial vigente bajo coordinación de Secretaría General, OTI y Asesoría Jurídica.
2. **Datos personales que tratamos, bancos de datos y origen:** Tratamos únicamente las categorías de datos pertinentes a su vínculo con la UNSA: datos de identidad y contacto, datos académicos y de matrícula, datos laborales y escalafonarios, datos económicos/tributarios y de pagos TUPA, datos sensibles de salud/psicopedagogía, socioeconómicos o biométricos (cuando aplique consentimiento escrito o mandato legal) e imagen/voz en eventos o plataformas educativas. Sus datos se incorporan según su condición a los bancos de datos institucionales denominados *"Estudiantes"*, *"Postulantes"*, *"Grados y Títulos"*, *"Egresados"*, *"Usuarios de Biblioteca"*, *"Convenios, Becas y pasantías"*, *"Recursos Humanos"*, *"Proveedores"*, *"Administrados"*, *"Seguridad y Vigilancia"*, *"Usuarios Comedor Universitario"* y *"Bolsa de Empleo UNSA"* (cuya actualización de códigos de inscripción ante el RNPDP se gestiona ante la ANPDP). Cuando los datos no se recaben directamente de usted, podrán obtenerse por interoperabilidad estatal (RENIEC, SUNEDU, MINEDU, SERVIR, ESSALUD, MEF) para verificar identidad, grados o requisitos legales.
3. **Finalidades y bases legales (`A.1.2.2` – `A.1.2.3`):**
   - **Finalidades primarias por mandato legal o relación contractual (NO requieren consentimiento — Art. 14 incs. 1, 5 y 12 Ley N.º 29733):** Admisión universitaria regular, matrícula, registro de notas, carnés universitarios, otorgamiento y revalidación de grados y títulos (`06.07` DSA y `05.01.04`), concursos y gestión de recursos humanos (`05.02.01`), contratación pública, tesorería y trámites TUPA (`RCU N.º 0936-2017`), seguridad física del campus (`05.02.06.04`) y Acceso a la Información Pública (`05.01`). *Suministro obligatorio:* La negativa a proporcionar los datos exigidos por ley o reglamento impedirá procesar su matrícula, contratación, título o trámite TUPA.
   - **Finalidades sujetas a consentimiento expreso, libre y granular (SÍ requieren consentimiento — Arts. 13 y 15 Ley N.º 29733):** (a) Uso de lectores biométricos en el Comedor Universitario y seguimiento nutricional (`Art. 13.5` por escrito; facultativo — puede optar por verificación con carné y DNI); (b) Publicación de CV y cesión a empresas en la Bolsa de Trabajo; (c) Transferencia internacional de identificadores a bases científicas externas (Scopus, IEEE Xplore, ScienceDirect) o publicación abierta voluntaria adicional de tesis; (d) Uso de imagen y voz en campañas comunicacionales o redes sociales (`04.05` OCEÍI); (e) Envío de información promocional de cursos de extensión e **INFOUNSA**; y (f) Participación de **menores de 18 años** en ciclos escolares CEPRUNSA o talleres recreativos mediante autorización verificada (nombre y DNI) de padre, madre o tutor legal. *Carácter facultativo:* Negar estas autorizaciones opcionales no impedirá acceder a los servicios educativos esenciales.
4. **Destinatarios y transferencias internacionales (`A.1.5.2`–`A.1.5.3`):** Sus datos podrán comunicarse a entidades públicas peruanas en el ámbito de sus competencias legales (SUNEDU, MINEDU, MEF, SERVIR, ESSALUD, Contraloría General) y a encargados de tratamiento contratados por la UNSA bajo Acuerdos de Encargo (DPA) que garantizan confidencialidad y seguridad (`A.1.2.7`). Para acceso a consorcios bibliográficos, revistas indizadas, convenios de movilidad (`04.03`), nube educativa o difusión en redes sociales, podrá producirse transferencia internacional hacia **Estados Unidos** y países de la **Unión Europea (incluidos Países Bajos)**, amparada en cláusulas contractuales tipo de protección de datos o en su consentimiento expreso previo (Art. 15 Ley N.º 29733).
5. **Plazo de conservación (`A.1.4.8`):** Sus datos no se conservan de forma indefinida. Se mantendrán únicamente durante la vigencia de la relación universitaria, laboral, contractual o del trámite administrativo correspondiente, más los plazos legales de custodia documental y archivística aplicables (p. ej., actas académicas, grados/títulos y legajos de personal conforme a la Ley N.º 25323 del Sistema Nacional de Archivos; 10 años en papeles de control gubernamental; 30 días calendario en registros ordinarios de videovigilancia; y hasta la revocación o vencimiento del periodo académico en datos opcionales sujetos a consentimiento), procediéndose luego a su eliminación segura o anonimización (`A.1.4.6`).
6. **Decisiones automatizadas (`A.1.3.11`):** La UNSA no adopta decisiones que produzcan efectos jurídicos o afecten significativamente al titular basadas **únicamente** en tratamiento automatizado o perfilado. Las evaluaciones académicas, de admisión, becas, fraccionamiento socioeconómico y selección de personal cuentan con revisión e intervención humana de las unidades competentes; ante cualquier proceso con apoyo algorítmico, usted tiene derecho a solicitar explicación e intervención humana directa.
7. **Sus derechos ARCO y revocación del consentimiento (`A.1.3.5` – `A.1.3.10`):** Usted puede ejercer **gratuitamente** sus derechos de Acceso, Rectificación, Cancelación, Oposición (ARCO), portabilidad/copia estructurada y **modificación o revocación del consentimiento en cualquier momento** (sin efectos retroactivos) escribiendo a **`odp@unsa.edu.pe`**, desde el módulo de preferencias del portal web/Campus Virtual o por Mesa de Partes física (`Calle San Agustín N.º 115`) o virtual. Atenderemos su solicitud en un plazo máximo de **20 días hábiles** (Acceso) y **10 días hábiles** (Rectificación, Cancelación, Oposición y Revocación gratuita) conforme al **D.S. N.º 016-2024-JUS**, notificando además a los terceros o encargados que recibieron sus datos.
8. **Reclamaciones ante la Autoridad de Control:** Si considera que su solicitud no fue atendida conforme a ley o que sus derechos han sido vulnerados, puede presentar una reclamación ante la **Autoridad Nacional de Protección de Datos Personales (ANPDP)** del Ministerio de Justicia y Derechos Humanos (`https://www.gob.pe/anpdp` / Calle Scipión Llona N.º 350, Miraflores, Lima).
9. **Actualizaciones del Aviso:** Cualquier modificación que amplíe finalidades o incorpore nuevos destinatarios será notificada oportunamente a través del portal institucional y su correo registrado antes de iniciar el nuevo tratamiento, recabándose un nuevo consentimiento expreso cuando corresponda.

---

### 5.2. Cláusula Informativa Correctiva para insertar en el FUT (`RCU N.º 0262-2020`)

> *Para remediar las brechas `R-006`, `R-007`, `R-010`, `R-012`, `R-014` y `A.1.3.5` detectadas en la auditoría forense del Formulario Único de Trámite (`RCU N.º 0262-2020`, pág. 4), se dispone la corrección del rótulo de la Sección III (eliminando la referencia errónea exclusiva a "pedido de información" y sustituyéndola por `"III.- PETITORIO (Expresión concreta y precisa del trámite TUPA o solicitud):"`), la precisión del carácter facultativo del campo `WHATSAPP` y `DOMICILIO` cuando la notificación sea electrónica, y la incorporación obligatoria de la **Sección VI** antes del bloque de firma:*

**VI.- PROTECCIÓN DE DATOS PERSONALES (LEY N.º 29733 · D.S. N.º 016-2024-JUS · AVISO `UNSA-AVISO-GRAL-v2.0`):**

1. **Deber de información (Art. 18 Ley N.º 29733):** La **Universidad Nacional de San Agustín de Arequipa (UNSA)**, con domicilio en Calle Santa Catalina N.º 117, Cercado de Arequipa, incorporará los datos personales consignados en el presente FUT al banco de datos institucional correspondiente a su condición (*"Administrados"*, *"Estudiantes"*, *"Grados y Títulos"* o *"Recursos Humanos"*) con la única finalidad de tramitar, evaluar y resolver el procedimiento TUPA o petición administrativa solicitada (base legal: **Art. 14 incs. 1, 5 y 12 de la Ley N.º 29733** y **Ley N.º 30220**), pudiendo compartirlos únicamente con entidades públicas competentes (p. ej., SUNEDU) o encargados vinculados por contrato. El suministro de los datos exigidos por el TUPA (`RCU N.º 0936-2017`) es obligatorio para admitir el trámite; el campo **WhatsApp** es facultativo. Los datos se conservarán durante la tramitación y los plazos de archivo institucional aplicables. Puede ejercer gratuitamente sus derechos **ARCO** (20 días hábiles Acceso; 10 días hábiles R/C/O) en **`odp@unsa.edu.pe`**, Mesa de Partes Virtual o Calle San Agustín N.º 115, así como consultar la versión íntegra del Aviso `UNSA-AVISO-GRAL-v2.0` en `www.unsa.edu.pe/privacidad`.
2. **Autorizaciones opcionales y específicas (marque solo si autoriza — casillas no premarcadas):**
   - `☐` **Notificación facultativa por WhatsApp:** Autorizo expresamente a la UNSA a remitir alertas de estado de este trámite al número de WhatsApp indicado *(opcional; puede revocarse gratuitamente en cualquier momento escribiendo a `odp@unsa.edu.pe`)*.
   - `☐` **Tratamiento de anexos con datos sensibles de salud (solo trámites como Reserva de Matrícula TUPA N.º 15 u otros con certificados médicos):** Otorgo mi consentimiento expreso y por escrito (**Art. 13.5 Ley N.º 29733**) para que la unidad competente evalúe los documentos médicos adjuntos exclusivamente para sustentar mi solicitud, bajo custodia confidencial restringida.
   - `☐` **Difusión abierta en Repositorio Institucional (solo trámites de grado/título TUPA N.º 47, 48, 73):** Autorizo la publicación en acceso abierto de mi trabajo de investigación/tesis conforme a los parámetros señalados en el anexo de autorización.
3. **Acreditación obligatoria cuando el solicitante sea menor de 18 años (`R-007`):**
   - Apellidos y Nombres del padre, madre o tutor legal: `___________________________________________`
   - N.º de DNI del representante legal: `________________` · Vínculo: `________________` · Firma del representante: `__________________`

---

## 6. Registro de Evidencias de Consentimiento (*Consent Ledger* sintético)

> **Nota sobre datos sintéticos:** Todos los titulares consignados a continuación son **100 % sintéticos** (`DNI 70000001` a `70000012`), creados exclusivamente para demostración y verificación del motor **AudiCode + GESTITEL**. Todos los hashes son **SHA-256 reales (64 caracteres hexadecimales)** generados criptográficamente.

| **ID Evidencia** | **ID Titular (seudonimizado / DNI sintético)** | **Finalidad específica (`A.1.2.2`) y Macroproceso** | **Versión del Aviso aceptado** | **Estado** | **Fecha y hora (Local -05:00)** | **Canal de captura / revocación** | **Evidencia técnica / documental (SHA-256 real, IP/URL, tutor o regla AudiCode)** | **Terceros notificados tras revocación (`A.1.3.8`)** | **Responsable** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `EVD-UNSA-2026-001` | `SUBJ-70000001` (Lucía Fernanda Quispe Mamani — DNI `70000001`) | `PROC-UNSA-02` (`M2`): Control biométrico dactilar y seguimiento nutricional en Comedor Universitario 2026-B (escrito, con alternativa carné/DNI informada). | `POL-UNSA-BIEN-v2.0` | `Otorgado` | `2026-03-04T09:15:22-05:00` | Presencial escrito (`F`) — Ventanilla Comedor Universitario | Formulario firmado `FORM-BIOM-001.pdf` · SHA-256: `b63f2831266033297431bcb1b19c00a4e3247c58a961c31539c81e5708e76235` | No aplica | `06.04.04` Unidad de Comedor Universitario |
| `EVD-UNSA-2026-002` | `SUBJ-70000002` (Mateo Sebastián Condori Flores — DNI `70000002`) | `PROC-UNSA-03` (`M2`): Publicación de CV y cesión a empresas empleadoras en Bolsa de Trabajo UNSA. | `AVISO-EMPLEO-v1.3` | `Otorgado` | `2026-04-10T14:20:05-05:00` | Web (`W`) — Portal Bolsa de Trabajo | IP `190.236.44.18` · URL `https://empleabilidad.unsa.edu.pe/registro` · SHA-256: `0a743536e9c2391db3217de8755d9e317168103fa3bb370cffab5a7975d1b363` | No aplica | `06.04.01` Unidad de Desarrollo Estudiantil |
| `EVD-UNSA-2026-003` | `SUBJ-70000003` (Valeria Camila Huamán Ccahuana — DNI `70000003`) | `PROC-UNSA-04` (`M3`): Transferencia internacional de identificador institucional a Scopus, IEEE Xplore y ScienceDirect (EE. UU. / UE). | `POL-BIBLIO-UNSA-v3.1` | `Otorgado` | `2026-03-18T11:02:41-05:00` | Web (`W`) — Portal Biblioteca Central | IP `181.65.112.90` · URL `https://bibliotecas.unsa.edu.pe/acceso-bases` · SHA-256: `f58124e50e02f5077b82054bddac40d5fb88efa1acc00781105186d54f00d1bf` | No aplica | `06.12.02` Unidad de Gestión de la Información |
| `EVD-UNSA-2026-004` | `SUBJ-70000004` (Diego Alonso Apaza Chávez — DNI `70000004`, menor de 17 años) | `PROC-UNSA-06` (`M1`): Inscripción y seguimiento académico de menor de edad en ciclo escolar CEPRUNSA con autorización parental. | `UNSA-AVISO-GRAL-v2.0` | `Otorgado` | `2026-05-02T16:45:10-05:00` | Web (`W`) + verificación DNI tutor — Portal CEPRUNSA | Tutor: `Carmen Rosa Chávez Paredes (DNI-70000104)` · IP `190.117.88.14` · URL `https://ceprunsa.unsa.edu.pe/consentimiento` · SHA-256: `3a7629caa4a0ea026fe27adb9a4e75ea2084c8767d90702fa23ffd08cf8f3a3c` | No aplica | `06.06` Dirección de Admisión / CEPRUNSA |
| `EVD-UNSA-2026-005` | `SUBJ-70000005` (Camila Sofía Paredes Ticona — DNI `70000005`) | `E6` (`OCEÍI`): Autorización expresa de captación y difusión de imagen/voz en campaña institucional de aniversario UNSA. | `UNSA-AVISO-GRAL-v2.0` | `Otorgado` | `2026-06-12T10:30:00-05:00` | Digital (`D`) — Formulario Campus Virtual | IP `200.48.225.31` · URL `https://campus.unsa.edu.pe/oceii/imagen` · SHA-256: `fc3e5c41cc564f5c18a4f4f448ce09ef12395043a57599af6f3655362c07de6a` | No aplica | `04.05` OCEÍI |
| `EVD-UNSA-2026-006` | `SUBJ-70000006` (Renato Gabriel Vilca Zevallos — DNI `70000006`) | `PROC-UNSA-03` (`M2`): Cesión de perfil curricular en Bolsa de Trabajo UNSA (otorgado `2026-03-08`; revocado gratuitamente por el titular). | `AVISO-EMPLEO-v1.3` | `Revocado` | `2026-08-19T17:05:33-05:00` | Web (`W`) — Botón simétrico de revocación / `odp@unsa.edu.pe` | Revocado por titular vía portal; entrada registrada en `ce_consent_history` (`R-003`/`R-017` OK) · SHA-256: `7f0b88c4e8a8ff62da03eba4a0ea4ed78d66fe1b6876b0a49186b920c1ce7281` | Notificado a `Empleos Globales Perú S.A.` (`DPA-EMPLEO-2026`) y 2 empresas receptoras el `2026-08-20` (`A.1.3.8`) | `06.04.01` Unidad de Desarrollo Estudiantil / ODP |
| `EVD-UNSA-2026-007` | `SUBJ-70000007` (Andrea Milagros Torres Cáceres — DNI `70000007`) | `M4` (`INFOUNSA`): Envío de información promocional y ofertas de cursos de extensión de INFOUNSA (otorgado `2026-02-20`; revocado). | `UNSA-AVISO-GRAL-v2.0` | `Revocado` | `2026-09-03T09:18:44-05:00` | Web (`W`) — Enlace simétrico de baja y confirmación `odp@unsa.edu.pe` | Solicitud gratuita de baja registrada en `ce_consent_history` (`R-003`/`R-017` OK) · SHA-256: `aea7be1e0cbaa2307adc80808a1945218558136b72ebdcf0f796084ffb96bbb9` | Lista de distribución interna `INFOUNSA` purgada el `2026-09-04` | INFOUNSA / `05.03` OTI |
| `EVD-UNSA-2026-008` | `SUBJ-70000008` (Sebastián Rodrigo Puma Gutiérrez — DNI `70000008`) | `PROC-UNSA-02` (`M2`): Control biométrico en Comedor Universitario para semestre anterior 2025-B (`granted_at: 2025-08-05`, vencido `2026-03-01`). | `POL-UNSA-BIEN-v2.0` | `Expirado` | `2026-03-01T23:59:59-05:00` | Cierre automático de vigencia (`A.1.4.8`) | Transición automática a `Expirado` al término del ciclo; plantillas biométricas suprimidas (`A.1.4.6`) · SHA-256: `2da2513e374052efe3c453106f6fac58d5d53c3d622e69964515deb250e4e7d5` | Notificado cierre a `Tecnologías Biométricas del Sur S.A.C.` (`DPA-BIOM-2026`) | `06.04.04` Comedor Universitario / `05.03` OTI |
| `EVD-UNSA-2026-009` | `SUBJ-70000009` (Jimena Paola León Benavides — DNI `70000009`, menor de 16 años) | `PROC-UNSA-06` (`M1`): Intento de inscripción de menor de 16 años en CEPRUNSA sin tutor ni aviso aprobado. | `POL-BORRADOR-CEPRUNSA-v0.9` | `Bloqueado (R-007, R-018)` | `2026-04-15T11:22:18-05:00` | Web (`W`) — Rechazado por compuerta AudiCode | Bloqueado antes de persistir: menor sin nombre/DNI de tutor (`R-007`) y uso de aviso en estado Borrador `'B'` (`R-018`) · SHA-256 log bloqueo: `0aa66fc6c1d8be60d45d1df676ecf6f3561af30ab0d2ec65958c322f9101df9f` | Tratamiento bloqueado; sin cesión a terceros | Compuerta AudiCode / `06.06` Admisión |
| `EVD-UNSA-2026-010` | `SUBJ-70000010` (Rodrigo Alejandro Salas Vega — DNI `70000010`) | `M4` (`INFOUNSA`): Intento de captura con finalidad `"fines varios"` y cláusula *opt-out* heredada de política INFOUNSA antigua. | `POL-INFOUNSA-LEGACY` (no catalogada) | `Bloqueado (R-001, R-006, R-011, R-014)` | `2026-05-19T15:08:50-05:00` | Web (`W`) — Formulario legado INFOUNSA | Bloqueado: finalidad genérica (`R-001`), aviso inexistente en catálogo (`R-006`), casilla premarcada/opt-out (`R-011`) y omisión de elementos Art. 18 (`R-014`) · SHA-256 log bloqueo: `a0db4ada48829b27317508346ab23ccf90dff7afc4ae77b4faa9b5e92dfb2a3e` | Tratamiento bloqueado; migrado a `UNSA-AVISO-GRAL-v2.0` | Compuerta AudiCode / `05.03` OTI |
| `EVD-UNSA-2026-011` | `SUBJ-70000011` (Diana Carolina Mendoza Ortiz — DNI `70000011`) | `PROC-UNSA-01` (`M1` / TUPA N.º 27): Intento de recabar consentimiento agrupado con términos generales para Matrícula Regular obligatoria. | `AVISO-MATRICULA-v1.0` | `Bloqueado (R-012, R-016)` | `2026-03-01T08:05:11-05:00` | Web (`W`) — Módulo de matrícula en adecuación | Bloqueado: consentimiento agrupado *ómnibus* (`R-012`) y sobre-consentimiento en proceso legal/contractual Ley 30220 (`R-016`) · SHA-256 log bloqueo: `cdeda8b1568717b66da8e401e320139357a8bf0c35d66db1ee8b8a76c50dfa1a` | Tratamiento redirigido a Deber de Información Art. 18 sin casilla de consentimiento | Compuerta AudiCode / `06.07` DSA |
| `EVD-UNSA-2026-012` | `SUBJ-70000012` (Kevin Mauricio Cárdenas Ramos — DNI `70000012`) | `PROC-UNSA-02` (`M2`): Registro anómalo de biometría enviado sin hash de evidencia, sin IP/URL, fecha de expiración incoherente y sin firma escrita. | `POL-UNSA-BIEN-v2.0` | `Bloqueado (R-002, R-004, R-005, R-009, R-010)` | `2026-07-07T13:44:29-05:00` | Web (`W`) — Carga defectuosa detectada en auditoría | Bloqueado: expirado activo (`R-002`), sin SHA-256 de origen (`R-004`), fechas invertidas (`R-005`), web sin IP/URL (`R-009`) y biometría sin estado `'O'` válido (`R-010`) · SHA-256 acta bloqueo: `b024e057371b693e0307961c213842397371c26458e63ee5bc5572a965dedbdc` | Bloqueado envío a lector biométrico; habilitado acceso físico con DNI/carné | Compuerta AudiCode / `06.04.04` Comedor |

### 6.1. Matriz de cobertura de reglas deterministas AudiCode (`R-001` a `R-018`)

Las 18 reglas deterministas del motor **AudiCode** (`rules.py`) operan de forma continua sobre el *Consent Ledger*, los Avisos de Privacidad y los contratos DPA de la UNSA:

| **Regla** | **Control / Base normativa** | **Cobertura en este procedimiento y controles UNSA** |
| --- | --- | --- |
| `R-001` | Ley 29733 Art. 12 · ISO 27701 `A.1.2.2` | Prohíbe finalidades vacías o genéricas (`EVD-UNSA-2026-010` bloqueado; remediación política 2021). |
| `R-002` | ISO 27701 `A.1.4.8` · Art. 12 Ley 29733 | Impide mantener estado `Otorgado` tras expiración (`EVD-UNSA-2026-008` expirado; `012` bloqueado). |
| `R-003` | Ley 29733 Art. 13.6 · ISO 27701 `A.1.3.5` | Exige fecha y motivo en toda revocación (`EVD-UNSA-2026-006`, `007`). |
| `R-004` | ISO 27701 `A.1.2.5` · ISO 27001 `A.8.15` | Exige SHA-256 de 64 hex válido en todo `Otorgado` (`EVD-UNSA-2026-001`–`005`; `012` bloqueado). |
| `R-005` | ISO 27701 `A.1.2.5` | Valida coherencia cronológica (`granted_at <= expires_at` / `revoked_at`; `EVD-UNSA-2026-012`). |
| `R-006` | ISO 27701 `A.1.3.4` · Ley 29733 Art. 18 | Exige versión de aviso catalogada (`EVD-UNSA-2026-010` bloqueado; brecha FUT remediada en Sec. 5.2). |
| `R-007` | D.S. `016-2024-JUS` · Protección menores | Exige nombre y DNI de padre/tutor en <18 años (`EVD-UNSA-2026-004` válido; `009` bloqueado). |
| `R-008` | ISO 27701 `A.1.2.5` | Bloquea registros simultáneos contradictorios (`'O'` vs `'N'/'R'`) para un mismo titular y proceso. |
| `R-009` | ISO 27701 `A.1.2.5` | Exige IP y URL en toda captura web (`'W'`) (`EVD-UNSA-2026-002`–`004` válidos; `012` bloqueado). |
| `R-010` | Ley 29733 Art. 13.5 | Exige consentimiento expreso escrito `'O'` para biometría/salud (`EVD-UNSA-2026-001`; `012` bloqueado). |
| `R-011` | Ley 29733 Art. 13.3 · ISO 27701 `A.1.2.4` | Prohíbe casillas premarcadas y *opt-out* (`EVD-UNSA-2026-010` bloqueado). |
| `R-012` | ISO 27701 `A.1.2.4` | Prohíbe consentimiento agrupado/ómnibus (`EVD-UNSA-2026-011` bloqueado; FUT corregido en Sec. 5.2). |
| `R-013` | ISO 27701 `A.1.3.5` · D.S. `016-2024-JUS` | Prohíbe exigir vía presencial/onerosa para revocar lo consentido digitalmente (`EVD-UNSA-2026-006`, `007`). |
| `R-014` | Ley 29733 Art. 18 · ISO 27701 `A.1.3.3` | Audita los 6 elementos mínimos en avisos (`UNSA-AVISO-GRAL-v2.0` y Sec. 5.2 conformes; `010` bloqueado). |
| `R-015` | ISO 27701 Tabla `A.2` · `A.1.2.7` | Audita las 8 cláusulas mandatorias en DPA (implementado en `UNSA-PIMS-DPA-004`). |
| `R-016` | Ley 29733 Art. 14 · Ley 30220 | Impide pedir consentimiento en Matrícula `PROC-UNSA-01` o Selección Docente `PROC-UNSA-05` (`011` bloqueado). |
| `R-017` | ISO 27701 `A.1.3.5` | Exige trazabilidad de transiciones `'N'/'R'` en `ce_consent_history` (`EVD-UNSA-2026-006`, `007`). |
| `R-018` | ISO 27701 `A.1.3.4` | Bloquea avisos en estado Borrador `'B'` u Obsoleto `'O'` (`EVD-UNSA-2026-009` bloqueado). |

---

## 7. Gestión de registros y aprobación

| **Nombre del registro** | **Ubicación de archivo** | **Responsable** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Registro de Evidencias de Consentimiento (*Consent Ledger* y `ce_consent_history`) | Base de datos PIMS UNSA (AudiCode + GESTITEL, administrada por `05.03` OTI) | OTI (`05.03`) y ODP (`odp@unsa.edu.pe`) | Integridad criptográfica SHA-256, registros inmutables (`A.3.25`), acceso por roles (`A.3.9`) y respaldo diario (`A.3.24`). | Duración del consentimiento + 5 años tras revocación o expiración (prescripción administrativa y fiscalización ANPDP). |
| Versiones históricas de Avisos de Privacidad y FUT | Repositorio documental PIMS — Secretaría General (`05.01`) | Secretaría General (`05.01`) y ODP (`odp@unsa.edu.pe`) | Control de versiones (`7.5.3`), historial de vigencia y respaldos (`A.3.24`). | 10 años desde la pérdida de vigencia de cada versión. |

**Aprobación del documento:**

**Rectorado — Universidad Nacional de San Agustín de Arequipa (`01.03`)**

Dr. Richar Paredes Orue — Rector

_________________________

`[Pendiente de firma]`

---
> **Pie de página:** `Procedimiento y Registro de Consentimiento y Aviso de Privacidad — UNSA` | `ver. 2.0 del 24-11-2026` | `Página 1 de 1`
> *Documento institucional adaptado a ISO/IEC 27701:2025 (2.ª edición), Ley N.º 29733 y D.S. N.º 016-2024-JUS.*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Plantilla núcleo del Agente de Consentimiento (AudiCode): sirve como referencia determinista para reglas R-001 a R-018 y rúbrica de 13 elementos B.1.3.3.
[^c2]: **Marco Marquez:** Marcador de brecha real UNSA (R-014): se mantiene explícito en borrador/revisión hasta la designación formal del ODP.
[^c3]: **Marco Marquez:** Implementa los controles A.1.2.4 y A.1.2.5: prohíbe casillas premarcadas (R-011), exige consentimiento escrito para biometría/salud (R-003) y valida tutor para menores (R-013).
[^c4]: **Marco Marquez:** Modelo validado contra los 13 requisitos B.1.3.3 de ISO/IEC 27701:2025 y los 6 incisos del Art. 18 de la Ley N.º 29733.
[^c5]: **Marco Marquez:** Remediación directa de la brecha detectada en el FUT (RCU N.º 0262-2020), incorporando finalidad, banco de datos, canal ARCO y firma diferenciada.
[^c6]: **Marco Marquez:** Pendiente de aprobación formal por Alta Dirección (01.03 Rectorado) antes de pasar a estado Vigente ('V').
