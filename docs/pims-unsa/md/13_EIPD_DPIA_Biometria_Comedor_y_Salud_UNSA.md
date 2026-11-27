# Evaluación de Impacto en la Protección de Datos (EIPD / DPIA) — UNSA

> Cumplimiento de ISO/IEC 27701:2025 Cláusula A.1.2.6 y D.S. N.° 016-2024-JUS.

## EIPD-01: Control Biométrico de Asistencia en Comedor Universitario (M2)

- Activo PII: Base de Datos Biométrica del Comedor Universitario (06.04 DBU).
- Necesidad y proporcionalidad: La autenticación biométrica reduce suplantaciones en entrega de raciones subvencionadas, pero exige alternativa no biométrica (carné universitario) para garantizar libertad de consentimiento.
- Riesgos a titulares: Compromiso irreversible de plantillas dactilares/faciales y exclusión alimentaria ante rechazo biométrico.
- Mitigación: Consentimiento expreso por escrito (Ley 29733 Art. 13.5), cifrado AES-256 de plantillas, hash SHA-256 de evidencia y purga semestral.

## EIPD-02: Historias Clínicas y Evaluación Psicopedagógica en Bienestar (M2)

- Activo PII: Sistema de Salud y Psicopedagogía Universitaria (06.04.03).
- Necesidad y proporcionalidad: Atención médica preventiva anual, seguimiento de discapacidad y prevención de hostigamiento sexual.
- Riesgos a titulares: Divulgación indebida de diagnósticos médicos sensibles.
- Mitigación: Secreto médico profesional, segregación lógica de historias clínicas (A.3.9), control de acceso RBAC y retención 15 años según NTS MINSA.

## EIPD-03: Inscripción de Postulantes Menores de Edad en CEPRUNSA / Admisión (M1)

- Activo PII: Plataforma de Admisión y CEPRUNSA (06.03 Dirección de Admisión).
- Necesidad y proporcionalidad: Identificación del postulante menor de 18 años y verificación obligatoria de autorización de padre/tutor legal.
- Mitigación: Bloqueo automático R-007 si edad < 18 sin DNI del representante legal y aviso informativo claro.
