> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c1]**

**[nombre de la organización]**

# Procedimiento y Formulario de Evaluación de Impacto en la Privacidad (EIPD / DPIA)[^c2]

| Campo | Valor |
| --- | --- |
| Código[^c3]: | `[código del documento]` |
| Versión: | `[versión]` |
| Fecha de la versión: | `[DD-MM-AAAA]` |
| Creado por: | `[nombre y cargo]` |
| Aprobado por: | `[nombre y cargo]` |
| Nivel de confidencialidad: | `[nivel de confidencialidad]` |
| Rol PIMS aplicable: | Responsable del tratamiento (PII Controller) — ISO/IEC 27701:2025 (`A.1.2.6`, `6.1.2`) |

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

- [1. Objetivo, alcance y usuarios](#1-objetivo-alcance-y-usuarios)
- [2. Referencias normativas y documentales](#2-referencias-normativas-y-documentales)
- [3. Criterios de activación y umbrales de alto riesgo](#3-criterios-de-activación-y-umbrales-de-alto-riesgo)
- [4. Proceso de ejecución de la EIPD / DPIA](#4-proceso-de-ejecución-de-la-eipd--dpia)
- [5. Consulta al DPO y a la autoridad de control](#5-consulta-al-dpo-y-a-la-autoridad-de-control)
- [6. Gestión de registros y validez del documento](#6-gestión-de-registros-y-validez-del-documento)
- [7. Apéndice: Formulario EIPD / DPIA](#7-apéndice-formulario-eipd--dpia)
- [Notas y comentarios de la plantilla](#notas-y-comentarios-de-la-plantilla)

---

## 1. Objetivo, alcance y usuarios

El objetivo de este procedimiento es establecer cuándo y cómo debe evaluarse la necesidad de realizar, y en su caso ejecutarse, una **Evaluación de Impacto en la Privacidad (EIPD / DPIA)** antes de iniciar un nuevo tratamiento de PII o modificar de forma significativa un tratamiento existente, cumpliendo con el control **`A.1.2.6`** (*Privacy impact assessment*) y la evaluación de riesgos de privacidad de la cláusula **`6.1.2`** de **ISO/IEC 27701:2025**.

Este documento aplica a todos los procesos, proyectos, sistemas, productos o servicios en los que `[nombre de la organización]` actúe como **Responsable del tratamiento (PII Controller)** o corresponsable (`A.1.2.8`).

Los usuarios de este procedimiento son los propietarios de procesos, líderes de proyecto, el Oficial de Protección de Datos (DPO) o responsable de privacidad, el área de Seguridad de la Información y la Alta Dirección.

## 2. Referencias normativas y documentales

- **ISO/IEC 27701:2025**, cláusula `6.1.2` (*Privacy risk assessment*), cláusula `8.2`, y Tabla A.1 control `A.1.2.6` (guía `B.1.2.6`).
- **ISO/IEC 29134** (*Guidelines for privacy impact assessment*).
- **ISO/IEC 27557** (*Organizational privacy risk management*).
- Política de Privacidad de `[nombre de la organización]`.
- Metodología de Evaluación y Tratamiento de Riesgos de Privacidad del PIMS.
- Registro de Actividades de Tratamiento (ROPA Controller — `A.1.2.9`).

## 3. Criterios de activación y umbrales de alto riesgo

Todo nuevo tratamiento o cambio sustancial sobre un tratamiento existente debe someterse a un **tamizaje previo (screening)** antes de entrar en producción. Será **obligatorio** ejecutar una EIPD / DPIA completa cuando se cumpla **al menos uno** de los siguientes criterios de alto riesgo (`B.1.2.6`) o aquellos exigidos por la legislación aplicable:

| **Código** | **Criterio de activación / Umbral de alto riesgo** | **Aplica (Sí/No)** | **Observación normativa** |
| --- | --- | --- | --- |
| `EIPD-01` | Decisiones automatizadas o elaboración de perfiles con efectos jurídicos o significativamente similares sobre los titulares (`A.1.3.11`). | `[ ]` | Obligatorio según guía `B.1.2.6` |
| `EIPD-02` | Tratamiento a gran escala de categorías especiales de PII (salud, origen étnico/racial, opiniones políticas, convicciones religiosas/filosóficas, afiliación sindical, datos genéticos o biométricos). | `[ ]` | Obligatorio según guía `B.1.2.6` |
| `EIPD-03` | Observación sistemática a gran escala de una zona de acceso público. | `[ ]` | Obligatorio según guía `B.1.2.6` |
| `EIPD-04` | Tratamiento de PII de menores de edad u otros grupos vulnerables. | `[ ]` | `[requisito legal aplicable]` |
| `EIPD-05` | Uso de tecnologías nuevas o emergentes (p. ej., IA/ML, biometría avanzada, IoT, geolocalización continua). | `[ ]` | `[criterio organizacional]` |
| `EIPD-06` | Combinación o cruce de conjuntos de datos procedentes de distintas finalidades o transferencias internacionales de alto riesgo (`A.1.5.2`). | `[ ]` | `[criterio organizacional]` |
| `EIPD-07` | Cualquier otro supuesto incluido en la lista obligatoria de la autoridad supervisora competente. | `[ ]` | `[referencia regulatoria]` |

## 4. Proceso de ejecución de la EIPD / DPIA

| **Fase** | **Actividad principal** | **Responsable** | **Entregable / Evidencia** |
| --- | --- | --- | --- |
| 1. Tamizaje (*Screening*) | Verificar si el tratamiento nuevo o modificado activa algún criterio `EIPD-01` a `EIPD-07`. | Propietario del proceso / Proyecto | Registro de tamizaje en ROPA (`A.1.2.9`) |
| 2. Descripción y flujo de datos | Documentar finalidad (`A.1.2.2`), base legal (`A.1.2.3`), tipos de PII, origen, almacenamiento, transferencias (`A.1.5.2`–`A.1.5.3`) y diagrama de flujo de datos (`B.1.2.6`). | Propietario del proceso y TI | Sección A del Formulario EIPD |
| 3. Necesidad y proporcionalidad | Evaluar minimización (`A.1.4.2`, `A.1.4.5`), limitación del tratamiento (`A.1.4.3`), plazos de retención (`A.1.4.8`) y mecanismos de derechos de titulares (`A.1.3.2`–`A.1.3.11`). | Propietario del proceso + Legal/DPO | Sección B del Formulario EIPD |
| 4. Evaluación de riesgos para titulares | Identificar amenazas a confidencialidad, integridad, disponibilidad y derechos/libertades de los titulares; valorar probabilidad e impacto (`6.1.2 d`). | Propietario del riesgo + Seguridad + DPO | Sección C del Formulario EIPD |
| 5. Medidas mitigadoras y riesgo residual | Definir controles técnicos y organizativos (`Tabla A.1`, `Tabla A.3`, privacidad desde el diseño `A.1.4.2`–`A.1.4.10`) y calcular el riesgo residual (`6.1.3`). | Propietario del riesgo + TI/Seguridad | Sección D del Formulario EIPD |
| 6. Dictamen y revisión periódica | Emitir dictamen de aprobación o escalamiento, registrar aceptación de riesgo residual (`6.1.3 g`) y programar reevaluación (`8.2`). | DPO y Alta Dirección / Propietario del riesgo | Sección E firmada |

## 5. Consulta al DPO y a la autoridad de control

1. **Consulta obligatoria al DPO / Responsable de Privacidad**: El propietario del proyecto debe recabar la opinión formal del DPO antes de aprobar el tratamiento. Si el responsable decide apartarse de las recomendaciones del DPO, debe justificarlo por escrito en la Sección E del formulario.
2. **Consulta previa a la autoridad supervisora**: Si tras aplicar todas las medidas mitigadoras razonables el **riesgo residual sigue siendo alto**, el tratamiento **no podrá iniciarse** sin realizar una consulta previa a la autoridad de protección de datos competente conforme a la legislación aplicable (`[nombre de la autoridad supervisora]`).
3. **Revisión continua (`8.2`)**: Toda EIPD aprobada deberá revisarse cuando cambien la finalidad, la tecnología, los encargados (`A.1.2.7`), los países de transferencia o al menos cada `[frecuencia, p. ej., 12 meses]`.

## 6. Gestión de registros y validez del documento

| **Nombre del registro** | **Ubicación de archivo** | **Persona responsable** | **Controles de protección (`A.3.14`)** | **Tiempo de retención** |
| --- | --- | --- | --- | --- |
| Formularios EIPD / DPIA ejecutados | `[repositorio documental seguro]` | `[cargo del DPO / Privacidad]` | Acceso restringido (`A.3.9`), inmutabilidad tras aprobación, respaldo periódico (`A.3.24`). | `[duración del tratamiento + X años]` |

Este documento es válido hasta el `[DD-MM-AAAA]` y su propietario (`[cargo]`) lo revisará al menos una vez al año.

**Aprobación del procedimiento:**

`[cargo del aprobador]`

`[nombre del aprobador]`

_________________________

`[firma]`

---

## 7. Apéndice: Formulario EIPD / DPIA

### Sección A: Identificación y descripción sistemática del tratamiento

| **Campo** | **Detalle a completar** |
| --- | --- |
| Código de EIPD / DPIA: | `[EIPD-AAAA-NNN]` |
| Fecha de evaluación: | `[DD-MM-AAAA]` |
| ID de actividad en ROPA (`A.1.2.9`): | `[ID ROPA]` |
| Nombre del proyecto / tratamiento: | `[nombre del tratamiento]` |
| Propietario del proceso / Riesgo (`6.1.2 c.2`): | `[nombre, área y cargo]` |
| Criterios de alto riesgo activados (`EIPD-01..07`): | `[códigos aplicables]` |
| Naturaleza, alcance y contexto del tratamiento: | `[descripción operativa, volumen de titulares, frecuencia, cobertura geográfica]` |
| Finalidades específicas (`A.1.2.2`): | `[finalidades documentadas]` |
| Categorías de titulares y de PII (indicar sensibles): | `[titulares / PII normales / PII sensibles]` |
| Ubicación de almacenamiento y diagrama de flujo de datos (`B.1.2.6`): | `[sistemas, repositorios, referencia o enlace a diagrama de flujo]` |
| Encargados del tratamiento (`A.1.2.7`) y transferencias internacionales (`A.1.5.2`–`A.1.5.3`): | `[proveedores, países/organizaciones y garantías]` |

### Sección B: Evaluación de necesidad y proporcionalidad

| **Aspecto normativo (`ISO/IEC 27701:2025`)** | **Análisis y justificación** | **¿Cumple? (Sí/No/Parcial)** |
| --- | --- | --- |
| Base legal identificada y documentada (`A.1.2.3`) | `[especificar base legal y evidencia]` | `[ ]` |
| Consentimiento (si aplica): granularidad, registro y revocación (`A.1.2.4`, `A.1.2.5`, `A.1.3.5`) | `[describir mecanismo]` | `[ ]` |
| Información transparente y Aviso de Privacidad (`A.1.3.3`, `A.1.3.4`) | `[canal y momento de entrega]` | `[ ]` |
| Minimización de recolección y tratamiento (`A.1.4.2`, `A.1.4.3`, `A.1.4.5`) | `[justificación de cada dato y controles de privacidad por defecto]` | `[ ]` |
| Exactitud y actualización de PII (`A.1.4.4`) | `[mecanismo de verificación/actualización]` | `[ ]` |
| Plazo de retención, archivos temporales y eliminación/desidentificación (`A.1.4.6`–`A.1.4.9`) | `[plazo exacto y método de borrado/anonimización]` | `[ ]` |
| Ejercicio de derechos de titulares y decisiones automatizadas (`A.1.3.6`–`A.1.3.11`) | `[flujo de atención y supervisión humana si aplica]` | `[ ]` |

### Sección C: Evaluación de riesgos para los derechos y libertades de los titulares (`6.1.2`)

| **ID Riesgo** | **Amenaza / Escenario de riesgo sobre los titulares** | **Consecuencia potencial para los titulares (`6.1.2 d.1`)** | **Impacto (1–4)** | **Probabilidad (1–4)** | **Nivel de riesgo inherente** |
| --- | --- | --- | --- | --- | --- |
| `R-01` | Acceso no autorizado o fuga de PII | `[p. ej., suplantación de identidad, daño reputacional o financiero]` | `[ ]` | `[ ]` | `[Alto/Medio/Bajo]` |
| `R-02` | Uso secundario no autorizado o exceso de recolección | `[p. ej., pérdida de control sobre los datos, discriminación]` | `[ ]` | `[ ]` | `[Alto/Medio/Bajo]` |
| `R-03` | Pérdida, alteración o indisponibilidad de PII | `[p. ej., denegación de servicio, decisiones erróneas]` | `[ ]` | `[ ]` | `[Alto/Medio/Bajo]` |
| `R-04` | `[otro riesgo específico, p. ej., sesgo algorítmico o transferencia sin garantías]` | `[consecuencia]` | `[ ]` | `[ ]` | `[Alto/Medio/Bajo]` |
| `R-05` | `[otro riesgo específico]` | `[consecuencia]` | `[ ]` | `[ ]` | `[Alto/Medio/Bajo]` |

### Sección D: Medidas mitigadoras y evaluación de riesgo residual (`6.1.3`)

| **ID Riesgo** | **Controles y medidas mitigadoras previstas (`A.1` / `A.3`)** | **Responsable de implementación** | **Fecha límite** | **Impacto residual** | **Probabilidad residual** | **Riesgo residual** |
| --- | --- | --- | --- | --- | --- | --- |
| `R-01` | `[p. ej., cifrado, MFA, control de acceso A.3.8–A.3.9, seudonimización]` | `[cargo]` | `[DD-MM-AAAA]` | `[ ]` | `[ ]` | `[Bajo/Medio/Alto]` |
| `R-02` | `[p. ej., minimización en formularios, bloqueo de campos opcionales]` | `[cargo]` | `[DD-MM-AAAA]` | `[ ]` | `[ ]` | `[Bajo/Medio/Alto]` |
| `R-03` | `[p. ej., copias de respaldo A.3.24, controles de integridad]` | `[cargo]` | `[DD-MM-AAAA]` | `[ ]` | `[ ]` | `[Bajo/Medio/Alto]` |
| `R-04` | `[medidas]` | `[cargo]` | `[DD-MM-AAAA]` | `[ ]` | `[ ]` | `[Bajo/Medio/Alto]` |
| `R-05` | `[medidas]` | `[cargo]` | `[DD-MM-AAAA]` | `[ ]` | `[ ]` | `[Bajo/Medio/Alto]` |

### Sección E: Dictamen del DPO, consulta previa y aprobación

| **Elemento del dictamen** | **Resultado / Registro** |
| --- | --- |
| Opinión del DPO / Responsable de Privacidad: | `[Favorable / Favorable con condiciones / Desfavorable — adjuntar observaciones]` |
| ¿Riesgo residual sigue siendo alto? | `[ ] Sí (requiere consulta previa a autoridad supervisora)   [ ] No` |
| Referencia de consulta a autoridad supervisora (si aplica): | `[número de expediente, fecha y resolución o "No aplica"]` |
| Decisión final de aprobación (`6.1.3 g`): | `[ ] Aprobado   [ ] Aprobado con plan de acción   [ ] Rechazado` |
| Próxima fecha de revisión programada (`8.2`): | `[DD-MM-AAAA]` |

| **Rol** | **Nombre y cargo** | **Fecha** | **Firma** |
| --- | --- | --- | --- |
| Evaluador / Propietario del tratamiento | `[nombre y cargo]` | `[DD-MM-AAAA]` | `_________________________` |
| DPO / Responsable de Privacidad | `[nombre y cargo]` | `[DD-MM-AAAA]` | `_________________________` |
| Aprobador / Propietario del riesgo | `[nombre y cargo]` | `[DD-MM-AAAA]` | `_________________________` |

---
> **Pie de página:** `Procedimiento y Formulario de Evaluación de Impacto en la Privacidad (EIPD / DPIA)` | `ver. [versión] del [fecha]` | `Página [X] de [Y]`
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Inserte aquí el logotipo oficial de la organización.
[^c2]: **Marco Marquez:** Esta plantilla implementa **ISO/IEC 27701:2025, control A.1.2.6** (guía `B.1.2.6`) y la evaluación de riesgos de privacidad de **6.1.2** y **8.2**.
[^c3]: **Marco Marquez:** Asigne un identificador único conforme al procedimiento de control documental del PIMS (`7.5.2`).
[^c4]: **Marco Marquez:** Indique la denominación oficial de la organización Responsable del tratamiento.
[^c5]: **Marco Marquez:** Es obligatorio ejecutar la EIPD/DPIA antes de iniciar tratamientos con datos biométricos, salud, perfilamiento automatizado o vigilancia sistemática (A.1.2.6).
[^c6]: **Marco Marquez:** Describa el flujo completo de datos (recolección, almacenamiento, uso, cesión y eliminación) y los activos tecnológicos involucrados.
[^c7]: **Marco Marquez:** Justifique la base legal, minimización de datos (A.1.4.3) y proporcionalidad frente a la finalidad declarada.
[^c8]: **Marco Marquez:** Evalúe amenazas sobre confidencialidad, integridad y disponibilidad considerando el daño potencial a los titulares.
[^c9]: **Marco Marquez:** Defina controles técnicos y organizativos para reducir el riesgo residual a un nivel aceptable.
[^c10]: **Marco Marquez:** Recabe el dictamen formal del DPO; si el riesgo residual sigue siendo alto, evalúe consulta previa a la autoridad de control.
