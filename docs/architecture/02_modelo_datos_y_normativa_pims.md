# ENTREGABLE 2 (FASE 1): MODELO DE DATOS RELACIONAL PIMS Y MARCO NORMATIVO ISO/IEC 27701:2025

**Auditoría de Sistemas de Información y Privacidad (PIMS)**  
**Entidad Auditada:** Universidad Nacional de San Agustín de Arequipa (UNSA)  
**Sistema Evaluado:** Plataforma GESTITEL (Esquema PostgreSQL `demo`) y Procesos Misionales Universitarios  
**Estándar de Referencia:** ISO/IEC 27701:2025 (Seguridad de la información, ciberseguridad y protección de la privacidad — Sistema de gestión de información de privacidad), en concordancia con ISO/IEC 27001:2022 y la Ley N° 29733 (Ley de Protección de Datos Personales de la República del Perú y su Reglamento D.S. 003-2013-JUS).  
**Fecha de Emisión:** Octubre 2026  
**Responsable Técnico:** Especialista Normativo y de Datos PIMS  

---

## 1. INTRODUCCIÓN Y METADATOS DEL ENTREGABLE

El presente documento constituye el **Entregable N° 2 de la Fase 1** del Plan Director de Auditoría de Sistemas de la Universidad Nacional de San Agustín (UNSA). Su finalidad primordial es articular formalmente el marco regulatorio internacional de privacidad (**ISO/IEC 27701:2025**, 2.ª edición) y nacional (**Ley N° 29733**) con el diseño técnico relacional de la base de datos de gobernanza PIMS implementada en la plataforma **GESTITEL** (archivo de volcado DDL/DML `/home/marco/Projects/Auditoria/Teoria/gestitel_base_de_datos.sql`).

La auditoría de sistemas sobre el cumplimiento de la privacidad no puede limitarse a la inspección declarativa de políticas en papel; requiere contrastar la efectividad técnica de los controles mediante la evidencia forense registrada en las tablas de la base de datos corporativa. En consecuencia, este informe desglosa el modelo de datos físico, especifica la semántica de cada atributo, analiza los mecanismos de consentimiento e inmutabilidad histórica, y establece el mapeo unívoco con cinco procesos operativos neurálgicos de la UNSA: **Matrícula Académica**, **Comedor Universitario**, **Biblioteca Virtual**, **Bolsa de Trabajo** y **Selección Docente**.

---

## 2. MARCO NORMATIVO COMPARATIVO ISO/IEC 27701:2025 vs. ISO/IEC 27701:2019

### 2.1 Evolución Estructural del Estándar: De Extensión a Sistema Autónomo

La publicación de la **2.ª edición de ISO/IEC 27701 en 2025** representa un cambio arquitectónico sustancial frente a la versión pionera de 2019:

1. **Estructura Armonizada (Harmonized Structure / Anexo SL):** Mientras que la versión 2019 se estructuraba como una mera "guía de extensión sectorial" sobre las cláusulas de ISO/IEC 27001:2013 e ISO/IEC 27002:2013, la edición 2025 se ha refundado como una norma de sistema de gestión completamente autónoma y certificable, alineada con las directrices de alto nivel de las normas ISO modernas (Cláusulas 4 a 10).
2. **Reubicación de Requisitos Específicos para Responsables (Controllers) y Encargados (Processors):** En la versión 2019, las directrices específicas para responsables del tratamiento (*PII controllers*) residían en la **Cláusula 7** y las directrices para encargados (*PII processors*) en la **Cláusula 8**. En la versión 2025, el cuerpo principal (Cláusulas 4–10) establece los requisitos generales del PIMS, mientras que las exigencias específicas para responsables y encargados se estructuran en el **Anexo A (Normativo - Controles obligatorios)** y el **Anexo B (Normativo - Guía de implementación)**:
   - **Tabla A.1 / B.1:** Controles para Responsables del tratamiento (*PII Controllers*), que engloba 31 controles normativos.
   - **Tabla A.2 / B.2:** Controles para Encargados del tratamiento (*PII Processors*), con 18 controles normativos.
   - **Tabla A.3:** Controles complementarios de seguridad de la información para privacidad, con 29 controles derivados de ISO/IEC 27001:2022.

A continuación se presenta la tabla de correlación exacta entre los requisitos clave solicitados por la auditoría (identificados bajo la numeración histórica de la Cláusula 7.2 de la versión 2019) y su correspondencia vigente en la norma ISO/IEC 27701:2025:

| Materia Auditada | Cláusula ISO/IEC 27701:2019 | Requisito / Control ISO/IEC 27701:2025 | Guía Anexo B ISO 27701:2025 | Concordancia Ley N° 29733 (Perú) |
|---|---|---|---|---|
| **Identificación de la Finalidad** | Cláusula 7.2.1 (*Identify and document purpose*) | **Control A.1.2.2** (*Identify and document purpose*) | B.1.2.2, B.1.3.3 | Art. 6 (Principio de Finalidad), Art. 18 (Información previa) |
| **Identificación de Base Legal** | Cláusula 7.2.2 (*Identify lawful basis*) | **Control A.1.2.3** (*Identify lawful basis*) | B.1.2.3, B.1.3.3 | Art. 4 (Principio de Legalidad), Art. 12 (Consentimiento), Art. 14 (Limitaciones) |
| **Determinación de Obtención del Consentimiento** | Cláusula 7.2.3 (*Determine when and how consent is obtained*) | **Control A.1.2.4** (*Determine when and how consent is to be obtained*) | B.1.2.4 | Art. 12 (Requisitos de validez), Art. 13 (Datos sensibles: consentimiento escrito) |
| **Obtención y Registro del Consentimiento** | Cláusula 7.2.4 (*Obtain and record consent*) | **Control A.1.2.5** (*Obtain and record consent*) | B.1.2.5, B.1.3.3 | Art. 12 (Carga de la prueba en el responsable), Reg. D.S. 003-2013-JUS Art. 12 |
| **Información al Titular / Avisos de Privacidad** | Cláusula 7.3.2 / 7.3.3 (*Determining and providing information*) | **Controles A.1.3.3 y A.1.3.4** (*Determining & providing information to PII principals*) | B.1.3.3, B.1.3.4 | Art. 18 (Derecho de información), Reg. Art. 13 y 14 |
| **Mecanismo de Revocación del Consentimiento** | Cláusula 7.3.4 (*Providing mechanism to modify or withdraw consent*) | **Control A.1.3.5** (*Providing mechanism to modify or withdraw consent*) | B.1.3.5 | Art. 12 (Revocatoria del consentimiento sin efectos retroactivos) |
| **Mecanismo de Oposición al Tratamiento** | Cláusula 7.3.5 (*Providing mechanism to object to processing*) | **Control A.1.3.6** (*Providing mechanism to object to PII processing*) | B.1.3.6 | Art. 22 (Derecho de Oposición / ARCO) |
| **Acceso, Rectificación y Supresión** | Cláusula 7.3.6 (*Access, correction and/or erasure*) | **Control A.1.3.7** (*Access, correction or erasure*) | B.1.3.7 | Arts. 19, 20 y 21 (Derechos de Acceso, Actualización, Inclusión, Rectificación y Cancelación) |
| **Obligación de Notificar a Terceros Cesionarios** | Cláusula 7.3.7 (*Controllers' obligations to inform third parties*) | **Control A.1.3.8** (*PII controllers' obligations to inform third parties*) | B.1.3.8 | Reg. D.S. 003-2013-JUS Art. 20 (Deber de comunicar la rectificación o cancelación) |
| **Transferencias Transfronterizas y Divulgación** | Cláusula 7.5.1 / 7.5.2 (*Basis for PII transfer / countries*) | **Controles A.1.5.2, A.1.5.3, A.1.5.4 y A.1.5.5** | B.1.5.2 a B.1.5.5 | Art. 15 (Flujo transfronterizo de datos personales), Reg. Arts. 31 a 34 |

---

### 2.2 Desglose Exhaustivo de los Controles Normativos del Anexo A (ISO 27701:2025)

#### 2.2.1 Grupo de Controles A.1.2: Condiciones para la Recolección y el Tratamiento

* **Control A.1.2.2 (Identificar y documentar la finalidad):** La organización debe delimitar, formalizar y documentar explícitamente las finalidades específicas para las cuales se recopilan y tratan los datos personales antes de que el tratamiento comience. En el modelo GESTITEL, esto se plasma en las columnas `purpose` y `purpose_category` de `demo.core_consent` y en el campo `objective` de `demo.core_process`.
* **Control A.1.2.3 (Identificar la base legal):** La organización debe evaluar y documentar la base legal concreta que autoriza cada tratamiento. Las bases admitidas incluyen: (a) consentimiento del titular, (b) ejecución de un contrato o relación jurídica, (c) obligación legal formal de la entidad, (d) intereses vitales del titular, y (e) fines de interés público amparados en ley. En GESTITEL se registra en la columna `legal_basis` de `demo.core_consent` y `demo.core_personaldataoperation`.
* **Control A.1.2.4 (Determinar cuándo y cómo obtener el consentimiento):** La organización debe documentar un proceso verificable para decidir en qué escenarios es exigible el consentimiento y bajo qué modalidades debe recabarse. Debe prever la granularidad por finalidad, el tratamiento especial de datos de menores o de categorías sensibles, y la ausencia de vicios de la voluntad.
* **Control A.1.2.5 (Obtener y registrar el consentimiento):** La organización debe capturar el consentimiento de forma que constituya un **registro probatorio inmutable (*Consent Ledger*)**. Dicho registro debe demostrar de manera inequívoca: *quién consintió*, *cuándo lo hizo*, *qué texto legal o aviso de privacidad se le exhibió*, *mediante qué mecanismo específico actuó*, y *la evidencia técnica de integridad (hash SHA-256)*. En GESTITEL se materializa en la tabla `demo.core_consent`.
* **Control A.1.2.6 (Evaluación de impacto en la privacidad - EIPD/DPIA):** Es mandatorio llevar a cabo una EIPD previa siempre que un tratamiento planificado involucre alto riesgo para los derechos de los titulares (tratamientos a gran escala, datos biométricos, perfilamiento automatizado). GESTITEL lo articula a través de la tabla `demo.core_personaldataimpactassessment`.
* **Control A.1.2.7 (Contratos con encargados del tratamiento):** Se exige contrato formal por escrito que vincule a todo tercero que actúe como encargado (*processor*), obligándolo a aplicar controles equivalentes del Anexo A (Tabla A.2).
* **Control A.1.2.8 (Corresponsabilidad del tratamiento):** Cuando dos o más entidades determinen conjuntamente los medios y fines, deberán formalizar mediante acuerdo escrito la asignación transparente de sus responsabilidades PIMS frente a los titulares.
* **Control A.1.2.9 (Registros relacionados con el tratamiento):** Mantenimiento continuo del inventario y registro de actividades de tratamiento (ROPA / Registro de Hechos). En GESTITEL se implementa en `demo.core_personaldataoperation`.

