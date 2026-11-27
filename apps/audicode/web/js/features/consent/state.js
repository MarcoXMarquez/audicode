/** Shared PIMS workspace metadata, reactive state, process mappers, and hook registry. */

export const RULES_METADATA = {
  "R-001": { name: "Finalidad vacía o genérica", norm: "Ley 29733 art. 12; ISO 27701 A.1.2.2", severity: "ERROR", group: "Finalidad y Validez", desc: "La finalidad del tratamiento debe ser determinada, explícita y lícita. No se admiten finalidades genéricas o indefinidas." },
  "R-002": { name: "Expirado pero activo", norm: "ISO 27701 A.1.4.8; D.S. 016-2024-JUS", severity: "ERROR", group: "Vigencia y Revocación", desc: "El consentimiento tiene fecha de vencimiento cumplida pero permanece en estado Otorgado ('O')." },
  "R-003": { name: "Revocado sin justificación", norm: "Ley 29733 art. 13.6; ISO 27701 A.1.3.5", severity: "WARNING", group: "Vigencia y Revocación", desc: "Registro marcado como Revocado ('R') sin constancia de fecha de revocación ni motivo del titular." },
  "R-004": { name: "Evidencia criptográfica inválida", norm: "ISO 27701 A.1.2.5, A.3.14", severity: "ERROR", group: "Evidencias y Captura", desc: "Consentimiento otorgado sin constancia de hash SHA-256 válido (64 hex caracteres) que garantice integridad probatoria." },
  "R-005": { name: "Fechas incoherentes o contradictorias", norm: "Ley 29733 art. 8; ISO 27701 A.1.2.5", severity: "ERROR", group: "Vigencia y Revocación", desc: "Fecha de expiración anterior al otorgamiento o revocación registrada antes de la fecha de captura." },
  "R-006": { name: "Aviso de privacidad inexistente", norm: "ISO 27701 A.1.3.3, A.1.3.4; Ley 29733 art. 18", severity: "ERROR", group: "Documentos y Avisos", desc: "El consentimiento referencia una versión de aviso que no existe en el catálogo documental oficial de la UNSA." },
  "R-007": { name: "Menor de edad sin tutor legal", norm: "D.S. 016-2024-JUS; ISO 27701 A.1.2.4", severity: "CRITICAL", group: "Sujetos y Datos Especiales", desc: "Titular menor de 18 años en proceso institucional (ej. CEPRUNSA) sin datos probatorios de padre o representante legal." },
  "R-008": { name: "Duplicado contradictorio", norm: "ISO 27701 A.1.2.5, A.1.4.4", severity: "ERROR", group: "Integridad y Trazabilidad", desc: "Existen registros múltiples simultáneos para el mismo titular y proceso con estados excluyentes." },
  "R-009": { name: "Captura web sin IP ni URL", norm: "ISO 27701 A.1.2.5", severity: "WARNING", group: "Evidencias y Captura", desc: "Consentimiento capturado digitalmente por formulario web sin constancia de IP de origen ni URL del formulario institucional." },
  "R-010": { name: "Datos sensibles/biométricos sin consentimiento", norm: "Ley 29733 art. 13.5; ISO 27701 A.1.2.4, A.1.2.6", severity: "ERROR", group: "Sujetos y Datos Especiales", desc: "Tratamiento de datos biométricos o de salud en curso sin consentimiento expreso vigente." },
  "R-011": { name: "Casilla premarcada u opt-out", norm: "Ley 29733 art. 13; ISO 27701 A.1.2.4", severity: "ERROR", group: "Finalidad y Validez", desc: "Evidencia de casilla pre-seleccionada o aceptación tácita por inacción, expresamente prohibida por la normativa peruana." },
  "R-012": { name: "Consentimiento agrupado con términos", norm: "ISO 27701 A.1.2.4; Ley 29733 art. 12", severity: "WARNING", group: "Finalidad y Validez", desc: "Consentimiento atado en cláusula 'ómnibus' junto a términos y condiciones generales de servicio." },
  "R-013": { name: "Revocación asimétrica", norm: "ISO 27701 A.1.3.5; D.S. 016-2024-JUS", severity: "WARNING", group: "Vigencia y Revocación", desc: "El mecanismo para revocar el consentimiento resulta desproporcionadamente más complejo que el método empleado para otorgarlo." },
  "R-014": { name: "Aviso sin elementos mínimos (B.1.3.3 / Art. 18)", norm: "Ley 29733 art. 18; ISO 27701 B.1.3.3", severity: "ERROR", group: "Documentos y Avisos", desc: "Aviso de privacidad carente de elementos obligatorios (Art. 18 / 13 elementos B.1.3.3)." },
  "R-015": { name: "DPA sin cláusulas Tabla A.2", norm: "ISO 27701 A.1.2.7, Tabla A.2 (10 controles)", severity: "ERROR", group: "Documentos y Avisos", desc: "Contrato DPA con encargado externo sin las cláusulas obligatorias de Tabla A.2." },
  "R-016": { name: "Sobre-consentimiento", norm: "Ley 29733 art. 14 inc. 1 y 5; ISO 27701 A.1.2.3", severity: "WARNING", group: "Finalidad y Validez", desc: "Exigencia de consentimiento en procesos amparados por obligación legal (Ley Universitaria 30220) o contrato." },
  "R-017": { name: "Transición sin bitácora histórica", norm: "ISO 27701 A.1.2.5, A.3.14", severity: "ERROR", group: "Integridad y Trazabilidad", desc: "El consentimiento cambió a No otorgado o Revocado sin evento registrado en la bitácora inmutable." },
  "R-018": { name: "Aviso en borrador u obsoleto", norm: "ISO 27701 7.5.3, A.1.3.4", severity: "ERROR", group: "Documentos y Avisos", desc: "Consentimiento asociado a un aviso en estado 'Borrador' ('B') u 'Obsoleto' ('O')." },
  "R-019": { name: "Sin trazabilidad en ROPA Controller (#28)", norm: "ISO 27701 A.1.2.9, A.1.2.2", severity: "ERROR", group: "Trazabilidad Cruzada PIMS", desc: "Proceso ausente o con base legal contradictoria en el ROPA Controller (#28)." },
  "R-020": { name: "Sensibles/alto riesgo sin EIPD aprobada (#29)", norm: "ISO 27701 A.1.2.6, 6.1.2", severity: "ERROR", group: "Trazabilidad Cruzada PIMS", desc: "Tratamiento biométrico, de salud o con menores sin EIPD (#29) vigente ('V')." },
  "R-021": { name: "Flujo transfronterizo ausente en #32", norm: "Ley 29733 art. 15; ISO 27701 A.1.5.2-A.1.5.4", severity: "ERROR", group: "Trazabilidad Cruzada PIMS", desc: "Transferencia internacional sin país receptor ni mecanismo legal en Registro #32." },
  "R-022": { name: "Encargado sin DPA vigente (#34/#32)", norm: "ISO 27701 A.1.2.7, Tabla A.2", severity: "ERROR", group: "Trazabilidad Cruzada PIMS", desc: "Proveedor encargado sin instancia #34 vigente ('V') o con DPA vencido en #32." },
  "R-023": { name: "Vigente ('V') con placeholders o comentarios OOXML", norm: "ISO 27701 7.5.2, 7.5.3", severity: "ERROR", group: "Trazabilidad Cruzada PIMS", desc: "Documento Vigente ('V') conserva [corchetes], notas [^cN] o comentarios OOXML residuales." },
  "R-024": { name: "Riesgos sin doble impacto Org + Titulares (#15)", norm: "ISO 27701 6.1.2 d.1), 8.2", severity: "ERROR", group: "Trazabilidad Cruzada PIMS", desc: "Matriz de riesgos (#15) omite consecuencia sobre titulares de PII o fórmula MAX(Org, Titulares)." },
  "R-025": { name: "Desalineación Rol PIMS (4.1) y SoA", norm: "ISO 27701 4.1, 6.1.3 d-e)", severity: "WARNING", group: "Trazabilidad Cruzada PIMS", desc: "La SoA vigente no coincide con el conteo de controles del rol activo (78/60/47)." },
  "R-026": { name: "Brecha o NC crítica sin Acción Correctiva (#13)", norm: "ISO 27701 10.2, A.3.12", severity: "WARNING", group: "Trazabilidad Cruzada PIMS", desc: "Brecha confirmada (#37) o hallazgo crítico abierto >10 días hábiles sin formulario #13." }
};

