# Diagrama del proceso de implementación de la norma ISO/IEC 27701:2025

> **Marco normativo:** ISO/IEC 27701:2025 (2.ª edición) — Sistema de Gestión de Información de Privacidad (PIMS / SGIP) autónomo.  
> **Nota:** Este diagrama muestra la secuencia lógica de implementación y certificación de un PIMS bajo ISO/IEC 27701:2025, considerando el ciclo Planificar-Hacer-Verificar-Actuar (PDCA), la separación de roles (*PII Controller*, *Joint PII Controller* y *PII Processor*), el Registro de Actividades de Tratamiento (ROPA), la Evaluación de Impacto en la Privacidad (DPIA) y el Anexo A (`A.1`, `A.2` y `A.3`).

---

## 1. Procesos transversales continuos

A lo largo de los pasos 2 al 18 operan en paralelo dos procesos continuos representados como barras transversales en el diagrama:

- **Barra lateral izquierda (bidireccional `↔` con los pasos 2 al 18):** Comunicación interna y externa (`7.4`) con las partes interesadas relevantes (`4.2`), incluidos los titulares de PII (*PII principals*), autoridades de supervisión, clientes, encargados y subencargados + registros de comunicación.
- **Barra lateral derecha (recibe `→` las salidas documentales de los pasos 2 al 18 y alimenta `→` al paso 16 «Revisión por parte de la dirección»):** Supervisión, medición, análisis y evaluación del desempeño de privacidad (`9.1`) + registros de resultados.

---

## 2. Fases y pasos del proceso de implementación

1. **Obtener el apoyo y compromiso de la alta dirección (`5.1`)** *(obligatorio; paso inicial)*
2. **Crear el proyecto de implementación del PIMS (no obligatorio)** *(opcional)*
   - Salidas: `Plan del proyecto PIMS (no obligatorio)` → `Presupuesto; Asignación de recursos (7.1)`
3. **Analizar el contexto, cambio climático y determinar roles PIMS (`4.1`)**
   - Salidas: `Matriz de contexto (cuestiones externas/internas), evaluación obligatoria del cambio climático y determinación de rol(es): PII Controller / Joint PII Controller / PII Processor (con controles separados si aplica ambos)`
4. **Identificar partes interesadas y requisitos de privacidad (`4.2`, `A.3.13`)**
   - Salidas: `Lista de partes interesadas (incluidos titulares de PII, autoridades, clientes y subencargados) y requisitos legales, normativos y contractuales abordados en el PIMS`
5. **Definir el alcance del PIMS, Política de Privacidad, roles y objetivos (`4.3`, `5.2`, `5.3`, `6.2`)**
   - Salidas: `Documento sobre el alcance del PIMS (incluyendo tratamiento de PII) + Política de Privacidad` → `Roles y responsabilidades (DPO/responsables) + Objetivos de privacidad`
6. **Implementar procedimientos de apoyo y control documental (`7.5`, `A.3.5`, `A.3.14`)**
   - Salidas: `Procedimiento para control de documentos y registros PIMS`, `Procedimiento de auditoría interna`, `Procedimiento para medidas correctivas (10.2)`
7. **Elaborar el inventario y Registro de Actividades de Tratamiento de PII — ROPA (`A.1.2.9`, `A.2.2.7`)**
   - Salidas: `Registro de actividades de tratamiento (ROPA) diferenciado por rol Controller / Processor, bases legales, finalidades y transferencias`
8. **Diseñar la metodología de evaluación y tratamiento de riesgos de privacidad (`6.1.2`, `6.1.3`)**
   - Salidas: `Metodología de evaluación de riesgos de privacidad` → `Criterios de aceptación y evaluación de riesgos (impacto a la organización y a los titulares de PII)`
9. **Realizar la evaluación de riesgos de privacidad y la DPIA (`6.1.2`, `8.2`, `A.1.2.6`)**
   - Salidas: `Evaluación de riesgos de privacidad` → `Evaluación de Impacto en la Privacidad (DPIA) para tratamientos nuevos o de alto riesgo` → `Informe de evaluación y tratamiento de riesgos`
10. **Seleccionar controles del Anexo A (`A.1`, `A.2`, `A.3`) y emitir la Declaración de Aplicabilidad (`6.1.3 d)–e)`)**
    - Salidas: `Declaración de Aplicabilidad (SoA) del PIMS`:
      - `Tabla A.1`: Controles para *PII Controllers* (condiciones de tratamiento, obligaciones hacia titulares, privacidad desde el diseño/por defecto, compartición y transferencias)
      - `Tabla A.2`: Controles para *PII Processors* (instrucciones del cliente, apoyo a derechos, retorno/eliminación, subencargados)
      - `Tabla A.3`: Controles de seguridad de la información para el tratamiento de PII (`A.3.3`–`A.3.31`) + Programa de seguridad de la información (`6.1.3 c)`)