#### 2.2.2 Grupo de Controles A.1.3: Obligaciones con los Titulares de los Datos

* **Control A.1.3.2 (Determinar y cumplir obligaciones con titulares):** Instrumentar canales formales para que los titulares ejerzan sus potestades legales sin dilaciones.
* **Controles A.1.3.3 y A.1.3.4 (Determinar y proporcionar información a los titulares):** Obligación de suministrar al titular información comprensible, transparente y concisa sobre: identidad y contacto del responsable, finalidades, destinatarios, transferencias nacionales e internacionales, plazos de conservación, y cómo ejercer los derechos ARCO-P. Se almacena el vínculo con la versión del aviso en `privacy_notice_version` de `demo.core_consent`.
* **Control A.1.3.5 (Mecanismo para modificar o revocar el consentimiento):** El principio rector exige **simetría técnica y procedimental (*as easy to withdraw as to give*)**: debe ser tan fácil revocar el consentimiento como lo fue otorgarlo. No se pueden imponer trámites presenciales gravosos si el consentimiento se capturó mediante un clic web. En GESTITEL se gestiona con las columnas `status = 'R'`, `revoked_at`, `revoked_reason` de `demo.core_consent` y el historial en `demo.core_consenthistory`.
* **Control A.1.3.6 (Mecanismo para oponerse al tratamiento):** Vía accesible para que el titular manifieste su negativa a tratamientos accesorios o no obligatorios.
* **Control A.1.3.7 (Acceso, rectificación y/o supresión):** Procedimientos operativos de atención de solicitudes ARCO dentro de los plazos legales.
* **Control A.1.3.8 (Obligación de informar a terceros):** Si el titular revoca su consentimiento o rectifica sus datos, el responsable tiene la obligación imperativa de notificar formalmente a todos los terceros cesionarios a quienes comunicó dichos datos para que repliquen la acción.
* **Control A.1.3.11 (Toma de decisiones automatizada y perfilado):** Si existen resoluciones basadas únicamente en algoritmos que generen efectos jurídicos en los titulares (p. ej. denegación de comedor por algoritmo de scoring), se debe garantizar el derecho a intervención humana, a expresar su punto de vista y a impugnar la decisión.

#### 2.2.3 Grupo de Controles A.1.5: Compartición, Transferencia y Divulgación

* **Controles A.1.5.2 y A.1.5.3 (Bases y países de transferencias entre jurisdicciones):** Se debe identificar y fundamentar la base legal específica para cualquier flujo transfronterizo (cláusulas contractuales tipo, consentimiento explícito, decisión de adecuación) e individualizar los países y organizaciones receptoras. En GESTITEL se modela en `demo.core_personaldataoperation` mediante `is_cross_border` y `destination_country`.
* **Controles A.1.5.4 y A.1.5.5 (Registros de transferencias y divulgaciones a terceros):** Bitácora rigurosa y fechada que identifique qué datos fueron divulgados, a qué entidad receptora, con qué base legal y en qué fecha exacta (`demo.core_personaldataoperation`).

---

### 2.3 Articulación con la Legislación Peruana: Ley N° 29733 y D.S. 003-2013-JUS

Para que el modelo de datos sea jurídicamente válido en el entorno de la UNSA, debe satisfacer las exigencias de la **Autoridad Nacional de Protección de Datos Personales (ANPDP - MINJUS)**:

1. **Requisitos Concurrentes del Consentimiento (Art. 12 Ley 29733):**
   - **Libre:** Sin coacción, presiones o condicionamiento ilegítimo de la prestación del servicio formativo principal.
   - **Previo:** Obtenido antes del inicio de cualquier actividad de recolección o procesamiento.
   - **Expreso:** Manifestación de voluntad inequívoca. Se prohíbe terminantemente el consentimiento tácito, la aceptación por navegación pasiva o las casillas premarcadas (*pre-ticked checkboxes*).
   - **Informado:** El titular conoce previamente la información requerida por el Art. 18 de la Ley.
   - **Específico / Granular:** No se admiten consentimientos globales (*bundled consent*) que aten finalidades indispensables con accesorias.
2. **Consentimiento Escrito / Reforzado para Datos Sensibles (Art. 13 Ley 29733):** Tratándose de datos sensibles (datos biométricos como huellas dactilares para comedores, datos médicos/nutricionales, información socioeconómica de vulnerabilidad), la ley peruana exige que el consentimiento conste **por escrito**, admitiéndose firmas electrónicas o digitales con respaldo probatorio verificable (hash SHA-256 y firma digital certificada).
3. **Carga de la Prueba (*Accountability*):** Conforme al Art. 12 del Reglamento (D.S. 003-2013-JUS), **la carga de probar la existencia y validez del consentimiento recae siempre sobre el titular del banco de datos personales (UNSA)**. Un valor booleano aislado en una tabla transaccional es legalmente nulo; es indispensable aportar el archivo, la URL, la IP, el hash criptográfico y la marca temporal certificada.

---

## 3. ARQUITECTURA Y MODELO DE DATOS RELACIONAL PIMS (GESTITEL)

La plataforma GESTITEL está implementada sobre **PostgreSQL 15+** mediante un patrón de diseño multi-inquilino (*multi-tenant*) basado en esquemas aislados. El esquema `demo` aloja la totalidad de tablas de gobernanza de la privacidad para la entidad.

### 3.1 Filosofía de Diseño del Modelo de Privacidad

1. **Inmutabilidad de la Evidencia y Registro de Hechos:** Tablas como `demo.core_personaldataoperation` y `demo.core_consenthistory` representan bitácoras forenses de hechos acontecidos. Su diseño bloquea a nivel de modelo las operaciones `UPDATE` y `DELETE`. Los errores operacionales no se corrigen sobrescribiendo el registro, sino emitiendo una nueva fila de anulación autorreferencial (`annuls_id`).
2. **Borrado Lógico y Auditoría Integral:** Las tablas principales heredan de un modelo abstracto base de auditoría (`AuditModel`), implementando `created_at`, `updated_at`, `is_deleted`, `deleted_at` y llaves foráneas protegidas hacia los usuarios operadores (`auth_user`).
3. **Integridad Criptográfica de Evidencias:** Para blindar la trazabilidad ante peritajes judiciales o auditorías de la ANPDP, la tabla `demo.core_consent` almacena el resumen criptográfico `evidence_hash` (formato hexadecimal de 64 caracteres generado mediante SHA-256) del documento probatorio subido (`evidence_file`), garantizando que la evidencia no ha sufrido manipulación interna o alteración posterior.

---

### 3.2 Diagrama Entidad-Relación Conceptual y Lógico (Mermaid ERD)

El siguiente diagrama modela las seis tablas focales analizadas en la base de datos, así como sus entidades puente y satélites vinculadas en GESTITEL:

```mermaid
erDiagram
    auth_user ||--o{ core_consent : "crea / actualiza / revoca"
    auth_user ||--o{ core_consenthistory : "ejecuta evento"
    auth_user ||--o{ core_process : "administra"
    auth_user ||--o{ core_personaldataoperation : "registra hecho"
    auth_user ||--o{ core_document : "elabora / aprueba"

    core_process ||--o{ core_asset : "contiene activos de soporte"
    core_asset ||--o| core_personaldataimpactassessment : "evaluado en EIPD"
    core_personaldataimpactassessment ||--o{ core_personaldataoperation : "registra hechos sobre datos"
    core_personaldataoperation ||--o| core_personaldataoperation : "anula operacion previa (annuls_id)"

    core_consent ||--|{ core_consenthistory : "mantiene trazabilidad de cambios (CASCADE)"
    
    core_document ||--o{ core_documentversion : "controla historial de archivos"
    core_document }o--o{ core_document : "relaciona documentos puente"
    core_document }o--o{ core_gaprequirement : "evidencia requisitos PIMS"

    core_annexacontrol ||--o{ core_gapannexaassessment : "evaluado en brecha SoA"
    core_annexacontrol ||--o{ core_riskcontrol_annex_a_controls : "respalda controles de riesgo"
    core_annexacontrol ||--o{ core_risktreatment : "tratamiento de riesgos"

    core_consent {
        bigint id PK
        varchar consent_code UK
        varchar data_subject_id
        varchar data_subject_name
        varchar email
        varchar phone
        text purpose
        varchar purpose_category
        varchar legal_basis
        varchar privacy_notice_version
        varchar capture_method
        timestamptz granted_at
        timestamptz expires_at
        varchar evidence_type
        varchar evidence_file
        varchar evidence_hash
        inet ip_address
        varchar status
        timestamptz revoked_at
        text revoked_reason
    }

    core_consenthistory {
        bigint id PK
        bigint consent_id FK
        varchar status
        timestamptz changed_at
        varchar actor
        text reason
        varchar capture_method
        text note
    }

    core_process {
        bigint id PK
        varchar code UK
        varchar name
        varchar type
        varchar area
        varchar responsible
        text objective
        varchar status
    }

    core_personaldataoperation {
        bigint id PK
        bigint assessment_id FK
        varchar operation_type
        timestamptz occurred_at
        text description
        varchar recipient
        text purpose
        varchar legal_basis
        varchar responsible
        boolean is_cross_border
        varchar destination_country
        jsonb data_categories_involved
        bigint annuls_id FK
        text annulment_reason
    }

    core_document {
        bigint id PK
        varchar code UK
        numeric current_version
        varchar name
        varchar category
        varchar status
        varchar responsible
        timestamptz approved_at
    }

    core_annexacontrol {
        bigint id PK
        varchar code UK
        varchar name
        varchar group_code
        varchar group_name
        varchar applicable_role
        integer sort_order
        varchar source_standard
        text description
        jsonb equivalent_controls
        boolean law_29733_applies
        jsonb law_29733_articles
    }
```

