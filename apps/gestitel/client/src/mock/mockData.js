// Datos sintéticos iniciales de la UNSA para el módulo de Consentimientos GESTITEL (PIMS)
export const initialConsents = [
  {
    id: "1",
    consent_code: "CONS-2026-UNSA-001",
    data_subject_id: "DNI-72849102",
    data_subject_name: "Valeria Sofía Quispe Mamani",
    email: "vquispem@unsa.edu.pe",
    phone: "+51 958 402 119",
    purpose: "Tratamiento de datos personales y biométricos para el acceso al Comedor Universitario y control nutricional 2026-B.",
    purpose_category: "Bienestar Universitario",
    legal_basis: "Consentimiento Explícito (ISO 27701 7.2.2)",
    privacy_notice_version: "POL-UNSA-BIEN-v2.0",
    capture_method: "1", // Digital / Web
    granted_at: "2026-03-15T08:30:00Z",
    expires_at: "2026-12-31T23:59:59Z",
    evidence_type: "1", // Hash SHA-256
    evidence_file_name: "evidencia_firma_digital_72849102.pdf",
    evidence_hash: "a4f8d2b9931ef893a7d413b0c476541f6e2978a3c8e5461bd89201f89345c091",
    ip_address: "200.48.34.12",
    evidence_url: "/media/consents/evidencia_CONS-2026-UNSA-001.pdf",
    observations: "Consentimiento otorgado durante la convocatoria regular de comedor.",
    status: "A" // A: Otorgado (Activo)
  },
  {
    id: "2",
    consent_code: "CONS-2026-UNSA-002",
    data_subject_id: "DNI-45192834",
    data_subject_name: "Carlos Eduardo Mendoza Cornejo",
    email: "cmendozac@unsa.edu.pe",
    phone: "+51 984 219 832",
    purpose: "Envío de alertas académicas, ofertas laborales personalizadas y difusión de eventos de empleabilidad de la Bolsa de Trabajo UNSA.",
    purpose_category: "Bolsa de Trabajo y Empleabilidad",
    legal_basis: "Consentimiento Libre e Informado (ISO 27701 7.2.2)",
    privacy_notice_version: "AVISO-EMPLEO-v1.3",
    capture_method: "1",
    granted_at: "2026-04-02T14:15:22Z",
    expires_at: "2027-04-02T14:15:22Z",
    evidence_type: "1",
    evidence_file_name: "registro_opt_in_bolsa_45192834.json",
    evidence_hash: "7bc5491fa940e53a819bdf9341c59e71f92a341e8c45981aef9104f98124b891",
    ip_address: "190.119.82.44",
    evidence_url: "/media/consents/evidencia_CONS-2026-UNSA-002.pdf",
    observations: "Casilla de verificación desmarcada por defecto, aceptada explícitamente.",
    status: "A"
  },
  {
    id: "3",
    consent_code: "CONS-2026-UNSA-003",
    data_subject_id: "DNI-60194827",
    data_subject_name: "Mariana Lucía Zúñiga Paredes",
    email: "mzunigap@unsa.edu.pe",
    phone: "+51 959 110 442",
    purpose: "Préstamo interbibliotecario digital e intercambio de datos bibliográficos con repositorios internacionales de investigación.",
    purpose_category: "Biblioteca Central y Recursos Académicos",
    legal_basis: "Consentimiento Explícito (ISO 27701 7.2.2)",
    privacy_notice_version: "POL-BIBLIO-UNSA-v3.1",
    capture_method: "1",
    granted_at: "2026-01-20T10:00:00Z",
    expires_at: "2026-06-30T23:59:59Z",
    evidence_type: "1",
    evidence_file_name: "consent_biblioteca_60194827.pdf",
    evidence_hash: "93f4e1903ba847c191aebf734021984efc719823419082ef1092384910384719",
    ip_address: "200.48.34.18",
    evidence_url: "/media/consents/evidencia_CONS-2026-UNSA-003.pdf",
    observations: "Revocado a solicitud de la titular mediante portal ARCO-P.",
    status: "R", // R: Revocado
    revoked_at: "2026-05-10T16:20:00Z",
    revoked_reason: "Titular ejerció derecho de revocación del consentimiento para transferencias internacionales."
  },
  {
    id: "4",
    consent_code: "CONS-2026-UNSA-004",
    data_subject_id: "DNI-41092831",
    data_subject_name: "Dr. Jorge Alberto Talavera Salas",
    email: "jtalaveras@unsa.edu.pe",
    phone: "+51 958 776 210",
    purpose: "Publicación de perfil académico, métricas Scopus y fotografía en el Directorio Público de Investigadores UNSA.",
    purpose_category: "Vicerrectorado de Investigación",
    legal_basis: "Consentimiento Libre e Informado (ISO 27701 7.2.2)",
    privacy_notice_version: "POL-INVESTIGACION-v1.0",
    capture_method: "2", // Físico / Firma manuscrita digitalizada
    granted_at: "2025-08-10T09:00:00Z",
    expires_at: "2026-08-10T09:00:00Z",
    evidence_type: "2", // Acta firmada escaneada
    evidence_file_name: "declaracion_jurada_investigador_41092831.pdf",
    evidence_hash: "55a1928410fbde4719284019bf47291047198234019284710293847192834710",
    ip_address: null,
    evidence_url: "/media/consents/evidencia_CONS-2026-UNSA-004.pdf",
    observations: "Consentimiento anual vencido pendiente de renovación.",
    status: "E" // E: Expirado
  },
  {
    id: "5",
    consent_code: "CONS-2026-UNSA-005",
    data_subject_id: "DNI-73920194",
    data_subject_name: "Diego Alonso Fernández Medina",
    email: "dfernandezm@unsa.edu.pe",
    phone: "+51 954 332 990",
    purpose: "Participación en el programa piloto de tutoría académica universitaria con análisis de rendimiento mediante IA (ISO 42001).",
    purpose_category: "Tutoría y Rendimiento Estudiantil",
    legal_basis: "Consentimiento Explícito Reforzado (ISO 27701 / ISO 42001)",
    privacy_notice_version: "POL-IA-TUTORIA-v1.0",
    capture_method: "1",
    granted_at: "2026-09-01T11:45:00Z",
    expires_at: "2027-02-28T23:59:59Z",
    evidence_type: "1",
    evidence_file_name: "consent_tutoria_ai_73920194.pdf",
    evidence_hash: "88410bfe39201948192038471920394810293847192039481029384710293847",
    ip_address: "179.6.14.88",
    evidence_url: "/media/consents/evidencia_CONS-2026-UNSA-005.pdf",
    observations: "Aceptación explícita de tratamiento automatizado de datos con intervención humana garantizada.",
    status: "A"
  }
];

