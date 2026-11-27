---
name: consent-process-determination
description: "Determinación explícita de si un proceso universitario requiere o no consentimiento del titular (ISO/IEC 27701:2025 A.1.2.3, A.1.2.4 y Ley 29733 Art. 12-14)."
status: published
category: ISO/IEC 27701:2025
---

# SK-C01: Determinación de Requerimiento de Consentimiento por Proceso

Esta skill determina de manera inequívoca y fundamentada si un proceso específico de la entidad requiere consentimiento previo del titular de datos personales (SÍ / NO), identificando la base legal aplicable y las excepciones previstas en la Ley N.° 29733.

## 1. Bases Normativas
- **ISO/IEC 27701:2025 Control A.1.2.3**: *Identify lawful basis* (Determinar y documentar la base legal pertinente).
- **ISO/IEC 27701:2025 Control A.1.2.4**: *Determine when and how consent is to be obtained*.
- **Ley N.° 29733 Art. 12 y 13**: Regla general del consentimiento libre, previo, expreso e informado.
- **Ley N.° 29733 Art. 14**: Excepciones legítimas al consentimiento (obligación legal, función pública, contrato esencial).

## 2. Árbol de Decisión
1. ¿El tratamiento es estrictamente necesario para cumplir una obligación legal universitaria (Ley 30220)?
   -> **NO requiere consentimiento**. Base legal: Art. 14 num. 1 Ley 29733 (ej. PROC-UNSA-01 Matrícula).
2. ¿El tratamiento involucra datos sensibles o biométricos para un servicio facultativo (Comedor)?
   -> **SÍ requiere consentimiento expreso por escrito**. Base legal: Art. 13.5 Ley 29733 (ej. PROC-UNSA-02).
3. ¿El tratamiento implica intermediación laboral o cesión de perfiles a terceros empleadores?
   -> **SÍ requiere consentimiento libre y previo**. Base legal: Art. 12 Ley 29733 (ej. PROC-UNSA-03).
4. ¿El tratamiento implica transferencia transfronteriza de datos personales?
   -> **SÍ requiere consentimiento expreso para transferencia**. Base legal: Art. 15 Ley 29733 (ej. PROC-UNSA-04).
5. ¿Postulantes escolares o menores de 18 años?
   -> **SÍ requiere consentimiento otorgado por padre/tutor legal** (Art. 27 Reglamento D.S. 003-2013-JUS; ej. PROC-UNSA-06).

## 3. Formato de Salida Obligatorio (JSON)
```json
{
  "process_code": "PROC-UNSA-02",
  "process_name": "Comedor Universitario y Control Nutricional Biométrico",
  "requiere_consentimiento": "SÍ",
  "base_legal": "Consentimiento libre, previo, expreso e informado (art. 12-13 Ley 29733)",
  "articulo_ley": "Art. 13.5 Ley N.° 29733",
  "cita_literal": "Proceso PROC-UNSA-02: Comedor Universitario y Control Nutricional Biométrico.",
  "conclusion": "El tratamiento requiere consentimiento expreso por tratarse de datos biométricos dactilares."
}
```

## Plantillas ISO/IEC 27701:2025 Vinculadas

- `#01` Política del PIMS
- `#02` Plan de Proyecto e Implementación (15 pasos)
- `#15` Declaración de Aplicabilidad (SoA ISO/IEC 27701:2025)