---

### 3.3 Diagrama de Secuencia: Ciclo de Vida del Consentimiento y Registro Probatorio

Este flujo detalla la secuencia operativa desde la captura del consentimiento, la verificación del hash, el almacenamiento en la base de datos, hasta la solicitud de revocación y la notificación a terceros obligada por el control A.1.3.8:

```mermaid
sequenceDiagram
    autonumber
    actor Titular as Titular de Datos (Estudiante / Docente)
    participant Portal as Portal Institucional UNSA / Web
    participant API as Backend GESTITEL (Django API)
    participant DB as PostgreSQL (Esquema demo)
    participant FileStorage as Almacenamiento Seguro (S3/Media)
    participant Tercero as Terceros Cesionarios / Encargados

    Note over Titular,Portal: 1. FASE DE CAPTURA Y OTORGAMIENTO (A.1.2.4, A.1.2.5)
    Portal->>Titular: Presenta Aviso de Privacidad (v2.0) y Finalidad Específica
    Titular->>Portal: Acción Afirmativa: Checkbox voluntario + Firma/Token Digital
    Portal->>Portal: Genera Evidencia PDF y calcula SHA-256 Hash
    Portal->>API: POST /api/consents/ (Datos, IP, Token, Hash, Archivo)
    API->>FileStorage: Almacena archivo PDF bajo ruta protegida
    API->>DB: INSERT INTO demo.core_consent (consent_code, status='A', evidence_hash, ip_address, granted_at...)
    API->>DB: INSERT INTO demo.core_consenthistory (consent_id, status='O', actor='Titular Web', capture_method='W')
    DB-->>API: Confirmación de persistencia íntegra
    API-->>Portal: 201 Created (Código de Consentimiento C-2026-UNSA-xxx)
    Portal-->>Titular: Constancia descargable con sello de tiempo y hash

    Note over Titular,Tercero: 2. FASE DE REVOCACIÓN Y SIMETRÍA PROCEDIMENTAL (A.1.3.5, A.1.3.8)
    Titular->>Portal: Solicita Revocación en 1 clic (Portal ARCO-P / Privacidad)
    Portal->>API: POST /api/consents/{id}/revoke/ (reason='Oposición a cesión externa')
    API->>DB: UPDATE demo.core_consent SET status='R', revoked_at=NOW(), revoked_reason=... WHERE id=X
    API->>DB: INSERT INTO demo.core_consenthistory (consent_id, status='R', reason=..., actor='Titular Web')
    DB-->>API: Transacción completada
    API->>Tercero: Webhook / Notificación Obligatoria de Revocación (A.1.3.8 / Art. 20 D.S. 003)
    Tercero-->>API: ACK: Datos cesados / bloqueados en su sistema
    API-->>Portal: Confirmación de revocación inmediata
    Portal-->>Titular: Comprobante formal de revocación registrado
```

---

### 3.4 Árbol de Decisión para la Determinación de la Base Legal en Procesos UNSA

Para prevenir la imposición arbitraria de consentimientos espurios o el tratamiento ilícito sin habilitación normativa, los auditores deben contrastar las operaciones mediante el siguiente árbol lógico:

```mermaid
flowchart TD
    Inicio([Inicio: Evaluación de Nuevo Tratamiento de Datos en UNSA]) --> Q1{¿El tratamiento es expresamente exigido por la Ley Universitaria 30220 o mandato legal formal?}
    
    Q1 -- SÍ --> BL_LEGAL[Base Legal: Obligación Legal - Control A.1.2.3 / Ley 29733 Art. 14.1<br>NO se exige consentimiento para la función pública básica]
    BL_LEGAL --> ROPA1[Registrar en demo.core_process con base legal 'Obligación Legal'<br>Publicar Aviso Informativo A.1.3.4]
    
    Q1 -- NO --> Q2{¿Es estrictamente indispensable para formalizar o ejecutar la relación laboral o contractual?}
    
    Q2 -- SÍ --> BL_CONTRACT[Base Legal: Ejecución Contractual - Control A.1.2.3 / Ley 29733 Art. 14.5<br>NO se exige consentimiento separado para ejecutar el contrato de trabajo/docente]
    BL_CONTRACT --> ROPA2[Registrar en demo.core_process y demo.core_document con directivas de RRHH]
    
    Q2 -- NO --> Q3{¿Involucra Categorías Sensibles de Datos personales?<br>Biometría de huella, salud, socioeconómicos, etnia}
    
    Q3 -- SÍ --> CONS_EXPL[Base Legal: Consentimiento Explícito y Escrito Reforzado<br>ISO 27701 A.1.2.4, A.1.2.5 / Ley 29733 Art. 13<br>EIPD Obligatoria en demo.core_personaldataimpactassessment]
    CONS_EXPL --> GEST_CONS1[Registrar en demo.core_consent con Hash SHA-256 y capture_method digital/escrito]
    
    Q3 -- NO --> Q4{¿Finalidad accesoria, voluntaria, difusión o cesión a terceros?<br>Bolsa de trabajo, alertas comerciales, pasantías privadas}
    
    Q4 -- SÍ --> CONS_LIBRE[Base Legal: Consentimiento Libre, Específico e Informado<br>ISO 27701 A.1.2.4, A.1.2.5 / Ley 29733 Art. 12<br>Casilla desmarcada por defecto, opt-in voluntario]
    CONS_LIBRE --> GEST_CONS2[Registrar en demo.core_consent y demo.core_personaldataoperation]
    
    Q4 -- NO --> RECHAZO[Tratamiento No Conforme / Prohibido<br>Riesgo Crítico de Vulneración a la Privacidad]
```

---

## 4. DICCIONARIO TÉCNICO Y ESPECIFICACIÓN DETALLADA DE LAS TABLAS DEL MODELO

A partir de la ingeniería inversa aplicada al script DDL `gestitel_base_de_datos.sql` y el contraste con el Anexo 02 (Diccionario de Datos oficial de GESTITEL), a continuación se presenta la ficha técnica exhaustiva de cada tabla objetivo:

### 4.1 Tabla: `demo.core_consent` (31 Columnas)
* **Descripción Funcional:** Almacena el repositorio maestro probatorio de los consentimientos otorgados por los titulares de datos personales (estudiantes, docentes, egresados, postulantes). Constituye el elemento probatorio primario para el cumplimiento de los controles **A.1.2.4**, **A.1.2.5**, **A.1.3.4** y **A.1.3.5**.
* **Modelo Django:** `core.Consent` (Hereda de `AuditModel`, con soporte nativo de borrado lógico).
* **Restricciones Globales:** Llave primaria en `id` (`bigint`), restricción de unicidad estricta en `consent_code`.
* **Estrategia de Indexación:** Índices de árbol B en `status`, `expires_at`, `granted_at`, `created_by_id`, `updated_by_id`, `revoked_by_id` e índice de patrones textuales `varchar_pattern_ops` sobre `consent_code`.

