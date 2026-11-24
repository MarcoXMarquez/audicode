# Diagrama del proceso de implementación de la norma ISO 27001:2013

> **Fuente:** `Diagram_of_ISO_27001_2013_Implementation_Process_ES.pdf` *(27001 Academy)*  
> **Nota:** Este diagrama muestra los pasos para la implementación y certificación de ISO 27001 (revisión 2013); no muestra el ciclo Planificar-Hacer-Verificar-Actuar (PDCA) en forma completa.  
> *Para conocer más sobre ISO 27001 haga clic aquí.*

---

## 1. Procesos transversales continuos

A lo largo de los pasos 2 al 16 operan en paralelo dos procesos continuos representados como barras verticales a ambos lados del flujo:

- **Barra lateral izquierda (bidireccional `↔` con los pasos 2 al 16):** Comunicación con las partes interesadas + registros de comunicación
- **Barra lateral derecha (recibe `→` los documentos/registros generados en los pasos 2 al 16 y alimenta `→` al paso 14 «Revisión por parte de la dirección»):** Supervisión y medición + registros de resultados

---

## 2. Fases y pasos del proceso de implementación

1. **Obtener el apoyo de la dirección** *(obligatorio; paso inicial fuera de las barras transversales)*
2. **Crear el proyecto (no obligatorio)** *(opcional — bloque gris)*
   - Salidas: `Plan del proyecto (no obligatorio)` *(opcional — documento gris)* → `Presupuesto; Plan de Recursos Humanos`
3. **Identificar requerimientos**
   - Salidas: `Listado de partes interesadas, requerimientos legales, normativos y contractuales`
4. **Definir alcance, intención de la dirección, responsabilidades**
   - Salidas: `Política de seguridad de la información + documento del alcance` → `Objetivos de la seguridad de la información`
5. **Implementar procedimientos de ayuda**
   - Salidas: `Procedimientos para control de documentos, auditoría interna, medidas correctivas (no obligatorio)` *(opcional — documentos grises)*
6. **Diseñar el proceso de evaluación y tratamiento de riesgos**
   - Salidas: `Metodología de evaluación de riesgo` → `Criterios de aceptabilidad de riesgos`
7. **Realizar evaluación y tratamiento de riesgos**
   - Salidas: `Tabla de evaluación de riesgos` → `Tabla tratamiento riesgo` → `Informe de evaluación y tratamiento de riesgos`
8. **Desarrollar perfil de seguridad para la empresa**
   - Salidas: `Declaración de aplicabilidad`
9. **Aceptar riesgos residuales y desarrollar un plan para implementación de control**
   - Salidas: `Plan de tratamiento de riesgos` → `Aceptación de riesgos residuales`
10. **Implementar todos los controles requeridos**
    - Salidas: `Registros de implementación`
11. **Realizar programas de capacitación y concienciación**
    - Salidas: `Registros de capacitación`
12. **Operar el SGSI**
    - Salidas: `Diversos registros requeridos por documentación del SGSI`
13. **Realizar auditoría interna**
    - Salidas: `Informe de auditoría interna` → `Medidas correctivas`
14. **Revisión por parte de la dirección** *(recibe además entrada directa desde «Supervisión y medición + registros de resultados»)*
    - Salidas: `Minutas de revisión por parte de la dirección`

### Fase de certificación *(Obligatorio solamente para empresas que buscan la certificación)*

15. **Fase 1 de auditoría de certificación (Revisión de la documentación)**
    - Salidas: `Fase 1 del informe de auditoría` → `Medidas correctivas`
16. **Fase 2 de auditoría de certificación (Auditoría principal)**
    - Salidas: `Fase 2 del informe de auditoría` → `Medidas correctivas`

---

## 3. Tabla de documentos, registros y plantillas referenciados

| Paso | Actividad del diagrama | Carácter | Documentos / registros de salida en el diagrama |
| --- | --- | --- | --- |
| 1 | Obtener el apoyo de la dirección | Obligatorio | — |
| 2 | Crear el proyecto (no obligatorio) | No obligatorio | Plan del proyecto (no obligatorio); Presupuesto; Plan de Recursos Humanos |
| 3 | Identificar requerimientos | Obligatorio | Listado de partes interesadas, requerimientos legales, normativos y contractuales |
| 4 | Definir alcance, intención de la dirección, responsabilidades | Obligatorio | Política de seguridad de la información + documento del alcance; Objetivos de la seguridad de la información |
| 5 | Implementar procedimientos de ayuda | Obligatorio (documentos no obligatorios) | Procedimientos para control de documentos, auditoría interna, medidas correctivas (no obligatorio) |
| 6 | Diseñar el proceso de evaluación y tratamiento de riesgos | Obligatorio | Metodología de evaluación de riesgo; Criterios de aceptabilidad de riesgos |
| 7 | Realizar evaluación y tratamiento de riesgos | Obligatorio | Tabla de evaluación de riesgos; Tabla tratamiento riesgo; Informe de evaluación y tratamiento de riesgos |
| 8 | Desarrollar perfil de seguridad para la empresa | Obligatorio | Declaración de aplicabilidad |
| 9 | Aceptar riesgos residuales y desarrollar un plan para implementación de control | Obligatorio | Plan de tratamiento de riesgos; Aceptación de riesgos residuales |
| 10 | Implementar todos los controles requeridos | Obligatorio | Registros de implementación |
| 11 | Realizar programas de capacitación y concienciación | Obligatorio | Registros de capacitación |
| 12 | Operar el SGSI | Obligatorio | Diversos registros requeridos por documentación del SGSI |
| 13 | Realizar auditoría interna | Obligatorio | Informe de auditoría interna; Medidas correctivas |
| 14 | Revisión por parte de la dirección | Obligatorio | Minutas de revisión por parte de la dirección |
| 15 | Fase 1 de auditoría de certificación (Revisión de la documentación) | Obligatorio solo para certificación | Fase 1 del informe de auditoría; Medidas correctivas |
| 16 | Fase 2 de auditoría de certificación (Auditoría principal) | Obligatorio solo para certificación | Fase 2 del informe de auditoría; Medidas correctivas |
| Transversal (izq.) | Comunicación con las partes interesadas | Continuo (pasos 2–16) | Registros de comunicación |
| Transversal (der.) | Supervisión y medición | Continuo (pasos 2–16) | Registros de resultados |