11. **Aprobar el Plan de Tratamiento de Riesgos y aceptar riesgos residuales (`6.1.3 f)–g)`)**
    - Salidas: `Plan de tratamiento de riesgos de privacidad` → `Aprobación y aceptación formal de riesgos residuales por los propietarios de riesgos`
12. **Implementar controles PIMS, derechos de titulares y respuesta a incidentes/brechas (`8.1`, `8.3`, `A.1`–`A.3`)**
    - Salidas: `Registros de implementación de controles, gestión de consentimientos/solicitudes de titulares de PII y simulacros/respuesta a brechas de PII`
13. **Ejecutar el programa de competencia y concienciación en privacidad (`7.2`, `7.3`, `A.3.17`)**
    - Salidas: `Plan de capacitación y concienciación PIMS + Matriz de competencias y registros de capacitación`
14. **Operar el PIMS de forma continua (`8.1`–`8.3`)**
    - Salidas: `Registros operativos del PIMS, revisiones de contratos con encargados/subencargados y controles de transferencia`
15. **Realizar auditoría interna del PIMS (`9.2`, `A.3.15`)**
    - Salidas: `Programa e Informe de auditoría interna` → `No conformidades y medidas correctivas (10.2)`
16. **Revisión por parte de la dirección (`9.3.1–9.3.3`)** *(recibe entrada directa desde «Supervisión y medición `9.1`»)*
    - Salidas: `Minutas de revisión por parte de la dirección (entradas 9.3.2 a)–e) y decisiones de salida 9.3.3 para mejora continua 10.1)`

### Fase de certificación *(Obligatorio solamente para organizaciones que buscan la certificación ISO/IEC 27701:2025)*

17. **Fase 1 de auditoría de certificación (Revisión de la documentación del PIMS)**
    - Salidas: `Informe de auditoría Fase 1` → `Medidas correctivas (10.2)`
18. **Fase 2 de auditoría de certificación (Auditoría principal de implementación y eficacia)**
    - Salidas: `Informe de auditoría Fase 2` → `Medidas correctivas (10.2)` → `Emisión del certificado ISO/IEC 27701:2025 (como PII Controller y/o PII Processor)`

---

## 3. Tabla de documentos, registros y plantillas referenciados

| Paso | Actividad del diagrama | Cláusula / Anexo | Carácter | Documentos / registros de salida |
| --- | --- | --- | --- | --- |
| 1 | Obtener el apoyo de la dirección | `5.1` | Obligatorio | Acta de compromiso / mandato de la alta dirección |
| 2 | Crear el proyecto (no obligatorio) | `5.3`, `7.1` | No obligatorio | Plan del proyecto PIMS; Presupuesto; Asignación de recursos |
| 3 | Analizar contexto, cambio climático y roles PIMS | `4.1` | Obligatorio | Matriz de contexto, evaluación de cambio climático y determinación de roles (*Controller* / *Joint Controller* / *Processor*) |
| 4 | Identificar partes interesadas y requisitos | `4.2`, `A.3.13` | Obligatorio | Lista de requisitos legales de privacidad y partes interesadas (incluidos titulares de PII y columna de abordaje en el PIMS) |
| 5 | Definir alcance, Política de Privacidad y objetivos | `4.3`, `5.2`, `5.3`, `6.2` | Obligatorio | Documento sobre el alcance del PIMS (incl. tratamiento de PII); Política de Privacidad; Objetivos de privacidad |
| 6 | Implementar procedimientos de apoyo | `7.5`, `9.2`, `10.2`, `A.3.5`, `A.3.14` | Obligatorio (documentos según `7.5.1 b)`) | Procedimiento de control de documentos y registros; Procedimiento de auditoría interna; Procedimiento de medidas correctivas (`10.2`) |
| 7 | Elaborar el Registro de Actividades de Tratamiento (ROPA) | `A.1.2.9`, `A.2.2.7` | Obligatorio (si aplica el control) | Registro de Actividades de Tratamiento (ROPA) por rol *Controller* / *Processor* |
| 8 | Diseñar metodología de riesgos de privacidad | `6.1.2`, `6.1.3` | Obligatorio | Metodología de evaluación y tratamiento de riesgos de privacidad; Criterios de aceptación |
| 9 | Realizar evaluación de riesgos de privacidad y DPIA | `6.1.2`, `8.2`, `A.1.2.6` | Obligatorio | Evaluación de riesgos de privacidad; DPIA; Informe de evaluación y tratamiento |
| 10 | Desarrollar perfil de controles Anexo A y SoA | `6.1.3 c)–e)`, `Anexo A` | Obligatorio | Declaración de Aplicabilidad (SoA) con `A.1` (*Controller*), `A.2` (*Processor*) y `A.3` (Seguridad de PII) |
| 11 | Aceptar riesgos residuales y plan de tratamiento | `6.1.3 f)–g)` | Obligatorio | Plan de tratamiento de riesgos de privacidad; Aceptación formal de riesgos residuales |
| 12 | Implementar controles requeridos | `8.1`, `8.3`, `Anexo A` | Obligatorio | Registros de implementación, contratos DPA, avisos de privacidad y gestión de solicitudes/incidentes |
| 13 | Realizar capacitación y concienciación | `7.2`, `7.3`, `A.3.17` | Obligatorio | Plan de capacitación y concienciación PIMS; Registros de competencia y asistencia |
| 14 | Operar el PIMS | `8.1`–`8.3` | Obligatorio | Registros operativos del PIMS y evidencias de cumplimiento |
| 15 | Realizar auditoría interna | `9.2`, `A.3.15` | Obligatorio | Programa e Informe de auditoría interna; Medidas correctivas (`10.2`) |
| 16 | Revisión por parte de la dirección | `9.3.1`–`9.3.3`, `10.1` | Obligatorio | Minutas de revisión por parte de la dirección (entradas `a)–e)` y salidas `9.3.3`) |
| 17 | Fase 1 de auditoría de certificación | Certificación | Obligatorio solo para certificación | Informe de auditoría Fase 1; Medidas correctivas (`10.2`) |
| 18 | Fase 2 de auditoría de certificación | Certificación | Obligatorio solo para certificación | Informe de auditoría Fase 2; Medidas correctivas (`10.2`) |
| Transversal (izq.) | Comunicación interna y externa | `7.4` | Continuo (pasos 2–18) | Registros de comunicación con partes interesadas |
| Transversal (der.) | Supervisión, medición, análisis y evaluación | `9.1` | Continuo (pasos 2–18) | Registros de indicadores y desempeño del PIMS |