| Columna | Tipo de Dato SQL | Nulo | Restricción / Llave | Significado Técnico y Reglas de Negocio |
|---|---|---|---|---|
| `id` | `bigint` | No | PK (`core_consent_pkey`) | Identificador numérico secuencial auto-incremental. |
| `created_at` | `timestamptz` | No | — | Marca temporal fija de creación del registro en el sistema (UTC-5 / ISO 8601). |
| `updated_at` | `timestamptz` | No | — | Marca temporal de la última actualización del registro. Se actualiza automáticamente. |
| `is_deleted` | `boolean` | No | Default `false` | Indicador booleano de borrado lógico (*soft delete*). Oculta la fila en consultas de la aplicación. |
| `deleted_at` | `timestamptz` | Sí | — | Fecha y hora en que se ejecutó el borrado lógico. |
| `consent_code` | `varchar(20)` | No | UNIQUE (`consent_code_key`) | Código de negocio unívoco generado automáticamente por el sistema (ej. `CONS-2026-UNSA-001`, `C-001`). |
| `data_subject_id` | `varchar(20)` | No | — | Documento identificador del titular (DNI, Carné de Extranjería, Carné Universitario). Dato personal identificativo. |
| `data_subject_name` | `varchar(150)` | No | — | Nombre y apellidos completos del titular de los datos personales. |
| `email` | `varchar(254)` | Sí | — | Correo electrónico de notificación y contacto del titular (ej. cuenta institucional `@unsa.edu.pe`). |
| `phone` | `varchar(20)` | Sí | — | Teléfono móvil o fijo del titular. |
| `purpose` | `text` | No | — | Descripción textual completa, explícita y delimitada de la finalidad para la cual se recabó el consentimiento. |
| `purpose_category` | `varchar(100)` | Sí | — | Categoría taxonómica de la finalidad (ej. *Bienestar Universitario*, *Bolsa de Trabajo*, *Investigación*). |
| `legal_basis` | `varchar(100)` | Sí | — | Fundamento jurídico formal registrado (ej. *Consentimiento Libre e Informado*, *Consentimiento Explícito Reforzado*). |
| `privacy_notice_version` | `varchar(20)` | Sí | — | Identificador de versión exacta del aviso de privacidad exhibido al usuario (ej. `POL-UNSA-BIEN-v2.0`). |
| `capture_method` | `varchar(1)` | No | ENUM | Mecanismo de captura. **Valores:** `W` = Web/Portal, `D` = Digital/App Móvil, `P` = Físico/Manuscrito. En frontend simplificado: `1` = Digital/Web, `2` = Físico digitalizado. |
| `granted_at` | `timestamptz` | No | — | Fecha y hora exacta en que el titular expresó afirmativamente su voluntad. |
| `expires_at` | `timestamptz` | Sí | — | Fecha de caducidad temporal del consentimiento. Permite el control del ciclo de vida y retención. |
| `evidence_type` | `varchar(1)` | Sí | ENUM | Naturaleza de la evidencia probatoria. **Valores:** `A` = Archivo adjunto (PDF firmado), `U` = URL/Enlace externo, `O` = Otro. En mocks: `1` = Hash SHA-256, `2` = Acta física escaneada. |
| `evidence_file` | `varchar(100)` | Sí | — | Ruta interna al archivo almacenado de forma protegida en el servidor. Nunca se sirve vía URLs públicas. |
| `evidence_file_name` | `varchar(255)` | Sí | — | Nombre original del archivo de evidencia cargado en la plataforma. |
| `evidence_hash` | `varchar(64)` | Sí | — | **Hash SHA-256** del contenido del archivo probatorio. Garantiza la inalterabilidad forense del documento. |
| `ip_address` | `inet` | Sí | — | Dirección IP de red (IPv4 o IPv6) desde la cual se transmitió la aceptación electrónica. |
| `evidence_url` | `varchar(500)` | Sí | — | Localizador de recurso externo donde reside el expediente probatorio si no fue subido como archivo. |
| `observations` | `text` | Sí | — | Glosa de texto libre para anotaciones de campo o incidencias registradas por el operador. |
| `status` | `varchar(1)` | No | ENUM | Estado de vigencia del consentimiento. **Valores:** `A` u `O` = Activo / Otorgado, `R` = Revocado, `E` = Expirado (estado calculado o registrado). |
| `revoked_at` | `timestamptz` | Sí | — | Fecha y hora formal en que se procesó la revocación del consentimiento. |
| `revoked_reason` | `text` | Sí | — | Motivo obligatorio manifestado por el titular o registrado por el oficial de privacidad al revocar. |
| `created_by_id` | `integer` | No | FK -> `auth_user(id)` | Usuario autenticado que ingresó el registro en GESTITEL (Regla referencial: `PROTECT`). |
| `deleted_by_id` | `integer` | Sí | FK -> `auth_user(id)` | Usuario autenticado que ejecutó el borrado lógico del registro (`PROTECT`). |
| `revoked_by_id` | `integer` | Sí | FK -> `auth_user(id)` | Usuario que registró o validó la revocación formal (`SET_NULL`). |
| `updated_by_id` | `integer` | Sí | FK -> `auth_user(id)` | Último usuario que modificó atributos no críticos de la ficha (`PROTECT`). |

---

### 4.2 Tabla: `demo.core_consenthistory` (9 Columnas)
* **Descripción Funcional:** Tabla histórica inmutable que conforma la bitácora cronológica de cada cambio de estado, concesión o revocación que sufre un consentimiento. Respalda la exigencia de trazabilidad forense de **A.1.2.5** y el ejercicio del derecho de revocación **A.1.3.5**.
* **Modelo Django:** `core.ConsentHistory` (Tabla de auditoría pura, inmutable. El método `save()` bloquea modificaciones y `delete()` rechaza borrados).
* **Regla de Integridad Referencial:** Llave foránea hacia `demo.core_consent` con acción `ON DELETE CASCADE`.

| Columna | Tipo de Dato SQL | Nulo | Restricción / Llave | Significado Técnico y Reglas de Negocio |
|---|---|---|---|---|
| `id` | `bigint` | No | PK (`core_consenthistory_pkey`) | Identificador auto-incremental de la entrada de auditoría. |
| `consent_id` | `bigint` | No | FK -> `core_consent(id)` | Identificador del consentimiento auditado. Vínculo formal con la cabecera. |
| `status` | `varchar(1)` | No | ENUM | Estado adoptado en el evento histórico: `O` / `A` = Otorgado/Activo, `R` = Revocado. |
| `changed_at` | `timestamptz` | No | — | Marca temporal exacta en que acaeció el suceso de cambio. |
| `actor` | `varchar(150)` | Sí | — | Denominación o nombre del actor que desencadenó el cambio (persiste aunque se elimine la cuenta del operador). |
| `reason` | `text` | Sí | — | Justificación o causa que motivó la alteración del estado de consentimiento. |
| `capture_method` | `varchar(1)` | Sí | ENUM | Medio o canal empleado durante el evento de modificación (`W`, `D`, `P`). |
| `note` | `text` | Sí | — | Comentarios técnicos complementarios registrados por el sistema o auditor. |
| `changed_by_id` | `integer` | Sí | FK -> `auth_user(id)` | Usuario de sistema asociado a la transacción (Regla referencial: `SET_NULL`). |

---

### 4.3 Tabla: `demo.core_process` (15 Columnas)
* **Descripción Funcional:** Mapea el catálogo institucional de procesos misionales, estratégicos y de soporte del PIMS de la UNSA, articulando las bases legales, áreas propietarias y finalidades. Respalda las Cláusulas **4.4**, **8.1** y el control **A.1.2.2**.
* **Modelo Django:** `core.Process` (Hereda de `AuditModel`, borrado lógico).
* **Restricción Unívoca:** Restricción de unicidad estricta sobre la columna `code`.

| Columna | Tipo de Dato SQL | Nulo | Restricción / Llave | Significado Técnico y Reglas de Negocio |
|---|---|---|---|---|
| `id` | `bigint` | No | PK (`core_process_pkey`) | Identificador autonumérico del proceso. |
| `created_at` | `timestamptz` | No | — | Fecha y hora de creación de la ficha del proceso en la plataforma. |
| `updated_at` | `timestamptz` | No | — | Fecha y hora de la última modificación en la definición del proceso. |
| `is_deleted` | `boolean` | No | Default `false` | Bandera de borrado lógico institucional. |
| `deleted_at` | `timestamptz` | Sí | — | Fecha y hora del retiro o baja del proceso. |
| `code` | `varchar(45)` | No | UNIQUE (`core_process_code_key`) | Código institucional único del proceso (ej. `PROC-UNSA-01`, `PR-01-MAT`). |
| `name` | `varchar(100)` | No | — | Nombre formal del proceso (ej. *Matrícula y Registro Académico de Pregrado*). |
| `type` | `varchar(1)` | No | ENUM | Clasificación según la cadena de valor: `E` = Estratégico, `O` = Operativo / Misional, `S` = Soporte / Apoyo. |
| `area` | `varchar(100)` | No | — | Unidad orgánica o dirección universitaria responsable (ej. *Dirección de Asuntos Académicos*, *Bienestar Universitario*). |
| `responsible` | `varchar(100)` | No | — | Cargo o funcionario que ejerce como dueño del proceso (*Process Owner*). |
| `objective` | `text` | No | — | Declaración del propósito del proceso y delimitación de su alcance institucional. |
| `status` | `varchar(1)` | No | ENUM | Estado operacional del proceso en el PIMS: `A` = Activo, `I` = Inactivo / En revisión. |
| `created_by_id` | `integer` | No | FK -> `auth_user(id)` | Usuario creador del proceso (`PROTECT`). |
| `deleted_by_id` | `integer` | Sí | FK -> `auth_user(id)` | Usuario que ejecutó la baja del proceso (`PROTECT`). |
| `updated_by_id` | `integer` | Sí | FK -> `auth_user(id)` | Usuario que realizó la última actualización (`PROTECT`). |

---

### 4.4 Tabla: `demo.core_personaldataoperation` (16 Columnas)
* **Descripción Funcional:** Implementa el Registro de Actividades de Tratamiento (ROPA) y bitácora de hechos sobre datos personales dentro del marco de una Evaluación de Impacto en la Privacidad (EIPD). Controla accesos masivos, cesiones a terceros y transferencias internacionales (**A.1.2.9**, **A.1.5.2**, **A.1.5.4**, **A.1.5.5**).
* **Modelo Django:** `core.PersonalDataOperation` (Registro inmutable; corrección mediante patrón de anulación compensatoria).
* **Índices de Rendimiento:** Índice compuesto optimizado `(assessment_id, occurred_at DESC)` para reconstrucción cronológica instantánea de la bitácora de hechos.

| Columna | Tipo de Dato SQL | Nulo | Restricción / Llave | Significado Técnico y Reglas de Negocio |
|---|---|---|---|---|
| `id` | `bigint` | No | PK (`core_personaldataoperation_pkey`) | Identificador auto-incremental de la operación sobre datos. |
| `assessment_id` | `bigint` | No | FK -> `core_personaldataimpactassessment(id)` | EIPD a la que se asocia la operación (vía el activo de datos personales evaluado). |
| `operation_type` | `varchar(50)` | No | Catálogo Configurable | Tipo de operación registrado. Código validado contra Catálogo 10 (`PERSONAL_DATA_OPERATION_TYPE`). |
| `occurred_at` | `timestamptz` | No | — | **Fecha y hora real en que aconteció el hecho** físico o electrónico (distinta a `created_at`). |
| `description` | `text` | No | — | Detalle pormenorizado de las circunstancias y alcance de la operación. |
| `recipient` | `varchar(200)` | No | — | Persona natural, entidad, contratista u organismo receptor de la información. |
| `purpose` | `text` | No | — | Finalidad específica y justificada que motivó la ejecución del hecho de tratamiento. |
| `legal_basis` | `varchar(200)` | No | — | Fundamento legal que amparó la operación en dicho momento exacto. |
| `responsible` | `varchar(150)` | No | — | Funcionario o rol operativo que autorizó o ejecutó materialmente la operación. |
| `is_cross_border` | `boolean` | No | — | **Indicador de flujo transfronterizo de datos**. Si es `true`, activa los controles A.1.5.2 y A.1.5.3. |
| `destination_country` | `varchar(100)` | No | — | País soberano de destino de la transferencia internacional (ej. `Estados Unidos`, `Países Bajos`). |
| `data_categories_involved`| `jsonb` | No | Estructura JSON | Matriz estructurada de categorías de datos comprometidos (ej. `["Identificatorios", "Biométricos", "Socioeconómicos"]`). |
| `annulment_reason` | `text` | No | — | Justificación mandatoria de anulación si esta fila anula a otra anterior. Vacía si es hecho original. |
| `annuls_id` | `bigint` | Sí | FK -> `core_personaldataoperation(id)` | **Autorreferencia inmutable**: apunta al ID del registro erróneo que queda anulado administrativamente. |
| `created_by_id` | `integer` | Sí | FK -> `auth_user(id)` | Operador que transcribió la operación al sistema (`SET_NULL`). |
| `created_at` | `timestamptz` | No | — | Marca temporal exacta de persistencia en la base de datos. |

