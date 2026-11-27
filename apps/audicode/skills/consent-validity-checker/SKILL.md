---
name: consent-validity-checker
description: "Auditoría de validez y legalidad del consentimiento individual recabado (Ley 29733 Art. 12-13, ISO/IEC 27701 A.1.2.4, prohibición de casillas premarcadas y menores de edad)."
status: published
category: ISO/IEC 27701:2025
---

# SK-C02: Verificador de Validez y Legalidad del Consentimiento Individual

Audita si un consentimiento recabado cumple con las condiciones de validez jurídica y técnica exigidas por la normativa de protección de datos personales.

## 1. Puntos de Control Obligatorios
- **R-001**: Finalidad determinada y no genérica (prohibido "fines varios").
- **R-004**: Evidencia íntegra (Hash criptográfico SHA-256 de 64 hex).
- **R-005**: Coherencia temporal (fecha de expiración posterior al otorgamiento).
- **R-007**: Acreditación de representación legal en caso de titulares menores de 18 años.
- **R-010**: Consentimiento expreso en datos biométricos.
- **R-011**: Prohibición de casillas premarcadas (opt-out).
- **R-012**: Prohibición de consentimiento agrupado o atado a términos y condiciones.
- **R-013**: Simetría en los canales de revocación.

## Plantillas ISO/IEC 27701:2025 Vinculadas

- `#01` Política del PIMS
- `#02` Plan de Proyecto e Implementación (15 pasos)
- `#15` Declaración de Aplicabilidad (SoA ISO/IEC 27701:2025)