export const RULE_GROUPS = [
  { name: "Finalidad y Validez", rules: ["R-001", "R-011", "R-012", "R-016"] },
  { name: "Vigencia y Revocación", rules: ["R-002", "R-003", "R-005", "R-013"] },
  { name: "Evidencias y Captura", rules: ["R-004", "R-009"] },
  { name: "Documentos y Avisos", rules: ["R-006", "R-014", "R-015", "R-018"] },
  { name: "Sujetos y Datos Especiales", rules: ["R-007", "R-010"] },
  { name: "Integridad y Trazabilidad", rules: ["R-008", "R-017"] },
  { name: "Trazabilidad Cruzada PIMS", rules: ["R-019", "R-020", "R-021", "R-022", "R-023", "R-024", "R-025", "R-026"] }
];

export const state = {
  currentView: "compliance", // 'compliance' | 'audit_hub' | 'library' | 'auditor'
  auditSubTab: "findings", // 'findings' | 'consents' | 'processes'
  librarySubTab: "templates", // 'templates' | 'documents'
  selectedTemplateSlug: null,
  pimsTemplates: [],
  complianceShowAllRules: false,
  consents: [],
  documents: [],
  processes: [],
  findings: [],
  summary: null,
  recentHistory: [],
  llmConfig: {},
  activeModal: null, // 'consent_modal' | 'llm_modal' | 'doc_audit_modal'
  selectedConsent: null,
  selectedFinding: null,
  findingsFilter: { rule: "all", severity: "all", process: "all", query: "" },
  selectedDocCode: "POL-UNSA-BIEN-v2.0",
  copilotCollapsed: localStorage.getItem("pims_copilot_open_v3") !== "true",
  modalTab: "titular",
  selectedTemplateKind: "consent",
  searchFilter: "",
  statusFilter: "all",
  auditFilter: "all",
  lastAuditReport: null,
  isAuditing: false,
  auditStep: 0,
  chatMessages: [
    {
      sender: "agent",
      text: "Hola. Soy AudiCode, copiloto de auditoría PIMS para la Universidad Nacional de San Agustín de Arequipa (UNSA).\n\nMi marco regulatorio es la **Ley N.° 29733** e **ISO/IEC 27701:2025**. Puedes consultarme por titulares, procesos (SÍ/NO), avisos informativos, o subir documentos y padrones con el botón de adjunto.",
      tool: "system_init",
      citations: []
    }
  ]
};