---

### 4.5 Tabla: `demo.core_document` (16 Columnas)
* **Descripción Funcional:** Gestión documental formal del SGSI/PIMS (Políticas, Procedimientos, Cláusulas y Avisos de Privacidad). Respalda los requisitos de información documentada de las **Cláusulas 5.2, 7.5.1, 7.5.2 y 7.5.3**.
* **Modelo Django:** `core.Document` (Hereda de `AuditModel`, borrado lógico).
* **Relaciones Many-to-Many:** `demo.core_document_gap_requirements` (vincula documentos con requisitos de norma) y `demo.core_document_related_documents` (red de políticas conexas).

| Columna | Tipo de Dato SQL | Nulo | Restricción / Llave | Significado Técnico y Reglas de Negocio |
|---|---|---|---|---|
| `id` | `bigint` | No | PK (`core_document_pkey`) | Identificador autonumérico del documento. |
| `created_at` | `timestamptz` | No | — | Fecha y hora de alta del registro documental. |
| `updated_at` | `timestamptz` | No | — | Fecha y hora de modificación de metadatos del documento. |
| `is_deleted` | `boolean` | No | Default `false` | Bandera de borrado lógico del documento. |
| `deleted_at` | `timestamptz` | Sí | — | Fecha y hora de la eliminación lógica. |
| `code` | `varchar(45)` | No | UNIQUE (`core_document_code_key`) | Código alfanumérico normativo único (ej. `POL-PRIV-UNSA-01`, `PR-ARCO-02`). |
| `current_version` | `numeric(5,2)` | No | CONSTRAINT `not_null` | Versión formal vigente (ej. `1.00`, `2.10`). Se sincroniza automáticamente con `core_documentversion`. |
| `name` | `varchar(100)` | No | — | Título formal del documento (ej. *Política de Privacidad y Protección de Datos Personales*). |
| `category` | `varchar(50)` | No | Catálogo Configurable | Tipo documental validado contra Catálogo 1 (`DOCUMENT_CATEGORY`). |
| `status` | `varchar(1)` | No | ENUM | Ciclo de vida documental: `B` = Borrador, `R` = En revisión, `V` = Vigente, `O` = Obsoleto. |
| `responsible` | `varchar(100)` | No | — | Rol o área custodia del contenido técnico (ej. *Oficial de Privacidad*, *Dirección de TI*). |
| `approved_at` | `timestamptz` | Sí | — | Marca temporal en la que la Alta Dirección o Comité aprobó la versión vigente. |
| `approved_by_id` | `integer` | Sí | FK -> `auth_user(id)` | Usuario de Alta Dirección con permiso `approve_document` que rubricó la aprobación (`PROTECT`). |
| `created_by_id` | `integer` | No | FK -> `auth_user(id)` | Usuario creador del documento (`PROTECT`). |
| `deleted_by_id` | `integer` | Sí | FK -> `auth_user(id)` | Usuario que dio de baja el documento (`PROTECT`). |
| `updated_by_id` | `integer` | Sí | FK -> `auth_user(id)` | Usuario que modificó los metadatos (`PROTECT`). |

---

### 4.6 Tabla: `demo.core_annexacontrol` (14 Columnas)
* **Descripción Funcional:** Repositorio maestro normativo de controles del Anexo A de **ISO/IEC 27001:2022** (93 controles) y de **ISO/IEC 27701:2025** (49 controles para Controllers y Processors). Vincula los controles internacionales con la normativa peruana (Ley 29733).
* **Modelo Django:** `core.AnnexAControl` (Tabla maestra del sistema; no sujeta a borrado por usuarios comunes).

| Columna | Tipo de Dato SQL | Nulo | Restricción / Llave | Significado Técnico y Reglas de Negocio |
|---|---|---|---|---|
| `id` | `bigint` | No | PK (`core_annexacontrol_pkey`) | Identificador único del control. |
| `code` | `varchar(20)` | No | UNIQUE (`core_annexacontrol_code_key`) | Código oficial del control (ej. `A.5.1`, `A.1.2.2`, `A.1.2.5`, `A.1.3.5`). |
| `name` | `varchar(255)` | No | — | Título normativo en español del control. |
| `position` | `integer` | No | — | Posición ordinal secuencial dentro de su cláusula/grupo. |
| `group_code` | `varchar(10)` | No | — | Código del grupo o cláusula (ej. `A.5`, `A.1.2`, `A.1.3`, `A.2.2`). |
| `group_name` | `varchar(150)` | No | — | Denominación del grupo (ej. *Condiciones para la recolección y el tratamiento*). |
| `applicable_role` | `varchar(1)` | No | ENUM | Rol al que se impone el control: `C` = Controller (Responsable), `P` = Processor (Encargado), `A` = All (Ambos roles / Seguridad general). |
| `sort_order` | `integer` | No | — | Orden numérico para renderizado visual en la Matriz de Brecha y SoA. |
| `source_standard` | `varchar(20)` | No | ENUM | Norma de origen: `ISO27001_2022` o `ISO27701_2025`. |
| `description` | `text` | No | — | Enunciado formal y objetivos de control traducidos y adaptados. |
| `equivalent_controls`| `jsonb` | No | Estructura JSON | Mapeo de equivalencia cruzada hacia otras normas (ej. equivalencias con ISO 27001 o RGPD). |
| `law_29733_applies` | `boolean` | Sí | — | Indica si el control tiene correspondencia directa con la Ley N° 29733 de Perú. |
| `law_29733_articles`| `jsonb` | No | Array JSON | Artículos pertinentes de la ley peruana vinculados (ej. `["Art. 12", "Art. 13"]`). |
| `law_29733_explanation`| `text` | No | — | Exégesis técnico-legal que fundamenta la exigibilidad jurídica del control en Perú. |

---

### 4.7 Catálogos del Sistema Vinculados y Semántica de ENUMs

En el motor GESTITEL, las variables cualitativas no son cadenas abiertas, sino que están gobernadas por dos esquemas: **catálogos administrables** (`demo.core_systemcatalog` y `demo.core_systemcatalogitem`) y **opciones codificadas a nivel de modelo de datos**:

#### Catálogo 1: `DOCUMENT_CATEGORY` (Categorías de Documentación SGSI/PIMS)
* `PO` — **Política:** Lineamientos estratégicos y directrices mandatorias de alto nivel emitidas por el Rectorado.
* `PR` — **Procedimiento:** Flujo secuencial y metodológico de pasos operativos para ejecutar un proceso o derecho.
* `IN` — **Instructivo:** Guía técnica detallada paso a paso para la configuración o manejo de una herramienta.
* `FO` — **Formato:** Plantilla estandarizada en blanco destinada a recolectar datos o solicitudes.
* `RE` — **Registro:** Evidencia diligenciada que acredita la ejecución de un procedimiento (auditable).

#### Catálogo 10: `PERSONAL_DATA_OPERATION_TYPE` (Operaciones sobre Datos Personales)
* `ACCESS` — **Acceso / Consulta:** Visualización o lectura de registros sin modificación estructural.
* `DOWNLOAD` — **Descarga / Extracción:** Exportación de lotes de datos fuera del entorno de producción.
* `EDIT` — **Edición / Modificación:** Alteración de atributos o actualización de información personal.
* `SHARE_INTERNAL` — **Compartición Interna:** Comunicación de datos entre dependencias de la UNSA.
* `SHARE_THIRD_PARTY` — **Cesión a Terceros:** Suministro de datos personales a entidades externas (bancos, empresas).
* `INTL_TRANSFER` — **Transferencia Internacional:** Flujo transfronterizo de datos fuera del territorio de la República del Perú.
* `DELETION` — **Eliminación / Depuración:** Supresión, purga o disociación definitiva de registros.
* `OTHER` — **Otro:** Hechos operativos excepcionales no categorizados.

#### Matriz de ENUMs Codificados en el Modelo Físico

