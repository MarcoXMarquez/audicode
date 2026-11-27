> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c1]**

**[nombre de la organización]**

# Programa de Seguridad de la Información del PIMS[^c2]

| Campo | Valor |
| --- | --- |
| Código[^c3]: | `[código del documento]` |
| Versión: | `[versión]` |
| Fecha de la versión: | `[DD-MM-AAAA]` |
| Creado por: | `[nombre y cargo]` |
| Aprobado por: | `[nombre y cargo]` |
| Nivel de confidencialidad: | `[nivel de confidencialidad]` |
| Rol PIMS aplicable: | Común — Responsable (PII Controller) y Encargado (PII Processor) — ISO/IEC 27701:2025 (`6.1.3 c)`, Tabla A.3 `A.3.3`–`A.3.31`) |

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

- [1. Objetivo, alcance y mandato normativo (6.1.3 c)](#1-objetivo-alcance-y-mandato-normativo-613-c)
- [2. Gobernanza y los 15 dominios mínimos del Programa (6.1.3 c)](#2-gobernanza-y-los-15-dominios-mínimos-del-programa-613-c)
- [3. Matriz de implementación y mapeo con los 29 controles de la Tabla A.3 (A.3.3 – A.3.31)](#3-matriz-de-implementación-y-mapeo-con-los-29-controles-de-la-tabla-a3-a33--a331)
- [4. Revisión, mantenimiento y alineación con ISO/IEC 27001 / 27002](#4-revisión-mantenimiento-y-alineación-con-isoiec-27001--27002)
- [5. Gestión de registros y aprobación](#5-gestión-de-registros-y-aprobación)
- [Notas y comentarios de la plantilla](#notas-y-comentarios-de-la-plantilla)

---

## 1. Objetivo, alcance y mandato normativo (`6.1.3 c)`)

Este documento identifica y formaliza el **Programa de Seguridad de la Información** implementado por `[nombre de la organización]` para proteger la confidencialidad, integridad y disponibilidad de la PII bajo tratamiento, conforme al requisito obligatorio de la cláusula **`6.1.3 c)`** y la **Tabla A.3 (`A.3.3`–`A.3.31`)** de **ISO/IEC 27701:2025** (en concordancia con `3.24` y guía `B.3`).

Aplica a todas las personas, procesos, activos de información, sistemas, redes, ubicaciones físicas y proveedores dentro del alcance del PIMS (`4.3`), tanto cuando la organización actúa como **PII Controller** como cuando actúa como **PII Processor**.

## 2. Gobernanza y los 15 dominios mínimos del Programa (`6.1.3 c)`)

De acuerdo con la cláusula **`6.1.3 c)`** de **ISO/IEC 27701:2025**, el Programa de Seguridad de la Información aborda como mínimo los **15 dominios** detallados a continuación[^c4]:

| **N.º** | **Dominio mínimo exigido por ISO/IEC 27701:2025 (`6.1.3 c)`)** | **Documento / Estándar interno aplicable** | **Controles Tabla A.3 vinculados** | **Responsable del dominio** | **Estado de implementación** |
| --- | --- | --- | --- | --- | --- |
| 1 | **Gestión de riesgos de seguridad de la información** | `[Metodología de riesgos PIMS/SGSI — 6.1.2, 8.2]` | Transversal (`6.1.2`, `6.1.3`, `8.2`, `8.3`) | `[cargo]` | `[Implementado / En curso]` |
| 2 | **Políticas de seguridad de la información** | `[Política de Seguridad de la Información y Privacidad]` | `A.3.3`, `A.3.13`, `A.3.16` | `[cargo]` | `[Implementado / En curso]` |
| 3 | **Organización de la seguridad de la información** | `[Matriz de roles y responsabilidades PIMS — 5.3]` | `A.3.4` | `[cargo]` | `[Implementado / En curso]` |
| 4 | **Seguridad de los recursos humanos** | `[Procedimiento RRHH, capacitación y NDAs]` | `A.3.17`, `A.3.18` | `[cargo]` | `[Implementado / En curso]` |
| 5 | **Gestión de activos** | `[Inventario de activos, clasificación y medios]` | `A.3.5`, `A.3.6`, `A.3.14`, `A.3.20`, `A.3.21` | `[cargo]` | `[Implementado / En curso]` |
| 6 | **Control de acceso** | `[Política de control de acceso, IAM y autenticación]` | `A.3.8`, `A.3.9`, `A.3.23` | `[cargo]` | `[Implementado / En curso]` |
| 7 | **Seguridad de las operaciones** | `[Procedimientos de respaldo, logs y endpoints]` | `A.3.22`, `A.3.24`, `A.3.25` | `[cargo]` | `[Implementado / En curso]` |
| 8 | **Gestión de la seguridad de redes** | `[Política de transferencia segura y segmentación de red]` | `A.3.7` (y `A.1.4.10` / `A.2.4.4`) | `[cargo]` | `[Implementado / En curso]` |
| 9 | **Seguridad en el desarrollo** | `[Estándar SDLC seguro y datos de prueba]` | `A.3.27`, `A.3.28`, `A.3.29`, `A.3.30`, `A.3.31` | `[cargo]` | `[Implementado / En curso]` |
| 10 | **Gestión de proveedores** | `[Procedimiento y acuerdos de seguridad con proveedores]` | `A.3.10` | `[cargo]` | `[Implementado / En curso]` |
| 11 | **Gestión de incidentes** | `[Procedimiento de brechas de PII e incidentes]` | `A.3.11`, `A.3.12` | `[cargo]` | `[Implementado / En curso]` |
| 12 | **Continuidad de la seguridad de la información** | `[Plan de continuidad y recuperación ante desastres]` | `A.3.24` (y marco ISO 27001/27002) | `[cargo]` | `[Implementado / En curso]` |
| 13 | **Revisiones de seguridad de la información** | `[Programa de auditoría interna y revisión independiente]` | `A.3.15`, `A.3.16` | `[cargo]` | `[Implementado / En curso]` |
| 14 | **Criptografía** | `[Política de uso de criptografía y gestión de claves]` | `A.3.26` | `[cargo]` | `[Implementado / En curso]` |
| 15 | **Seguridad física y ambiental** | `[Normativa de escritorio limpio, acceso físico y equipos]` | `A.3.19`, `A.3.21` (y controles físicos de soporte) | `[cargo]` | `[Implementado / En curso]` |

---

## 3. Matriz de implementación y mapeo con los 29 controles de la Tabla A.3 (`A.3.3` – `A.3.31`)

> Complete la situación operativa y evidencia para cada uno de los 29 controles comunes de **ISO/IEC 27701:2025, Tabla A.3**[^c5]:

| **ID Control** | **Control ISO/IEC 27701:2025 (Tabla A.3)** | **Dominio `6.1.3 c)`** | **Medida técnica / organizativa implementada en la organización** | **Responsable** | **Evidencia / Documento vinculado** | **Estado** |
| --- | --- | --- | --- | --- | --- | --- |
| `A.3.3` | Políticas para la seguridad de la información | Políticas | `[especificar política aprobada, publicada y revisada]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.4` | Roles y responsabilidades de seguridad de la información | Organización | `[asignación formal de roles de seguridad sobre PII]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.5` | Clasificación de la información | Activos | `[esquema de clasificación considerando PII]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.6` | Etiquetado de la información | Activos | `[procedimiento de etiquetado físico y digital de PII]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.7` | Transferencia de información | Redes | `[reglas, acuerdos y canales cifrados de transferencia]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.8` | Gestión de identidades | Control de acceso | `[ciclo de vida completo de identidades vinculadas a PII]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.9` | Derechos de acceso | Control de acceso | `[provisión, revisión periódica, modificación y revocación]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.10` | Seguridad de la información en acuerdos con proveedores | Proveedores | `[cláusulas de seguridad de PII y auditorías en contratos]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.11` | Planificación y preparación de gestión de incidentes | Incidentes | `[procesos, roles y planes para incidentes/brechas PII]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.12` | Respuesta a incidentes de seguridad de la información | Incidentes | `[respuesta, contención, registro forense y notificaciones]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.13` | Requisitos legales, estatutarios, regulatorios y contractuales | Políticas | `[matriz actualizada de requisitos de seguridad y PII]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.14` | Protección de registros | Activos | `[protección contra pérdida, destrucción, falsificación o acceso no autorizado]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.15` | Revisión independiente de la seguridad de la información | Revisiones | `[auditorías independientes planificadas y ante cambios]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.16` | Cumplimiento de políticas, normas y estándares | Revisiones | `[revisiones técnicas y de cumplimiento regulares]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.17` | Concienciación, educación y formación en seguridad | RRHH | `[plan anual de capacitación y concienciación sobre PII]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.18` | Acuerdos de confidencialidad o no divulgación | RRHH | `[NDAs revisados y firmados por personal y terceros]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.19` | Escritorio limpio y pantalla limpia | Física | `[reglas para documentos, medios removibles y bloqueo de sesión]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.20` | Medios de almacenamiento | Activos | `[ciclo de vida: adquisición, uso, transporte y eliminación]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.21` | Eliminación segura o reutilización de equipos | Activos / Física | `[verificación de borrado seguro o destrucción física previa]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.22` | Dispositivos de usuario final (*endpoints*) | Operaciones | `[cifrado de disco, EDR/antimalware, MDM, parches]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.23` | Autenticación segura | Control de acceso | `[MFA, política de contraseñas, SSO y gestión de sesiones]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.24` | Copias de seguridad de la información | Operaciones / Continuidad | `[backups cifrados de PII/sistemas y pruebas de restauración]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.25` | Registro de eventos (*Logging*) | Operaciones | `[generación, almacenamiento, protección y análisis de logs]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.26` | Uso de criptografía | Criptografía | `[algoritmos aprobados en reposo/tránsito y gestión de claves]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.27` | Ciclo de vida de desarrollo seguro | Desarrollo | `[reglas SDLC seguro aplicadas a sistemas con PII]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.28` | Requisitos de seguridad de aplicaciones | Desarrollo | `[especificación y aprobación de requisitos al desarrollar/adquirir]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.29` | Principios de arquitectura e ingeniería de sistemas seguros | Desarrollo | `[principios documentados de ingeniería segura y defensa en profundidad]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.30` | Desarrollo externalizado | Desarrollo | `[dirección, monitoreo y revisión de desarrollos tercerizados]` | `[cargo]` | `[código/enlace]` | `[ ]` |
| `A.3.31` | Información de prueba | Desarrollo | `[selección, enmascaramiento/anonimización y protección de datos de prueba]` | `[cargo]` | `[código/enlace]` | `[ ]` |

---

## 4. Revisión, mantenimiento y alineación con ISO/IEC 27001 / 27002

1. **Integración con ISO/IEC 27001 e ISO/IEC 27002 (`6.1.3` Notas 2 y 5)**: Cuando la organización opere un SGSI certificado o basado en ISO/IEC 27001, este Programa referencia la Declaración de Aplicabilidad (SoA) del SGSI y los controles de ISO/IEC 27002 para garantizar que no se omita ningún control necesario de seguridad de la información.
2. **Frecuencia de revisión**: Este Programa será revisado al menos cada `[12 meses]` o cuando ocurran cambios significativos (`6.3`, `8.2`, `A.3.3`, `A.3.15`).

## 5. Gestión de registros y aprobación

| **Nombre del registro** | **Ubicación de archivo** | **Responsable** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Programa de Seguridad de la Información y evidencias `A.3` | `[repositorio documental PIMS/SGSI]` | `[cargo del CISO / Responsable Seguridad]` | Control de versiones (`7.5.3`), acceso restringido (`A.3.9`) y respaldo (`A.3.24`). | `[p. ej., 5 años / ciclo de certificación]` |

**Aprobación del documento:**

`[cargo del aprobador]`

`[nombre del aprobador]`

_________________________

`[firma]`

---
> **Pie de página:** `Programa de Seguridad de la Información del PIMS` | `ver. [versión] del [fecha]` | `Página [X] de [Y]`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Inserte aquí el logotipo oficial de la organización.
[^c2]: **Marco Marquez:** Esta plantilla documenta el **Programa de Seguridad de la Información** exigido por **ISO/IEC 27701:2025, cláusula 6.1.3 c)** y mapeado a los **29 controles de la Tabla A.3 (`A.3.3`–`A.3.31`)**.
[^c3]: **Marco Marquez:** Asigne un código único conforme al procedimiento de control de información documentada (`7.5.2`).
[^c4]: **Marco Marquez:** Los 15 dominios corresponden literalmente al listado mínimo de la cláusula `6.1.3 c)` de ISO/IEC 27701:2025. Si la organización cuenta con un SGSI conforme a ISO/IEC 27001, indique la referencia cruzada a los controles del Anexo A de ISO/IEC 27001:2022 / ISO/IEC 27002.
[^c5]: **Marco Marquez:** En la Declaración de Aplicabilidad del PIMS (`6.1.3 e)`), toda exclusión de algún control de Tabla A.3 deberá justificarse formalmente con base en la evaluación de riesgos o excepciones legales.
[^c6]: **Marco Marquez:** Personalice con el nombre oficial de la organización.
[^c7]: **Marco Marquez:** La cláusula 6.1.3 c) de ISO/IEC 27701:2025 exige definir e implementar un programa de seguridad de la información alineado con los 15 dominios mínimos.
[^c8]: **Marco Marquez:** Verifique que cada uno de los 15 dominios cuente con un estándar o procedimiento interno vigente y un responsable asignado.
[^c9]: **Marco Marquez:** Documente medidas técnicas concretas (cifrado en tránsito/reposo A.3.19, respaldos A.3.24, control de acceso A.3.9) y su evidencia.
[^c10]: **Marco Marquez:** Exija acuerdos de confidencialidad, DPAs y evaluaciones periódicas de seguridad a todos los proveedores con acceso a PII.
