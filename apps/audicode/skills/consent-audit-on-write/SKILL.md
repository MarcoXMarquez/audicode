---
name: consent-audit-on-write
description: "Compuerta transaccional de auditoría en tiempo real (< 5 ms) que valida datos cruzando Procesos, Activos, Documentos y Consentimientos antes de persistir."
status: published
category: ISO/IEC 27701:2025
---

# SK-C06: Compuerta Transaccional de Auditoría en Tiempo Real (Audit-on-Write)

Ejecuta el chequeo determinista de las 18 reglas de auditoría en el momento exacto en que un consentimiento es creado, actualizado o importado en el PIMS, devolviendo de inmediato un dictamen estructurado (`CONFORME`, `OBSERVADO`, `BLOQUEADO`).

## 1. Comportamiento Operativo
- Cruza el consentimiento contra los procesos registrados (`ce_processes`), activos de información (`ce_assets`) y vigencia documental (`ce_documents`).
- Si se detecta un error crítico (ej. hash inválido, menor de edad sin tutor, aviso borrador), dictamina `BLOQUEADO` e impide operaciones irregulares.
- Añade el badge de auditoría en `observations` (ej. `[AUDIT:CONFORME:0F]`) y escribe en `ce_consent_history`.

## Plantillas ISO/IEC 27701:2025 Vinculadas

- `#01` Política del PIMS
- `#02` Plan de Proyecto e Implementación (15 pasos)
- `#15` Declaración de Aplicabilidad (SoA ISO/IEC 27701:2025)