| Entidad / Tabla | Campo | Código Físico | Valor Semántico / Regla de Negocio | Justificación Técnico-Auditable |
|---|---|---|---|---|
| `core_consent` | `capture_method` | `W` (o `1`) | **Web / Portal Institucional** | Captura mediante checkbox desmarcado y autenticación en portal web. |
| `core_consent` | `capture_method` | `D` | **Digital / API / App Móvil** | Captura desatendida mediante servicios web o aplicaciones nativas. |
| `core_consent` | `capture_method` | `P` (o `2`) | **Físico / Manuscrito** | Formulario en papel escaneado y firmado de puño y letra en mesa de partes. |
| `core_consent` | `status` | `A` (u `O`) | **Activo / Otorgado** | Consentimiento plenamente vigente; habilita legalmente el tratamiento. |
| `core_consent` | `status` | `R` | **Revocado** | El titular retiró el consentimiento. Obliga a suspender el tratamiento inmediatamente. |
| `core_consent` | `status` | `E` | **Expirado** | Vencido por cumplimiento del plazo en `expires_at`. Cesa la base jurídica. |
| `core_consent` | `evidence_type` | `A` (o `1`) | **Archivo / Hash SHA-256** | Expediente documental PDF con integridad sellada criptográficamente. |
| `core_consent` | `evidence_type` | `U` | **URL Externa** | Dirección web verificable en repositorio o portal de terceros. |
| `core_consent` | `evidence_type` | `O` (o `2`) | **Otro / Acta Física** | Acta escaneada, manifestación verbal grabada o token de autenticación. |
| `core_process` | `type` | `E` | **Estratégico** | Procesos de dirección, gobernanza, políticas institucionales y mejora continua. |
| `core_process` | `type` | `O` | **Operativo / Misional** | Procesos clave de la cadena de valor universitaria (Enseñanza, Matrícula, Investigación). |
| `core_process` | `type` | `S` | **Soporte / Apoyo** | Procesos auxiliares de soporte (Bienestar, TI, Mantenimiento, Recursos Humanos). |
| `core_process` | `status` | `A` | **Activo** | Proceso en ejecución regular dentro del alcance del PIMS. |
| `core_process` | `status` | `I` | **Inactivo** | Proceso discontinuado o en rediseño; datos en custodia histórica. |
| `core_document` | `status` | `B` | **Borrador** | Documento en fase de redacción técnica preliminar. No auditable como evidencia. |
| `core_document` | `status` | `R` | **En Revisión** | Documento sometido a evaluación por el Oficial de Privacidad o Comité. |
| `core_document` | `status` | `V` | **Vigente** | Aprobado formalmente por la Alta Dirección (`approved_at IS NOT NULL`). |
| `core_document` | `status` | `O` | **Obsoleto** | Reemplazado por una nueva versión aprobada o revocado formalmente. |
| `core_annexacontrol` | `applicable_role` | `C` | **PII Controller (Responsable)** | Controles aplicables a la UNSA cuando decide fines y medios (Tabla A.1). |
| `core_annexacontrol` | `applicable_role` | `P` | **PII Processor (Encargado)** | Controles aplicables cuando la UNSA trata datos por encargo de terceros (Tabla A.2). |
| `core_annexacontrol` | `applicable_role` | `A` | **All / Ambos Roles** | Controles de seguridad técnica transversal aplicables a toda entidad (Tabla A.3 / ISO 27001). |

---

## 5. MATRIZ DE APLICABILIDAD Y MAPEO A PROCESOS REALES DE LA UNSA

La implementación del PIMS en una institución universitaria pública de gran envergadura como la UNSA requiere una delimitación jurídica estricta de la base de licitud para no incurrir en dos vicios comunes:
1. **La "Consentitis" Ilegítima:** Exigir consentimiento al estudiante para la matrícula académica obligatoria desnaturaliza la base legal. Si la ley obliga a matricularse para otorgar el título oficial, la base es la **Obligación Legal** (Ley 30220), no el consentimiento. Condicionar la matrícula al consentimiento vicia la voluntad por desequilibrio de poder (el alumno no puede negarse si desea estudiar).
2. **El Tratamiento Clandestino de Datos Sensibles:** Tratar huellas dactilares o información médica familiar en bienestar universitario sin consentimiento escrito previo y sin EIPD constituye una infracción muy grave ante la ANPDP.

A continuación se detalla el análisis y mapeo para los cinco procesos seleccionados:

### 5.1 Matrícula y Registro Académico de Pregrado
* **Código del Proceso:** `PROC-UNSA-01` | **Tipo:** Operativo (`type = 'O'`).
* **Área Responsable:** Dirección Universitaria de Asuntos Académicos (DUAA).
* **Finalidad:** Inscripción en asignaturas semestrales, generación de actas oficiales de notas, cómputo de créditos, emisión de carnés universitarios y tramitación de grados académicos y títulos profesionales.
* **Base Legal Primaria:** **Obligación Legal Formal** (ISO 27701 Control A.1.2.3; Ley Universitaria N° 30220, Arts. 44 y 45; Estatuto de la UNSA; D.S. 003-2013-JUS Art. 14 inc. 1).
* **¿Requiere Consentimiento?:** **NO** para la gestión formativa y académica básica. La UNSA ejerce una atribución de derecho público. **SÍ**, de forma granular y opcional, únicamente si se pretenden finalidades accesorias (p. ej. envío de publicidad comercial de librerías privadas, eventos extracurriculares pagados o cesión de base de datos a bancos para apertura forzada de tarjetas de crédito).
* **Categorías de Datos Tratados:** Identificatorios (Nombres, DNI, dirección, fotografía, correo institucional), Académicos (historial de calificaciones, convalidaciones, actas, récord disciplinario), Socioeconómicos básicos (escala de pago o condición de gratuidad constitucional).
* **Controles Normativos Clave:**
  - `A.1.2.2` y `A.1.2.3`: Delimitar la base en la Ley Universitaria.
  - `A.1.3.4`: Aviso de Privacidad visible al inicio del formulario web de matrícula (SGA/SISUNSA).
  - `A.1.4.4` (*Accuracy & Quality*): Garantizar la exactitud e integridad inalterable de las actas de evaluación académica.
  - `A.1.4.8` (*Retention*): Conservación permanente justificada por la Ley del Sistema Nacional de Archivos y los reglamentos de SUNEDU.
* **Modelado en GESTITEL:**
  - `demo.core_process`: Registro con código `PROC-UNSA-01`, área DUAA, estado `A`.
  - `demo.core_asset`: Activo de datos "Base de Datos Transaccional SISUNSA" (`is_data_asset = true`).
  - `demo.core_document`: `POL-PRIV-MATRICULA-v2.0` en estado Vigente (`V`).

---

### 5.2 Comedor Universitario y Beneficios de Alimentación
* **Código del Proceso:** `PROC-UNSA-02` | **Tipo:** Soporte / Bienestar (`type = 'S'`).
* **Área Responsable:** Oficina Universitaria de Bienestar Universitario (OUBU).
* **Finalidad:** Convocatoria, calificación socioeconómica, focalización y asignación de raciones de desayuno, almuerzo y cena; control de asistencia y verificación de identidad en torniquetes de acceso mediante escaneo biométrico dactilar; seguimiento clínico, médico y nutricional de comensales.
* **Base Legal Primaria:** **Consentimiento Explícito, Previo y por Escrito** (ISO 27701 Controles A.1.2.4 y A.1.2.5; Ley N° 29733 Art. 13; D.S. 003-2013-JUS Art. 12).
* **¿Requiere Consentimiento?:** **SÍ, TOTALMENTE MANDATORIO Y REFORZADO**. El proceso involucra categorías especiales de datos sensibles: (a) datos biométricos (patrón dactilar) y (b) datos de salud y vulnerabilidad socioeconómica familiar (enfermedades preexistentes, alergias alimentarias severas, nivel de ingresos del hogar y condiciones de pobreza extrema).
* **Exigencias Operativas PIMS:**
  - Realización obligatoria de una **Evaluación de Impacto en la Privacidad (EIPD)** antes del despliegue del sistema biométrico (`Control A.1.2.6`).
  - Principio de Minimización (`Control A.1.4.2` y `A.1.4.5`): Está prohibido almacenar la imagen rasterizada cruda de la huella dactilar; el sistema debe generar y almacenar exclusivamente un vector matemático resumen (*template* o hash de minucias dactilares) no reversible.
  - Alternativa técnica de acceso no biométrica para estudiantes que ejerzan objeción de conciencia o presenten impedimento físico (tarjeta de proximidad RFID / carné con código QR dinámico).
* **Modelado en GESTITEL:**
  - `demo.core_consent`: Registro `CONS-2026-UNSA-001`, titular Valeria Sofía Quispe Mamani, `capture_method = 'W'`, `evidence_type = 'A'`, `evidence_hash = 'a4f8d2b9931ef893a7d413b0c476541f6e2978a3c8e5461bd89201f89345c091'`.
  - `demo.core_personaldataimpactassessment`: EIPD aprobada con justificación de necesidad y proporcionalidad (`prior_consultation_required = false`, `residual_risk_acceptable = true`).
  - `demo.core_consenthistory`: Bitácora que registra la aceptación explícita anual.

---

### 5.3 Biblioteca Central y Recursos Virtuales
* **Código del Proceso:** `PROC-UNSA-03` | **Tipo:** Soporte Académico (`type = 'S'`).
* **Área Responsable:** Dirección de Bibliotecas y Recursos para el Aprendizaje.
* **Finalidad:** Préstamo de material bibliográfico en sala y a domicilio; gestión de credenciales y autenticación federada en bases de datos de investigación científica (Scopus, ScienceDirect, IEEE Xplore, Web of Science, EBSCOhost); préstamo interbibliotecario nacional e internacional.
* **Base Legal Primaria:**
  - Para consulta física y préstamo interno: **Relación Jurídica / Estatutaria** derivada de la condición de estudiante/docente.
  - Para el aprovisionamiento de cuentas y transferencia de perfiles de lectura a repositorios transfronterizos privados: **Consentimiento Libre e Informado** y **Contratos con Encargados** (ISO 27701 Controles A.1.2.7, A.1.5.2 y A.1.5.3).
* **¿Requiere Consentimiento?:** **SÍ, CONDICIONAL**. Se requiere consentimiento específico si las plataformas de editoriales extranjeras solicitan datos adicionales, rastrean el comportamiento de investigación con fines de perfilamiento analítico comercial, o si los servidores de almacenamiento residen en jurisdicciones que no garantizan un nivel de protección adecuado según la ANPDP.
* **Controles Normativos Clave:**
  - `A.1.2.7`: Suscripción de acuerdos de tratamiento de datos (*Data Processing Agreements - DPA*) con las editoriales científicas internacionales (Elsevier, IEEE, Clarivate), delimitando que actúan como encargados.
  - `A.1.5.2` y `A.1.5.3`: Identificar y documentar el flujo transfronterizo de datos personales hacia Estados Unidos y la Unión Europea.
  - `A.1.3.5`: Mecanismo accesible para que el estudiante revoque en cualquier momento la compartición internacional de sus búsquedas académicas.
