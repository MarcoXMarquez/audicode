> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c1]**

**[nombre de la organización]**

# Apéndice 1: Cuadro de evaluación de riesgos PIMS[^c1]

| Campo | Valor |
| --- | --- |
| Código[^c2]: |  |
| Versión: |  |
| Fecha de la versión: |  |
| Creado por: |  |
| Aprobado por: |  |
| Nivel de confidencialidad: |  |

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

- [Hoja: Cuadro evaluación riesgos PIMS](#hoja-cuadro-evaluación-riesgos-pims)
- [Hoja: Categorías de activos y PII](#hoja-categorías-de-activos-y-pii)
- [Hoja: Amenazas de privacidad y seg.](#hoja-amenazas-de-privacidad-y-seg)
- [Hoja: Vulnerabilidades de privacidad](#hoja-vulnerabilidades-de-privacidad)

---

## Hoja: Cuadro evaluación riesgos PIMS

**Cuadro de evaluación de riesgos PIMS — Implementado desde el [fecha] hasta el [fecha]**

| No | Nombre del activo / Proceso PII | Propietario del activo | Amenaza | Vulnerabilidad | Propietario del riesgo | Consecuencia Organización (0–2) | Consecuencia Titulares PII (0–2) | Consecuencia Máxima | Probabilidad (0–2) | Nivel de Riesgo | Controles existentes | Rol PIMS (Controller / Processor / Común) |
| --- | --- | --- | --- | --- | --- | :---: | :---: | :---: | :---: | :---: | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |

> **Nota de plantilla Excel (`.xlsx`):** La hoja del libro Excel contiene filas preformateadas a partir de la fila 4 con evaluación obligatoria de **doble impacto** (ISO/IEC 27701:2025, cláusula 6.1.2 d) 1)):
> - Columna `G`: *Consecuencia Organización (0–2)*
> - Columna `H`: *Consecuencia Titulares PII (0–2)*
> - Columna `I`: *Consecuencia Máxima* con fórmula `=IF(I4<>"",MAX(G4,H4),"")` (o `=IF(OR(G4<>"",H4<>""),MAX(G4,H4),"")` según configuración de validación)[^c3]
> - Columna `J`: *Probabilidad (0–2)*
> - Columna `K`: *Nivel de Riesgo* con fórmula `=IF(J4<>"",I4+J4,"")`
> - Columna `L`: *Controles existentes*
> - Columna `M`: *Rol PIMS (Controller / Processor / Común)*
> Se muestran 10 filas en blanco de plantilla para legibilidad en Markdown.

## Hoja: Categorías de activos y PII

Los siguientes son ejemplos de categorías de activos y tipos de información personal identificable (PII) para apoyar la identificación dentro del alcance del PIMS. Amplíe o adapte la lista según la realidad de [nombre de la organización].

### Categorías de PII y titulares (*PII principals*)

- Datos identificativos básicos (nombre, documento de identidad, fecha de nacimiento, fotografía)
- Datos de contacto (dirección postal, correo electrónico, teléfono)
- Datos laborales y académicos (historial laboral, evaluaciones, nómina, afiliaciones)
- Datos financieros y transaccionales (cuentas bancarias, tarjetas, historial crediticio, facturación)
- Categorías especiales / PII sensible (datos de salud, biométricos, origen étnico, convicciones, orientación sexual)
- Datos de menores de edad o personas vulnerables
- Datos de localización, navegación, telemetría y perfilado automatizado
- Registros de consentimiento y solicitudes de derechos de titulares

### Personas y roles

- Alta dirección y Comité de Privacidad / Seguridad
- Delegado de Protección de Datos (DPO) / Responsable del PIMS
- Personal operativo y administradores de sistemas con acceso a PII
- Personal externo, contratistas o pasantes
- Titulares de PII (*PII principals*: clientes, usuarios, empleados, visitantes, proveedores persona natural)

### Aplicaciones y bases de datos

- Aplicaciones corporativas y portales web/móviles que recopilan o muestran PII
- Bases de datos relacionales, almacenes analíticos (*data warehouses*) y *data lakes* con PII
- Plataformas CRM, ERP, RR. HH. y sistemas de atención al cliente / consentimientos
- Software de analítica, mensajería y herramientas de colaboración

### Documentación y registros (papel o formato electrónico)

- Contratos con clientes, proveedores, encargados (*PII processors*) y corresponsables
- Expedientes de personal, clientes y pacientes/usuarios
- Registros de actividades de tratamiento (RAT) y evaluaciones de impacto (EIPD/PIA)
- Registros de consentimiento, revocación y atención de derechos ARCO+
- Copias impresas, formularios físicos y archivos históricos

### TI, comunicaciones y equipamiento

- Servidores locales y entornos en la nube (*cloud*)
- Equipos de escritorio, portátiles y dispositivos móviles corporativos o BYOD
- Medios de almacenamiento extraíbles y soportes de copias de seguridad
- Equipamiento de red, cortafuegos, pasarelas de correo y sistemas de registro (*logs*)

### Infraestructura

- Oficinas, salas de servidores, archivos físicos y áreas seguras
- Puntos de atención al público y espacios de trabajo remoto

### Servicios tercerizados y cadena de tratamiento

- Proveedores de nube (IaaS/PaaS/SaaS) y alojamiento de datos
- Encargados del tratamiento (*PII processors*) y subencargados (*subcontractors*)
- Servicios de mensajería, destrucción documental, auditoría externa y consultoría

## Hoja: Amenazas de privacidad y seg.

Catálogo base de amenazas de privacidad y seguridad de la información (no exhaustivo):

- Recopilación excesiva o desproporcionada de PII sin finalidad definida
- Tratamiento de PII sin base legal válida o más allá de la finalidad informada
- Uso secundario no autorizado (p. ej., marketing sin consentimiento válido)
- Obtención de consentimiento inválido, viciado o sin registro verificable
- Imposibilidad o retraso en atender derechos de acceso, rectificación, supresión u oposición
- Toma de decisiones automatizadas opacas o discriminatorias sin salvaguardas
- Transferencia internacional de PII sin base legal o a jurisdicciones no adecuadas
- Divulgación o compartición no autorizada de PII a terceros o subencargados
- Retención de PII más allá del plazo necesario o ausencia de supresión al término del contrato
- Reidentificación de PII previamente seudonimizada o anonimizada
- Exposición de PII en archivos temporales o entornos de prueba sin anonimización
- Incumplimiento de instrucciones documentadas del cliente (en rol *PII Processor*)
- Fuga o exfiltración de PII por error humano, ingeniería social o *phishing*
- Acceso lógico no autorizado o abuso de privilegios sobre bases de datos de PII
- Interceptación de PII durante su transmisión por redes no cifradas
- Software malicioso / *ransomware* con cifrado o exfiltración de PII
- Modificación accidental o no autorizada de PII (pérdida de exactitud e integridad)
- Destrucción, pérdida o indisponibilidad de registros de PII y respaldos
- Robo o extravío de dispositivos de usuario final o medios extraíbles con PII
- Acceso físico no autorizado a instalaciones o archivos físicos con PII
- Fallas de proveedores, subencargados o servicios de comunicaciones

## Hoja: Vulnerabilidades de privacidad

Catálogo base de vulnerabilidades de privacidad y seguridad (no exhaustivo):

- Ausencia o desactualización del Registro de Actividades de Tratamiento (RAT)
- Falta de identificación formal del rol (*PII Controller* vs. *PII Processor*) por proceso
- Avisos de privacidad incompletos, poco claros o inaccesibles para los titulares
- Carencia de mecanismos técnicos para modificar/retirar consentimiento o ejercer oposición
- Ausencia de procedimiento para ejecutar EIPD/PIA ante nuevos tratamientos o cambios
- Falta de cláusulas contractuales (DPA) o supervisión deficiente de encargados y subencargados
- Recopilación de campos obligatorios innecesarios en formularios y aplicaciones
- Inexistencia de tabla de plazos de retención y mecanismos de purga o anonimización automática
- Persistencia indefinida de archivos temporales con PII en servidores o estaciones de trabajo
- Uso de PII real sin enmascaramiento ni datos sintéticos en entornos de desarrollo y prueba
- Falta de cifrado de PII en reposo, en tránsito o en dispositivos de usuario final
- Gestión deficiente de identidades, contraseñas débiles o ausencia de autenticación multifactor (MFA)
- Derechos de acceso excesivos, falta de revisión periódica o bajas de cuentas no ejecutadas
- Ausencia de registro de eventos (*logging*) o falta de protección de trazas de acceso a PII
- Falta de clasificación y etiquetado de activos con información PII
- Desechado de documentos en papel o equipos de almacenamiento sin borrado/destrucción segura
- Conexiones de red pública sin protección o ausencia de segregación de redes
- Falta de capacitación y concienciación del personal sobre obligaciones de privacidad
- Ausencia o debilidad de procedimientos de respuesta y notificación ante brechas de PII
- Reglas de escritorio limpio y pantalla limpia no definidas o no supervisadas

[cargo]

[nombre]

_________________________

[firma]

---
> **Pie de página:** `Apéndice 1: Cuadro de evaluación de riesgos PIMS` | `ver. [versión] del [fecha]` | `Página 1 de 1`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Este documento refleja en Markdown la estructura de 4 hojas del libro Excel `Apendice_1_Cuadro_de_evaluacion_de_riesgos_PIMS_ES.xlsx`.
[^c2]: **Marco Marquez:** Mantenga la codificación coherente con el procedimiento de control de documentos de la organización.
[^c3]: **Marco Marquez:** En la implementación Excel, valide que `Consecuencia Máxima` (columna `I`) tome el mayor valor entre `Consecuencia Organización` (`G`) y `Consecuencia Titulares PII` (`H`), y que `Nivel de Riesgo` (`K`) sume `I + J`.
[^c4]: **Marco Marquez:** Asigne la probabilidad de ocurrencia de 0 (Baja) a 2 (Alta) considerando las vulnerabilidades y controles existentes.
[^c5]: **Marco Marquez:** Liste aquí los controles técnicos y organizativos ya implementados antes del tratamiento del riesgo.
