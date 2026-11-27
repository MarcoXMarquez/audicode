# Registro de Brechas e Incidentes de Datos Personales (PII) — UNSA

> Gestión de incidentes dentro de las 48 horas según D.S. N.° 016-2024-JUS e ISO/IEC 27701:2025 A.3.12.

## INC-PIMS-2026-01: Envío erróneo de padrón socioeconómico en Bienestar (M2)

- Severidad: ALTA | Estado: Contenido | Afectados: 18 estudiantes becarios.
- Causa raíz: Adjunto equivocado en correo administrativo hacia unidad interna.
- Acción: Revocación de acceso en buzón receptor, cifrado obligatorio de padrones y notificación evaluada ante ODP.

## INC-PIMS-2026-02: Exposición temporal de enlace de CVs en Bolsa de Trabajo (M2)

- Severidad: MEDIA | Estado: Resuelto | Afectados: 12 egresados.
- Causa raíz: Permiso público en carpeta de almacenamiento temporal.
- Acción: Restricción RBAC inmediata, auditoría de logs de descarga y notificación a titulares.

## INC-PIMS-2026-03: Formulario web INFOUNSA sin SSL estricto en subdominio legacy (M4)

- Severidad: MEDIA | Estado: En remediación | Afectados: Tráfico de consultas.
- Acción: Renovación de certificado TLS y redirección HTTPS forzada por OTI (05.03).