* **Modelado en GESTITEL:**
  - `demo.core_consent`: Caso `CONS-2026-UNSA-003`, titular Mariana Lucía Zúñiga Paredes, en estado **Revocado (`status = 'R'`)** con `revoked_at = '2026-05-10T16:20:00Z'` y `revoked_reason = 'Titular ejerció derecho de revocación del consentimiento para transferencias internacionales'`.
  - `demo.core_consenthistory`: Registro histórico del evento de revocación que conserva la prueba inmutable del retiro del consentimiento.
  - `demo.core_personaldataoperation`: Registro de la transferencia transfronteriza (`operation_type = 'INTL_TRANSFER'`, `destination_country = 'Estados Unidos'`, `is_cross_border = true`).

---

### 5.4 Bolsa de Trabajo y Difusión a Empleadores (Empleabilidad)
* **Código del Proceso:** `PROC-UNSA-04` | **Tipo:** Soporte / Vinculación Social (`type = 'S'`).
* **Área Responsable:** Unidad de Seguimiento al Egresado y Bolsa de Trabajo.
* **Finalidad:** Intermediación laboral entre alumnos de últimos ciclos, egresados y empresas reclutadoras externas; publicación de currículums vitae en plataforma institucional; postulación a vacantes y ferias laborales corporativas; envío de alertas laborales personalizadas.
* **Base Legal Primaria:** **Consentimiento Libre, Expreso, Específico e Informado** (ISO 27701 Controles A.1.2.4 y A.1.2.5; Ley N° 29733 Art. 12; D.S. 003-2013-JUS Art. 12).
* **¿Requiere Consentimiento?:** **SÍ, ESTRICTAMENTE INDISPENSABLE**. La intermediación laboral y la cesión de la hoja de vida a entidades privadas mercantiles no forma parte de la función pública educativa obligatoria de la universidad. Por mandato de la Ley 29733 y el control **A.1.3.8**:
  - El egresado debe manifestar su consentimiento mediante una casilla desmarcada por defecto (*opt-in* voluntario).
  - Jamás puede condicionarse la tramitación del grado de bachiller o título a la inscripción en la bolsa de trabajo.
  - Si el egresado revoca su consentimiento (`A.1.3.5`), la UNSA tiene el deber imperativo de notificar a todas las empresas a las que remitió su CV para que procedan a su eliminación (`A.1.3.8`).
* **Controles Normativos Clave:**
  - `A.1.2.4` / `A.1.2.5`: Registro con captura de IP y hash del aviso `AVISO-EMPLEO-v1.3`.
  - `A.1.3.5`: Botón de desuscripción y retiro del CV en un solo clic en el portal web de empleabilidad.
  - `A.1.5.5` (*Records of disclosures*): Registro detallado de cada empresa que consultó o descargó la hoja de vida del titular.
* **Modelado en GESTITEL:**
  - `demo.core_consent`: Registro `CONS-2026-UNSA-002`, titular Carlos Eduardo Mendoza Cornejo, estado `A`, evidencia tipo hash SHA-256 `7bc5491fa940e53a819bdf9341c59e71f92a341e8c45981aef9104f98124b891`, con captura desde IP `190.119.82.44`.
  - `demo.core_personaldataoperation`: Registro de cesión con `operation_type = 'SHARE_THIRD_PARTY'`.

---

### 5.5 Selección y Contratación Docente (Concursos Públicos y RRHH)
* **Código del Proceso:** `PROC-UNSA-05` | **Tipo:** Operativo / Gestión de Personas (`type = 'O'`).
* **Área Responsable:** Dirección General de Administración — Subdirección de Recursos Humanos y Comisión Permanente de Concurso Docente.
* **Finalidad:** Convocatoria pública y evaluación de expedientes de méritos y clases magistrales para plazas de docentes ordinarios y contratados; verificación de autenticidad de grados académicos en SUNEDU; consulta de antecedentes penales, judiciales y del Registro de Deudores Alimentarios Morosos (REDAM); formalización contractual laboral y alta en planillas (PDT Plame / Sunat).
* **Base Legal Primaria:**
  - Para postulantes en concurso: **Cumplimiento de Medidas Precontractuales** y **Obligación Legal** (Ley Universitaria N° 30220; Ley N° 27444; Ley N° 29733 Art. 14 inc. 1 y 5).
  - Para docentes contratados/nombrados: **Ejecución Contractual y Cumplimiento Legal Laboral** (D.Leg. 276, D.Leg. 1057, Ley 30220).
* **¿Requiere Consentimiento?:** **NO** para la evaluación de los requisitos de postulación exigidos por ley ni para la deducción y pago de aportes previsionales y tributarios en planilla. **SÍ**, de forma condicional y específica, si la universidad decide publicar en la web abierta información que exceda el principio de transparencia pública (p. ej. teléfonos personales, domicilios, o difusión de perfiles académicos en redes comerciales externas si no está contemplado en el estatuto).
* **Controles Normativos Clave:**
  - `A.1.2.2` / `A.1.2.3`: Bases precontractual y legal claramente diferenciadas en las bases del concurso.
  - `A.1.4.2` (*Limit collection*): Prohibición estricta de solicitar certificados médicos con diagnósticos clínicos específicos o información sobre filiación sindical o convicciones políticas durante la fase preliminar de selección.
  - `A.1.4.6` y `A.1.4.8` (*Retention & Disposal*): **Plazos de conservación diferenciados**: los expedientes de postulantes no seleccionados deben eliminarse o devolverse físicamente en un plazo máximo de 60 a 90 días naturales posteriores a la publicación final de resultados y vencimiento de plazos de impugnación, evitando la retención innecesaria de CVs y certificados sensibles. Los expedientes de docentes ganadores se transfieren al legajo personal permanente de escalafón.
* **Modelado en GESTITEL:**
  - `demo.core_process`: Registro con código `PROC-UNSA-04`, área Recursos Humanos, estado `A`.
  - `demo.core_consent`: Registro `CONS-2026-UNSA-004`, titular Dr. Jorge Alberto Talavera Salas, categoría "Vicerrectorado de Investigación", `capture_method = '2'` (Físico/manuscrito), estado **Expirado (`status = 'E'`)** por haber vencido el plazo anual otorgado para la difusión de métricas Scopus en el directorio abierto de investigadores.

---

### 5.6 Tabla Maestra Comparativa de Mapeo PIMS en la UNSA

| Parámetro de Evaluación | Proceso 1: Matrícula de Pregrado | Proceso 2: Comedor Universitario | Proceso 3: Biblioteca Virtual | Proceso 4: Bolsa de Trabajo | Proceso 5: Selección Docente |
|---|---|---|---|---|---|
| **Código del Proceso** | `PROC-UNSA-01` | `PROC-UNSA-02` | `PROC-UNSA-03` | `PROC-UNSA-04` | `PROC-UNSA-05` |
| **Tipo de Proceso** | Operativo (`O`) | Soporte (`S`) | Soporte (`S`) | Soporte (`S`) | Operativo (`O`) |
| **Área Responsable** | Asuntos Académicos (DUAA) | Bienestar Universitario (OUBU) | Dirección de Bibliotecas | Seguimiento al Egresado | Recursos Humanos (RRHH) |
| **Categorías de Titulares** | Estudiantes regulares pregrado | Estudiantes comensales | Comunidad académica UNSA | Alumnos últimos ciclos y egresados | Postulantes a plazas docentes |
| **Datos Sensibles Involucrados** | Ninguno por defecto | **Biometría dactilar, Salud, Situación de pobreza extrema** | Ninguno (salvo preferencias de lectura) | Ninguno (datos comerciales/laborales) | **Antecedentes penales/judiciales, Datos de salud ocupacional** |
| **Base Legal ISO 27701** | Obligación Legal (A.1.2.3) | Consentimiento Explícito (A.1.2.4/5) | Relación Contractual / DPA (A.1.2.7) | Consentimiento Libre (A.1.2.4/5) | Medidas Precontractuales / Ley |
| **Base Legal Ley N° 29733** | Art. 14 inc. 1 (Obligación Legal) | Art. 12 y Art. 13 (Consentimiento escrito) | Art. 14 inc. 5 y Art. 15 (Flujo transfronterizo) | Art. 12 (Consentimiento expreso) | Art. 14 inc. 1 y 5 |
| **¿Exige Consentimiento?** | **NO** (Tratamiento educativo mandatorio) | **SÍ (MANDATORIO Y ESCRITO)** | **CONDICIONAL** (Transferencias externas) | **SÍ (MANDATORIO Y OPT-IN)** | **NO** (Para concurso regular) / **SÍ** (Difusión extra) |
| **Tabla Primaria GESTITEL** | `core_process`, `core_document` | `core_consent`, `core_consenthistory`, `core_personaldataimpactassessment` | `core_consent`, `core_personaldataoperation` | `core_consent`, `core_consenthistory`, `core_personaldataoperation` | `core_process`, `core_asset`, `core_document` |
| **Controles ISO 27701 Clave** | A.1.2.2, A.1.2.3, A.1.3.4, A.1.4.4, A.1.4.8 | A.1.2.4, A.1.2.5, A.1.2.6, A.1.3.5, A.1.4.2 | A.1.2.7, A.1.3.5, A.1.5.2, A.1.5.3, A.1.5.4 | A.1.2.4, A.1.2.5, A.1.3.5, A.1.3.8, A.1.5.5 | A.1.2.2, A.1.2.3, A.1.4.2, A.1.4.6, A.1.4.8 |
| **Riesgo Crítico PIMS** | Alteración no autorizada de actas de notas (Integridad) | Fuga o reutilización ilícita de patrones biométricos dactilares | Transferencias internacionales sin DPA ni decisión de adecuación | Condicionamiento del servicio de egreso; envío de spam comercial | Retención indefinida de CVs de postulantes desestimados |
| **Criterio de Falla (Auditoría)** | Matrícula supeditada a casillas de marketing o publicidad obligatoria | Operación del torniquete biométrico sin consentimiento firmado y sin EIPD | Envío de correos personales a bases externas sin registro de transferencia | Inexistencia de opción de desuscripción de la bolsa en un solo clic | Falta de protocolo de destrucción segura de expedientes de postulantes |

