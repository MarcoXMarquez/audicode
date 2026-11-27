---
name: privacy-notice-reviewer
description: "Revisión forense de políticas y avisos de privacidad (ISO/IEC 27701 A.1.3.3, A.1.3.4 y Art. 18 Ley 29733) con verificación literal de citas."
status: published
category: ISO/IEC 27701:2025
---

# SK-C04: Revisor Forense de Políticas y Avisos de Privacidad

Inspecciona la redacción de avisos y políticas de privacidad verificando el cumplimiento de los 6 elementos mínimos exigidos por el Art. 18 de la Ley N.° 29733 y los controles A.1.3.3 / A.1.3.4 de ISO/IEC 27701:2025.

## 1. Elementos Mínimos Legales (Art. 18 Ley 29733)
1. Identidad y domicilio del titular del banco de datos personales o responsable.
2. Finalidad o finalidades determinadas y explícitas del tratamiento.
3. Destinatarios o categorías de destinatarios (en caso de cesión o transferencia).
4. Existencia del banco de datos personales y su registro oficial.
5. Carácter obligatorio o facultativo de la entrega de datos y consecuencias de la negativa.
6. Procedimiento para el ejercicio de los derechos ARCO (acceso, rectificación, cancelación, oposición).

## 2. Reglas de Validación
- **R-014**: Alerta si el documento carece de alguno de los 6 elementos.
- **R-018**: Bloquea el uso de avisos en estado 'Borrador' (B) u 'Obsoleto' (O).
- **Zero Certification**: Requiere cita literal exacta para cada elemento; en caso contrario califica como "Sin evidencia".

## Plantillas ISO/IEC 27701:2025 Vinculadas

- `#01` Política del PIMS
- `#02` Plan de Proyecto e Implementación (15 pasos)
- `#15` Declaración de Aplicabilidad (SoA ISO/IEC 27701:2025)