/** Callback hooks wired by the workspace entrypoint to avoid circular module imports. */
export const hooks = {
  renderView: () => {},
  renderHeaderPills: () => {},
  renderTable: () => {},
  renderKPIs: () => {},
  renderCopilotMessages: () => {},
  renderAuditStepperModal: () => {},
  renderDocumentAuditResult: () => {},
  closeModal: () => {},
  setCopilotOpen: () => {},
};

export function mapConsentToProcessCode(consent) {
  if (!consent) return "M1";
  const raw = String(consent.purpose_category || consent.process_code || "").trim().toUpperCase();
  if (["E6", "M1", "M2", "M3", "M4", "S3", "S5"].includes(raw)) return raw;
  const p = (raw + " " + (consent.process || "") + " " + (consent.purpose || "") + " " + (consent.privacy_notice_version || "")).toLowerCase();
  if (p.includes("convenio") || p.includes("internac") || p.includes("beca")) return "E6";
  if (p.includes("comedor") || p.includes("bienestar") || p.includes("biometric") || p.includes("salud") || p.includes("empleo") || p.includes("bolsa")) return "M2";
  if (p.includes("biblio") || p.includes("investig") || p.includes("repositorio")) return "M3";
  if (p.includes("infounsa") || p.includes("extension") || p.includes("proyeccion") || p.includes("imagen")) return "M4";
  if (p.includes("docente") || p.includes("rrhh") || p.includes("escalafon") || p.includes("laboral")) return "S3";
  if (p.includes("fut") || p.includes("mesa de partes") || p.includes("archivo")) return "S5";
  return "M1";
}

export function getFindingProcessCode(finding) {
  const consent = state.consents.find(c => c.consent_code === finding.consent_code);
  return mapConsentToProcessCode(consent);
}

export function getStatusBadge(status) {
  switch (status) {
    case "O": return `<span class="pims-badge pims-badge-success">Otorgado</span>`;
    case "N": return `<span class="pims-badge pims-badge-neutral">No Otorgado</span>`;
    case "R": return `<span class="pims-badge pims-badge-warning">Revocado</span>`;
    case "E": return `<span class="pims-badge pims-badge-danger">Expirado</span>`;
    default: return `<span class="pims-badge pims-badge-neutral">${status || "--"}</span>`;
  }
}

export function getAuditVerdictBadge(obs) {
  if (obs.includes("BLOQUEADO")) {
    return `<span class="pims-badge pims-badge-danger">BLOQUEADO</span>`;
  } else if (obs.includes("OBSERVADO")) {
    return `<span class="pims-badge pims-badge-warning">OBSERVADO</span>`;
  } else {
    return `<span class="pims-badge pims-badge-success">CONFORME</span>`;
  }
}