---

## 6. GUÍA DE AUDITORÍA FORENSE Y CONSULTAS SQL PARA LA PLATAFORMA GESTITEL

Para que el equipo de auditoría de la UNSA pueda evaluar objetivamente la base de datos `/home/marco/Projects/Auditoria/Teoria/gestitel_base_de_datos.sql` en PostgreSQL, se suministra a continuación la suite de consultas SQL forenses destinadas a detectar incumplimientos y no conformidades (NC):

### 6.1 Auditoría de Consentimientos Vencidos con Estado Activo Ilegítimo
* **Objetivo de Auditoría:** Detectar fallas en el ciclo de vida del consentimiento (**Controles A.1.2.5 y A.1.4.8**). Si la fecha de caducidad `expires_at` ya transcurrió pero la columna `status` permanece en `'A'`, el sistema carece de base jurídica para continuar tratando la PII del titular.
```sql
-- Detección de consentimientos activos pero legalmente expirados
SELECT 
    c.id,
    c.consent_code,
    c.data_subject_id,
    c.data_subject_name,
    c.purpose_category,
    c.granted_at,
    c.expires_at,
    c.status AS estado_almacenado,
    CURRENT_TIMESTAMP AS fecha_auditoria,
    EXTRACT(DAY FROM (CURRENT_TIMESTAMP - c.expires_at)) AS dias_de_retraso_vencido
FROM demo.core_consent c
WHERE c.is_deleted = false
  AND c.status = 'A'
  AND c.expires_at IS NOT NULL
  AND c.expires_at < CURRENT_TIMESTAMP
ORDER BY c.expires_at ASC;
```

---

### 6.2 Auditoría de Integridad Criptográfica de la Evidencia (Hash Nulo o Truncado)
* **Objetivo de Auditoría:** Verificar el cumplimiento estricto del estándar de prueba probatoria (**Control A.1.2.5 y Art. 12 D.S. 003-2013-JUS**). La ausencia de hash o un formato no conforme a SHA-256 (64 caracteres hexadecimales) invalida la cadena de custodia legal ante una inspección.
```sql
-- Detección de evidencias probatorias vulneradas o carentes de hash SHA-256 válido
SELECT 
    c.id,
    c.consent_code,
    c.data_subject_name,
    c.capture_method,
    c.evidence_type,
    c.evidence_file,
    c.evidence_hash,
    c.ip_address,
    CASE 
        WHEN c.evidence_hash IS NULL THEN 'NO CONFORMIDAD CRÍTICA: Sin Hash de Evidencia'
        WHEN LENGTH(c.evidence_hash) != 64 THEN 'NO CONFORMIDAD GRAVE: Hash no es SHA-256 (longitud anómala)'
        WHEN c.evidence_hash !~ '^[a-fA-F0-9]{64}$' THEN 'NO CONFORMIDAD GRAVE: Caracteres no hexadecimales'
        ELSE 'CONFORME'
    END AS dictamen_integridad_probatoria
FROM demo.core_consent c
WHERE c.is_deleted = false
  AND (c.evidence_hash IS NULL 
       OR LENGTH(c.evidence_hash) != 64 
       OR c.evidence_hash !~ '^[a-fA-F0-9]{64}$');
```

---

### 6.3 Auditoría de Simetría y Trazabilidad en Revocaciones
* **Objetivo de Auditoría:** Constatar que toda revocación registrada en `demo.core_consent` cuenta con su respectiva justificación (`revoked_reason`), marca temporal (`revoked_at`) y su contraparte histórica inmutable en `demo.core_consenthistory` (**Controles A.1.3.5 y A.1.3.8**).
```sql
-- Detección de revocaciones irregulares o sin respaldo histórico
SELECT 
    c.id,
    c.consent_code,
    c.data_subject_id,
    c.status,
    c.revoked_at,
    c.revoked_reason,
    COUNT(h.id) AS total_eventos_historicos,
    CASE 
        WHEN c.revoked_at IS NULL THEN 'NO CONFORMIDAD: Consentimiento revocado sin marca de tiempo'
        WHEN c.revoked_reason IS NULL OR TRIM(c.revoked_reason) = '' THEN 'NO CONFORMIDAD: Revocación sin motivo sustentado'
        WHEN COUNT(h.id) = 0 THEN 'NO CONFORMIDAD GRAVE: Consentimiento revocado huérfano de historial'
        ELSE 'CONFORME'
    END AS evaluacion_revocacion
FROM demo.core_consent c
LEFT JOIN demo.core_consenthistory h 
       ON c.id = h.consent_id AND h.status = 'R'
WHERE c.is_deleted = false
  AND c.status = 'R'
GROUP BY c.id, c.consent_code, c.data_subject_id, c.status, c.revoked_at, c.revoked_reason;
```

---

### 6.4 Auditoría de Operaciones sobre Datos sin Base Legal o Destino Indeterminado
* **Objetivo de Auditoría:** Verificar la licitud del Registro de Actividades de Tratamiento en `demo.core_personaldataoperation` (**Controles A.1.2.9, A.1.5.2, A.1.5.3, A.1.5.5**). Detectar transferencias internacionales sin país de destino declarado o transferencias que operaron sin fundamentar su base jurídica.
```sql
-- Detección de flujos transfronterizos o cesiones ilícitas
SELECT 
    op.id,
    op.assessment_id,
    op.operation_type,
    op.occurred_at,
    op.recipient,
    op.purpose,
    op.legal_basis,
    op.is_cross_border,
    op.destination_country,
    op.data_categories_involved
FROM demo.core_personaldataoperation op
WHERE (op.is_cross_border = true AND (op.destination_country IS NULL OR TRIM(op.destination_country) = '' OR op.destination_country = '\N'))
   OR (op.legal_basis IS NULL OR TRIM(op.legal_basis) = '' OR op.legal_basis = '\N')
   OR (op.operation_type = 'SHARE_THIRD_PARTY' AND (op.recipient IS NULL OR TRIM(op.recipient) = ''));
```

---

### 6.5 Auditoría de Documentos Vigentes sin Aprobación Formal de la Dirección
* **Objetivo de Auditoría:** Comprobar que ninguna política, directiva o aviso de privacidad ostente el estatus de "Vigente" (`V`) si no ha sido rubricado mediante el procedimiento formal de aprobación por la dirección con usuario facultado (**Cláusulas 5.2, 7.5.2 y 7.5.3**).
```sql
-- Detección de políticas y avisos que eluden el flujo de aprobación directiva
SELECT 
    d.id,
    d.code,
    d.name,
    d.category,
    d.current_version,
    d.status,
    d.approved_at,
    d.approved_by_id,
    u.username AS usuario_aprobador
FROM demo.core_document d
LEFT JOIN demo.auth_user u ON d.approved_by_id = u.id
WHERE d.is_deleted = false
  AND d.status = 'V'
  AND (d.approved_at IS NULL OR d.approved_by_id IS NULL);
```

---

## 7. CONCLUSIONES Y RECOMENDACIONES TÉCNICAS PARA LA FASE 2

### 7.1 Conclusiones del Diagnóstico Técnico

1. **Alineación Arquitectónica Sólida:** El esquema relacional `demo` de la plataforma GESTITEL evidencia un diseño maduro y rigurosamente alineado con las directrices de la norma **ISO/IEC 27701:2025**. La inclusión de atributos forenses como `evidence_hash`, `ip_address`, `privacy_notice_version`, y la segregación de bitácoras inmutables (`core_consenthistory` y `core_personaldataoperation`) proporcionan el soporte técnico idóneo para sustentar la carga de la prueba exigida por la **Ley N° 29733**.
2. **Robustez en la Cadena de Custodia:** La vinculación entre la Evaluación de Impacto (`core_personaldataimpactassessment`) y las operaciones sobre datos personales (`core_personaldataoperation`), complementada con el mecanismo autorreferencial de anulación (`annuls_id`), garantiza la trazabilidad sin destrucción de evidencia histórica.
3. **Brecha Operacional Detectada en la Expiración:** Se identificó que la columna `status` de `demo.core_consent` no se actualiza de forma reactiva o mediante *triggers* de base de datos ante el vencimiento de `expires_at`. Como se constató en el registro de prueba `CONS-2026-UNSA-004`, el registro puede figurar expirado en la capa de interfaz, pero la base de datos requiere tareas programadas (*cron jobs* o *celery tasks*) para formalizar la expiración y evitar tratamientos extemporáneos.

### 7.2 Recomendaciones Técnicas y Operativas

1. **Implementación de Triggers de Integridad en PostgreSQL:** Incorporar un disparador (`TRIGGER`) a nivel de base de datos que impida que un registro en `demo.core_consent` mantenga `status = 'A'` si `expires_at < CURRENT_TIMESTAMP`, transitando automáticamente su estado a `'E'` para impedir brechas de conformidad.
2. **Automatización de Notificaciones a Terceros (Control A.1.3.8):** Desarrollar en la capa de servicios de GESTITEL un despachador asíncrono de webhooks que, ante la inserción de un evento de revocación en `demo.core_consenthistory` (`status = 'R'`), comunique automáticamente la revocación a los sistemas de Bolsa de Trabajo y repositorios externos de bibliotecas.
3. **Formalización de Declaración de Aplicabilidad (SoA):** Sincronizar el catálogo normativo de `demo.core_annexacontrol` con la Matriz de Brecha institucional de la UNSA, formalizando la justificación de inclusión de los 31 controles de Responsable (Tabla A.1) y justificando la no aplicabilidad de los controles de Encargado (Tabla A.2) en aquellos procesos donde la universidad actúa de manera soberana como responsable final del tratamiento.

---
*Fin del Entregable 2 — Documento técnico elaborado y auditado conforme a los estándares ISO/IEC 27701:2025, ISO/IEC 27001:2022 y Ley N° 29733.*