---

## 4. Diagrama de flujo (Mermaid)

```mermaid
flowchart TD
    classDef required fill:#4A86C5,stroke:#2B547E,color:#FFFFFF;
    classDef optional fill:#D9D9D9,stroke:#595959,color:#111111;
    classDef transversal fill:#3B76B5,stroke:#2B547E,color:#FFFFFF;

    COM["Comunicación con las partes interesadas + registros de comunicación"]:::transversal
    SUP["Supervisión y medición + registros de resultados"]:::transversal

    S1["1. Obtener el apoyo de la dirección"]:::required
    S2["2. Crear el proyecto (no obligatorio)"]:::optional
    S3["3. Identificar requerimientos"]:::required
    S4["4. Definir alcance, intención de la dirección, responsabilidades"]:::required
    S5["5. Implementar procedimientos de ayuda"]:::required
    S6["6. Diseñar el proceso de evaluación y tratamiento de riesgos"]:::required
    S7["7. Realizar evaluación y tratamiento de riesgos"]:::required
    S8["8. Desarrollar perfil de seguridad para la empresa"]:::required
    S9["9. Aceptar riesgos residuales y desarrollar un plan para implementación de control"]:::required
    S10["10. Implementar todos los controles requeridos"]:::required
    S11["11. Realizar programas de capacitación y concienciación"]:::required
    S12["12. Operar el SGSI"]:::required
    S13["13. Realizar auditoría interna"]:::required
    S14["14. Revisión por parte de la dirección"]:::required

    subgraph CERT ["Obligatorio solamente para empresas que buscan la certificación"]
        direction TB
        S15["15. Fase 1 de auditoría de certificación (Revisión de la documentación)"]:::required
        S16["16. Fase 2 de auditoría de certificación (Auditoría principal)"]:::required
        D15a["Fase 1 del informe de auditoría"]:::required
        D15b["Medidas correctivas"]:::required
        D16a["Fase 2 del informe de auditoría"]:::required
        D16b["Medidas correctivas"]:::required
    end

    D2a["Plan del proyecto (no obligatorio)"]:::optional
    D2b["Presupuesto; Plan de Recursos Humanos"]:::required
    D3["Listado de partes interesadas, requerimientos legales, normativos y contractuales"]:::required
    D4a["Política de seguridad de la información + documento del alcance"]:::required
    D4b["Objetivos de la seguridad de la información"]:::required
    D5["Procedimientos para control de documentos, auditoría interna, medidas correctivas (no obligatorio)"]:::optional
    D6a["Metodología de evaluación de riesgo"]:::required
    D6b["Criterios de aceptabilidad de riesgos"]:::required
    D7a["Tabla de evaluación de riesgos"]:::required
    D7b["Tabla tratamiento riesgo"]:::required
    D7c["Informe de evaluación y tratamiento de riesgos"]:::required
    D8["Declaración de aplicabilidad"]:::required
    D9a["Plan de tratamiento de riesgos"]:::required
    D9b["Aceptación de riesgos residuales"]:::required
    D10["Registros de implementación"]:::required
    D11["Registros de capacitación"]:::required
    D12["Diversos registros requeridos por documentación del SGSI"]:::required
    D13a["Informe de auditoría interna"]:::required
    D13b["Medidas correctivas"]:::required
    D14["Minutas de revisión por parte de la dirección"]:::required

    %% Flujo principal secuencial
    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9 --> S10 --> S11 --> S12 --> S13 --> S14 --> S15 --> S16

    %% Salidas documentales y conexión a Supervisión y medición
    S2 --> D2a --> D2b --> SUP
    S3 --> D3 --> SUP
    S4 --> D4a --> D4b --> SUP
    S5 --> D5 --> SUP
    S6 --> D6a --> D6b --> SUP
    S7 --> D7a --> D7b --> D7c --> SUP
    S8 --> D8 --> SUP
    S9 --> D9a --> D9b --> SUP
    S10 --> D10 --> SUP
    S11 --> D11 --> SUP
    S12 --> D12 --> SUP
    S13 --> D13a --> D13b --> SUP
    S14 --> D14 --> SUP
    S15 --> D15a --> D15b --> SUP
    S16 --> D16a --> D16b --> SUP

    %% Retroalimentación de Supervisión y medición hacia Revisión por parte de la dirección
    SUP --> S14

    %% Comunicación bidireccional con partes interesadas (pasos 2 a 16)
    COM <--> S2
    COM <--> S3
    COM <--> S4
    COM <--> S5
    COM <--> S6
    COM <--> S7
    COM <--> S8
    COM <--> S9
    COM <--> S10
    COM <--> S11
    COM <--> S12
    COM <--> S13
    COM <--> S14
    COM <--> S15
    COM <--> S16
```

---

> *Cortesía de 27001Academy — [www.iso27001standard.com](http://www.iso27001standard.com)*  
> *Copyright ©2013 EPPS Services Ltd.*