---

## 4. Diagrama de flujo (Mermaid)

```mermaid
flowchart TD
    classDef required fill:#2E6F95,stroke:#1B435D,color:#FFFFFF;
    classDef optional fill:#D9D9D9,stroke:#595959,color:#111111;
    classDef transversal fill:#1F5673,stroke:#123345,color:#FFFFFF;
    classDef rolebox fill:#3A7CA5,stroke:#1B435D,color:#FFFFFF;

    COM["Comunicación con partes interesadas 7.4: titulares de PII, autoridades, clientes y subencargados"]:::transversal
    SUP["Supervisión, medición, análisis y evaluación del desempeño PIMS 9.1 + registros"]:::transversal

    S1["1. Obtener el apoyo de la alta dirección 5.1"]:::required
    S2["2. Crear el proyecto PIMS - no obligatorio 5.3, 7.1"]:::optional
    S3["3. Contexto, cambio climático y roles PIMS 4.1"]:::required
    S4["4. Partes interesadas, titulares de PII y requisitos 4.2, A.3.13"]:::required
    S5["5. Alcance del PIMS incl. PII, Política de Privacidad y objetivos 4.3, 5.2, 6.2"]:::required
    S6["6. Procedimientos de apoyo 7.5, 9.2, 10.2, A.3.5, A.3.14"]:::required
    S7["7. Registro de Actividades de Tratamiento ROPA A.1.2.9 / A.2.2.7"]:::required
    S8["8. Metodología y criterios de riesgo de privacidad 6.1.2"]:::required
    S9["9. Evaluación de riesgos de privacidad y DPIA 6.1.2, 8.2, A.1.2.6"]:::required

    subgraph ANEXOA ["10. Selección de controles por rol y Declaración de Aplicabilidad 6.1.3 c)-e)"]
        direction LR
        R_CTRL["Rol PII Controller / Joint Controller: Tabla A.1"]:::rolebox
        R_PROC["Rol PII Processor: Tabla A.2"]:::rolebox
        R_SEC["Seguridad de PII ambos roles: Tabla A.3 + Prog. Seguridad"]:::rolebox
        D10["Declaración de Aplicabilidad SoA del PIMS"]:::required
        R_CTRL --> D10
        R_PROC --> D10
        R_SEC --> D10
    end

    S11["11. Plan de tratamiento de riesgos y aceptación residual 6.1.3 f)-g)"]:::required
    S12["12. Implementar controles PIMS, derechos de titulares y respuesta a brechas 8.1, 8.3"]:::required
    S13["13. Plan de capacitación y concienciación en privacidad 7.2, 7.3, A.3.17"]:::required
    S14["14. Operar el PIMS 8.1-8.3"]:::required
    S15["15. Auditoría interna 9.2, A.3.15 y medidas correctivas 10.2"]:::required
    S16["16. Revisión por parte de la dirección 9.3.1-9.3.3 y mejora continua 10.1"]:::required

    subgraph CERT ["Obligatorio solamente para organizaciones que buscan la certificación ISO/IEC 27701:2025"]
        direction TB
        S17["17. Fase 1 de auditoría de certificación - Revisión documental"]:::required
        S18["18. Fase 2 de auditoría de certificación - Auditoría principal"]:::required
        D17["Informe Fase 1 + Medidas correctivas 10.2"]:::required
        D18["Informe Fase 2 + Medidas correctivas 10.2 + Certificado PIMS"]:::required
        S17 --> D17
        S18 --> D18
    end

    D2["Plan del proyecto PIMS + Presupuesto y recursos"]:::optional
    D3["Matriz de contexto, cambio climático y roles Controller/Processor"]:::required
    D4["Lista de requisitos de privacidad y partes interesadas"]:::required
    D5["Alcance del PIMS + Política de Privacidad + Objetivos"]:::required
    D6["Procedimientos control documental, auditoría, medidas correctivas"]:::optional
    D7["ROPA por rol Controller / Processor"]:::required
    D8["Metodología y criterios de aceptación de riesgo de privacidad"]:::required
    D9["Informe de evaluación de riesgos + DPIA"]:::required
    D11["Plan de tratamiento de riesgos + Aceptación residual"]:::required
    D12["Registros de implementación y contratos DPA"]:::required
    D13["Matriz de competencias y calendario de concienciación"]:::required
    D14["Registros operativos del PIMS"]:::required
    D15["Informe de auditoría interna + Medidas correctivas 10.2"]:::required
    D16["Minutas de revisión por la dirección 9.3.3"]:::required

    %% Flujo principal secuencial
    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9 --> ANEXOA --> S11 --> S12 --> S13 --> S14 --> S15 --> S16 --> S17 --> S18

    %% Salidas documentales hacia Supervisión y medición
    S2 --> D2 --> SUP
    S3 --> D3 --> SUP
    S4 --> D4 --> SUP
    S5 --> D5 --> SUP
    S6 --> D6 --> SUP
    S7 --> D7 --> SUP
    S8 --> D8 --> SUP
    S9 --> D9 --> SUP
    D10 --> SUP
    S11 --> D11 --> SUP
    S12 --> D12 --> SUP
    S13 --> D13 --> SUP
    S14 --> D14 --> SUP
    S15 --> D15 --> SUP
    S16 --> D16 --> SUP
    D17 --> SUP
    D18 --> SUP

    %% Retroalimentación a Revisión por la dirección
    SUP --> S16

    %% Comunicación bidireccional con partes interesadas (pasos 2 a 18)
    COM <--> S2
    COM <--> S3
    COM <--> S4
    COM <--> S5
    COM <--> S6
    COM <--> S7
    COM <--> S8
    COM <--> S9
    COM <--> ANEXOA
    COM <--> S11
    COM <--> S12
    COM <--> S13
    COM <--> S14
    COM <--> S15
    COM <--> S16
    COM <--> S17
    COM <--> S18
```