export const initialProcesses = [
  {
    code: "PROC-UNSA-01",
    name: "Matrícula y Registro Académico de Pregrado",
    area: "Dirección Universitaria de Asuntos Académicos",
    legal_basis: "Obligación Legal (Ley Universitaria 30220)",
    requires_consent: false,
    reason: "El tratamiento de datos es mandatario por ley para el otorgamiento de grados y títulos oficiales."
  },
  {
    code: "PROC-UNSA-02",
    name: "Acceso al Comedor y Beneficios de Alimentación",
    area: "Oficina de Bienestar Universitario",
    legal_basis: "Consentimiento Explícito (ISO 27701 7.2.2)",
    requires_consent: true,
    reason: "Se tratan datos de salud y socioeconómicos sensibles del estudiante."
  },
  {
    code: "PROC-UNSA-03",
    name: "Bolsa de Trabajo y Difusión a Reclutadores",
    area: "Unidad de Relaciones con el Medio Social",
    legal_basis: "Consentimiento Libre e Informado",
    requires_consent: true,
    reason: "Transferencia de datos personales a empresas empleadoras externas."
  },
  {
    code: "PROC-UNSA-04",
    name: "Contratación y Planilla Docente",
    area: "Dirección General de Administración (Recursos Humanos)",
    legal_basis: "Ejecución Contractual y Cumplimiento Legal",
    requires_consent: false,
    reason: "Necesario para la ejecución de la relación laboral y aportes a Sunat/AFP."
  }
];
