---
name: consent-ledger-auditor
description: "Auditoría masiva del registro probatorio de consentimientos (Consent Ledger) y trazabilidad de cambios (ISO/IEC 27701 A.1.2.5, A.1.3.5 y R-002, R-003, R-008, R-017)."
status: published
category: ISO/IEC 27701:2025
---

# SK-C03: Auditor del Libro Mayor de Consentimientos (Consent Ledger)

Audita el inventario masivo de consentimientos (hoja 'Plantilla' de `consent_template.xlsx` o tabla `ce_consents`), verificando coherencia de estados, vencimientos, revocaciones y ausencia de duplicados contradictorios.

## 1. Controles Clave
- **R-002**: Identificación de consentimientos vencidos que aún figuran como 'Otorgado' (O).
- **R-003**: Detección de estados 'Revocado' (R) sin fecha o motivo documentado.
- **R-008**: Detección de duplicados contradictorios (mismo titular con estado 'O' y 'N' simultáneo para el mismo proceso).
- **R-017**: Comprobación de que toda transición a 'N' o 'R' cuenta con entrada en la bitácora de Historial.

## Plantillas ISO/IEC 27701:2025 Vinculadas

- `#01` Política del PIMS
- `#02` Plan de Proyecto e Implementación (15 pasos)
- `#15` Declaración de Aplicabilidad (SoA ISO/IEC 27701:2025)