---
> **Pie de página:** `Diagrama del proceso de implementación de la norma ISO/IEC 27701:2025` | `ver. [versión] del [fecha]` | `Página X de Y`  
> *Plantilla PIMS adaptada a ISO/IEC 27701:2025 (2.ª edición).*

---

## Notas y comentarios de la plantilla

[^c1]: **Marco Marquez:** Esta guía visual resume la secuencia recomendada de implementación del PIMS según ISO/IEC 27701:2025 (2.ª edición).
[^c2]: **Marco Marquez:** Paso crítico de arranque: definir si la organización actúa como PII Controller, PII Processor o ambos roles.
[^c3]: **Marco Marquez:** Incluye la metodología y evaluación de riesgos (doble impacto: organización y titulares), programa de seguridad y Declaración de Aplicabilidad (SoA).
[^c4]: **Marco Marquez:** Cada paso del diagrama se corresponde directamente con las carpetas 00_ a 12_ del paquete de plantillas PIMS.
[^c5]: **Marco Marquez:** La auditoría interna y la revisión por la dirección son requisitos obligatorios previos a cualquier auditoría de certificación.
[^c6]: **Marco Marquez:** Las actividades de esta fase aplican únicamente cuando la organización busca la certificación acreditada ISO/IEC 27701:2025.
