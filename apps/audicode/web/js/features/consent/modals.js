/** PIMS workspace modals: audit stepper, report viewer, consent dossier, LLM config, MCP catalog, Audit Gate. */

import { fetchLLMConfig } from "./api.js";
import { svgIcon } from "./icons.js";
import { getStatusBadge, hooks, state } from "./state.js";

export function closeModal() {
  const container = document.getElementById("modal-container");
  if (container) container.innerHTML = "";
}

export function getReportHtml(data) {
  if (data.document_type === "batch_excel_consents") {
    return `
      <div class="pims-audit-banner ${data.verdict.toLowerCase()}">
        <strong>${data.verdict === 'CONFORME' ? 'DICTAMEN CONFORME' : (data.verdict === 'BLOQUEADO' ? 'BLOQUEO PREVENTIVO DE AUDITORÍA' : 'DICTAMEN OBSERVADO')}</strong>
        <span>${data.summary}</span>
      </div>
      <div style="margin-top:14px;font-size:12px;color:#94a3b8;">
        Total registros evaluados: <strong>${data.total_records}</strong> · Puntuación de licitud: <strong>${data.score}/100</strong>
      </div>
    `;
  }

  const items = data.elements || data.clauses || [];
  const illicitHtml = (data.illicit_clauses && data.illicit_clauses.length)
    ? `<div class="pims-audit-banner bloqueado" style="margin-bottom:12px;"><strong>Cláusulas Ilícitas Detectadas (R-019):</strong> ${data.illicit_clauses.map(c => c.title).join(" · ")}</div>`
    : "";
  const r023Html = (data.r023_scan && !data.r023_scan.clean)
    ? `<div class="pims-audit-banner observado" style="margin-bottom:12px;"><strong>R-023 Notas/Placeholders:</strong> ${data.r023_scan.count || 0} placeholders y ${data.r023_scan.comment_count || 0} comentarios sin limpiar.</div>`
    : "";
  const a133Html = (typeof data.a133_compliant === "number")
    ? `<div style="margin-bottom:12px;font-size:12px;color:#38bdf8;"><strong>ISO/IEC 27701:2025 B.1.3.3:</strong> ${data.a133_compliant}/${data.a133_total || 13} elementos cubiertos.</div>`
    : "";
  return `
    <div class="pims-audit-banner ${data.verdict.toLowerCase()}" style="margin-bottom:16px;">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <strong>${data.verdict === 'CONFORME' ? 'DOCUMENTO CONFORME' : (data.verdict === 'BLOQUEADO' ? 'DOCUMENTO BLOQUEADO' : 'DOCUMENTO OBSERVADO')}</strong>
        <span style="font-weight:700;">Score: ${data.score}/100</span>
      </div>
      <span>${data.summary}</span>
    </div>
    ${illicitHtml}
    ${r023Html}
    ${a133Html}

    <div class="pims-doc-report">
      ${items.map(item => `
        <div class="pims-element-card">
          <div class="pims-element-header">
            <span class="pims-element-title">${item.name}</span>
            ${item.status === 'CONFORME'
              ? `<span class="pims-badge pims-badge-success">${svgIcon("check")} Conforme</span>`
              : `<span class="pims-badge pims-badge-danger">${svgIcon("xCircle")} Ausente</span>`
            }
          </div>
          <div class="pims-element-norm">${item.norm}</div>
          <div class="pims-element-quote">${item.evidence_quote}</div>
        </div>
      `).join("")}
    </div>
  `;
}

export function renderAuditStepperModal(filename) {
  const container = document.getElementById("modal-container");
  if (!container) return;

  const step = state.auditStep;

  container.innerHTML = `
    <div class="pims-modal-overlay">
      <div class="pims-modal-content" style="max-width:540px;">
        <div class="pims-modal-header">
          <div>
            <div class="pims-modal-title">Auditoría en Curso: ${filename}</div>
            <div class="pims-modal-subtitle">Compuerta de Validación Determinística PIMS</div>
          </div>
        </div>

        <div class="pims-modal-body">
          <div class="pims-stepper">
            <div class="pims-step ${step >= 1 ? (step === 1 ? 'active' : 'done') : ''}">
              <div class="pims-step-num">1</div>
              <span>Ingestión</span>
            </div>
            <div class="pims-step-divider"></div>
            <div class="pims-step ${step >= 2 ? (step === 2 ? 'active' : 'done') : ''}">
              <div class="pims-step-num">2</div>
              <span>18 Reglas</span>
            </div>
            <div class="pims-step-divider"></div>
            <div class="pims-step ${step >= 3 ? (step === 3 ? 'active' : 'done') : ''}">
              <div class="pims-step-num">3</div>
              <span>SHA-256</span>
            </div>
            <div class="pims-step-divider"></div>
            <div class="pims-step ${step >= 4 ? 'active done' : ''}">
              <div class="pims-step-num">4</div>
              <span>Dictamen</span>
            </div>
          </div>

          <div style="padding:14px;background:#090d16;border-radius:6px;font-family:var(--pims-font-mono);font-size:12px;color:#94a3b8;">
            ${step === 1 ? "> Extrayendo texto y parseando estructura de datos..." : ""}
            ${step === 2 ? "> Verificando controles ISO 27701 y artículos de Ley 29733..." : ""}
            ${step === 3 ? "> Computando hash criptográfico SHA-256 inmutable..." : ""}
            ${step === 4 ? "> Auditoría concluida con dictamen emitido." : ""}
          </div>
        </div>
      </div>
    </div>
  `;
}

export function renderDocumentAuditResult(data) {
  const container = document.getElementById("modal-container");
  if (!container) return;

  container.innerHTML = `
    <div class="pims-modal-overlay">
      <div class="pims-modal-content" style="max-width:760px;">
        <div class="pims-modal-header">
          <div>
            <div class="pims-modal-title">Dictamen de Auditoría: ${data.filename}</div>
            <div class="pims-modal-subtitle">${data.document_type_label || data.document_type} · Hash SHA-256: ${(data.evidence_hash || '').slice(0, 16)}...</div>
          </div>
          <button class="pims-btn pims-btn-secondary pims-modal-close" data-close-modal="true" style="padding:4px 8px;">${svgIcon("close")}</button>
        </div>

        <div class="pims-modal-body">
          ${getReportHtml(data)}
        </div>

        <div class="pims-modal-footer">
          <button class="pims-btn pims-btn-primary pims-modal-close" data-close-modal="true">Cerrar</button>
        </div>
      </div>
    </div>
  `;
}

export function openLLMModal() {
  const container = document.getElementById("modal-container");
  if (!container) return;

  const prov = state.llmConfig.provider || "ollama";
  const curModel = prov === "gemini" ? (state.llmConfig.gemini_model || "3.5flash") : (state.llmConfig.ollama_model || "qwen2.5-coder:7b");

  const GEMINI_MODELS = [
    { id: "3.5flash", name: "3.5flash (Gemini Flash Cloud API - Seleccionado)" },
    { id: "gemini-2.5-flash", name: "Gemini 2.5 Flash (Ultrarrápido, Multimodal)" },
    { id: "gemini-3.5-flash", name: "Gemini 3.5 Flash (Cloud API)" },
    { id: "gemini-2.0-flash", name: "Gemini 2.0 Flash (Baja latencia)" },
    { id: "gemini-1.5-flash", name: "Gemini 1.5 Flash (Contexto 1M tokens)" },
    { id: "gemini-2.5-pro", name: "Gemini 2.5 Pro (Máximo Razonamiento PIMS)" },
    { id: "gemini-1.5-pro", name: "Gemini 1.5 Pro (Análisis Documental Complejo)" }
  ];

  const OLLAMA_MODELS = [
    { id: "qwen2.5-coder:7b", name: "qwen2.5-coder:7b (Recomendado Local - Especialista PIMS)" },
    { id: "llama3.1:8b", name: "llama3.1:8b (Meta LLaMA 3.1 8B Instruct)" },
    { id: "mistral:7b", name: "mistral:7b (Mistral 7B Instruct v0.3)" },
    { id: "gemma2:9b", name: "gemma2:9b (Google Gemma 2 9B)" }
  ];

  function getModelOptionsHtml(provider, selected) {
    const list = provider === "gemini" ? GEMINI_MODELS : OLLAMA_MODELS;
    let html = list.map(m => `
      <option value="${m.id}" ${m.id === selected ? 'selected' : ''}>${m.name}</option>
    `).join("");
    if (selected && !list.some(m => m.id === selected)) {
      html += `<option value="${selected}" selected>${selected} (Personalizado)</option>`;
    }
    return html;
  }

  const keyConfigured = !!state.llmConfig.gemini_api_key_configured;

  container.innerHTML = `
    <div class="pims-modal-overlay">
      <div class="pims-modal-content" style="max-width:520px;">
        <div class="pims-modal-header">
          <div>
            <div class="pims-modal-title">Configuración del Motor LLM</div>
            <div class="pims-modal-subtitle">Alternancia en caliente entre Ollama Local y Google Gemini Cloud</div>
          </div>
          <button class="pims-btn pims-btn-secondary pims-modal-close" data-close-modal="true" style="padding:4px 8px;">${svgIcon("close")}</button>
        </div>

        <div class="pims-modal-body">
          <div class="pims-form-group" style="margin-bottom:14px;">
            <label class="pims-form-label">PROVEEDOR ACTIVO</label>
            <select id="cfg-provider" class="pims-select" style="width:100%;">
              <option value="ollama" ${prov === 'ollama' ? 'selected' : ''}>Ollama Local (On-Premise / Docker)</option>
              <option value="gemini" ${prov === 'gemini' ? 'selected' : ''}>Google Gemini API (Cloud)</option>
            </select>
          </div>

          <div class="pims-form-group" id="group-gemini-key" style="margin-bottom:14px; ${prov === 'gemini' ? '' : 'display:none;'}">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <label class="pims-form-label">GEMINI API KEY</label>
              <span class="pims-pill ${keyConfigured ? 'pims-pill-active' : 'pims-pill-inactive'}" style="font-size:10px;">
                ${keyConfigured ? 'Key Configurada' : 'Sin Key'}
              </span>
            </div>
            <input type="password" id="cfg-gemini-key" class="pims-input" placeholder="${keyConfigured ? '••••••••••••••••••••••••' : 'AIzaSy...'}" />
            <div style="font-size:11px;color:#94a3b8;margin-top:4px;">
              Ingresa tu API Key de Google AI Studio. Se guarda en memoria de backend y permite razonamiento multimodal.
            </div>
          </div>

          <div class="pims-form-group">
            <label class="pims-form-label">MODELO SELECCIONADO</label>
            <select id="cfg-model" class="pims-select" style="width:100%;">
              ${getModelOptionsHtml(prov, curModel)}
            </select>
            <div style="font-size:11px;color:#94a3b8;margin-top:4px;" id="cfg-model-hint">
              ${prov === 'gemini' ? 'Modelos oficiales de Google DeepMind para razonamiento normativo.' : 'Modelos servidos localmente en http://localhost:11434.'}
            </div>
          </div>
        </div>

        <div class="pims-modal-footer">
          <button class="pims-btn pims-btn-secondary pims-modal-close" data-close-modal="true">Cancelar</button>
          <button class="pims-btn pims-btn-primary" id="btn-save-llm-cfg">Guardar Cambios</button>
        </div>
      </div>
    </div>
  `;

  const providerSelect = document.getElementById("cfg-provider");
  const modelSelect = document.getElementById("cfg-model");
  const keyGroup = document.getElementById("group-gemini-key");
  const hint = document.getElementById("cfg-model-hint");

  providerSelect?.addEventListener("change", (e) => {
    const selectedProv = e.target.value;
    if (selectedProv === "gemini") {
      keyGroup.style.display = "flex";
      modelSelect.innerHTML = getModelOptionsHtml("gemini", state.llmConfig.gemini_model || "gemini-2.5-flash");
      hint.textContent = "Modelos oficiales de Google DeepMind para razonamiento normativo.";
    } else {
      keyGroup.style.display = "none";
      modelSelect.innerHTML = getModelOptionsHtml("ollama", state.llmConfig.ollama_model || "qwen2.5-coder:7b");
      hint.textContent = "Modelos servidos localmente en http://localhost:11434.";
    }
  });

  document.getElementById("btn-save-llm-cfg")?.addEventListener("click", async () => {
    const provider = providerSelect?.value;
    const key = document.getElementById("cfg-gemini-key")?.value;
    const model = modelSelect?.value;

    const payload = { provider };
    if (key && key.trim()) payload.gemini_api_key = key.trim();
    if (provider === "gemini" && model) payload.gemini_model = model;
    if (provider === "ollama" && model) payload.ollama_model = model;

    await fetch("/api/ce/llm-config", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    await fetchLLMConfig();
    closeModal();
    hooks.renderHeaderPills();
  });
}

export function openMcpToolsModal() {
  const container = document.getElementById("modal-container");
  if (!container) return;

  const tools = [
    {
      name: "verificar_necesidad_consentimiento",
      category: "DETERMINACIÓN NORMATIVA",
      badge: "Cláusula 7.2.2 ISO 27701",
      legal: "Art. 13-14 Ley 29733",
      desc: "Evalúa formalmente si un proceso de tratamiento de datos personales en la UNSA requiere consentimiento explícito obligatorio (SÍ/NO) o si califica bajo excepciones legales (ejecución contractual, interés público, mandato legal).",
      params: ["proceso_id (str): Código oficial de proceso UNSA (ej. PROC-UNSA-01 a PROC-UNSA-12)", "datos_sensibles (bool): Indicador de datos biométricos, médicos o ideológicos"]
    },
    {
      name: "consultar_titular_consentimientos",
      category: "EXPEDIENTE DE TITULAR",
      badge: "Control 7.2.3 ISO 27701",
      legal: "Art. 18-20 Ley 29733",
      desc: "Recupera el historial forense y estado vigente de consentimientos de un estudiante, docente o egresado, verificando finalidades autorizadas y evidencias criptográficas SHA-256.",
      params: ["dni_o_nombre (str): DNI de 8 dígitos o apellidos y nombres del titular (búsqueda difusa/exacta)"]
    },
    {
      name: "actualizar_estado_consentimiento",
      category: "MUTACIÓN DETERMINÍSTICA",
      badge: "Control 7.2.3 ISO 27701",
      legal: "Audit Gate R-001..R-018",
      desc: "Modifica el estado de un consentimiento (Otorgado, No otorgado, Revocado, Expirado). Pasa obligatoriamente por la compuerta Audit-on-Write y persiste en PostgreSQL y bitácora forense.",
      params: ["codigo_consentimiento (str): Código canónico (ej. CONS-2026-UNSA-001)", "nuevo_estado (str): 'O', 'N', 'R' o 'E'", "motivo (str): Justificación legal de la mutación"]
    },
    {
      name: "auditar_aviso_privacidad",
      category: "AUDITORÍA FORENSE",
      badge: "Cláusula 7.2.1 ISO 27701",
      legal: "Art. 18 Ley 29733",
      desc: "Analiza archivos PDF o texto plano de políticas y avisos institucionales (POL-UNSA), verificando el cumplimiento estricto de los 6 elementos del Principio de Información.",
      params: ["archivo_pdf / texto (bytes|str): Documento normativo formal a ser auditado"]
    },
    {
      name: "auditar_contrato_encargado_dpa",
      category: "CONTRATOS Y TERCEROS",
      badge: "Cláusula 7.2.7 ISO 27701",
      legal: "Art. 21 Ley 29733",
      desc: "Audita Acuerdos de Procesamiento de Datos (DPA) con proveedores y encargados de tratamiento, verificando 8 cláusulas obligatorias (deber de secreto, medidas de seguridad, sub-encargados, borrado final).",
      params: ["archivo_contrato (bytes|str): Instrumento contractual o adenda de privacidad"]
    },
    {
      name: "procesar_padron_excel_consentimientos",
      category: "INGESTIÓN MASIVA",
      badge: "Control 7.2.8 ISO 27701",
      legal: "Trazabilidad Criptográfica",
      desc: "Ingesta padrones masivos (.xlsx) de matrículas, comensales o postulantes, validando firmas, integridad y consistencia antes de la inserción en base de datos.",
      params: ["archivo_xlsx (bytes): Libro Excel institucional con estructura canónica UNSA"]
    },
    {
      name: "consultar_matriz_procesos_unsa",
      category: "GOBERNANZA PIMS",
      badge: "Cláusula 7.2.2 ISO 27701",
      legal: "Inventario de Tratamientos",
      desc: "Devuelve el catálogo consolidado de macroprocesos UNSA con sus bases jurídicas, finalidades legítimas y nivel de criticidad para la privacidad.",
      params: ["filtro_categoria (str, opcional): 'Académico', 'Bienestar', 'Investigación', 'Administrativo'"]
    },
    {
      name: "pims_template_catalog",
      category: "BIBLIOTECA ISO 27701",
      badge: "39 Plantillas",
      legal: "ISO/IEC 27701:2025",
      desc: "Lista las 39 plantillas maestras ISO/IEC 27701:2025 filtradas por rol (4.1) y formato (.docx/.xlsx/.md).",
      params: ["role (str, opcional)", "file_type (str, opcional)"]
    },
    {
      name: "pims_template_instantiate",
      category: "INSTANCIACIÓN PIMS",
      badge: "Cláusula 7.5.2",
      legal: "R-023",
      desc: "Instancia una plantilla oficial en estado Borrador ('B') reemplazando variables y rastreando comentarios.",
      params: ["template_slug (str)", "context (object)"]
    },
    {
      name: "pims_template_audit",
      category: "AUDITORÍA MULTI-RÚBRICA",
      badge: "B.1.3.3 / Tabla A.2",
      legal: "R-019..R-026",
      desc: "Ejecuta auditoría forense multi-rúbrica y escaneo R-023 sobre archivos .docx, .xlsx, .pdf o .md.",
      params: ["file_path (str)", "doc_type (str)"]
    },
    {
      name: "pims_template_remediate",
      category: "REMEDIACIÓN 0-TOKENS",
      badge: "Plantillas #30/#34/#31/#37",
      legal: "0 Tokens",
      desc: "Extrae cláusulas modelo oficiales para subsanar brechas detectadas sin consumo de tokens.",
      params: ["template_slug (str)", "gaps (array)"]
    },
    {
      name: "pims_excel_sync",
      category: "SYNC BILATERAL EXCEL",
      badge: "6 Libros .xlsx",
      legal: "100% Fórmulas",
      desc: "Sincroniza registros JSON ↔ libros Excel PIMS (#15, #16, #28, #32, #33, #38) preservando fórmulas.",
      params: ["slug (str)", "direction (export|import)"]
    },
    {
      name: "pims_soa_generate",
      category: "DECLARACIÓN APLICABILIDAD",
      badge: "SoA #15",
      legal: "Cláusula 6.1.3",
      desc: "Genera el libro #15 SoA aplicando rol 4.1 (A.1 Controller / A.2 Processor / A.3 Comunes).",
      params: ["role (BOTH|CONTROLLER|PROCESSOR)"]
    }
  ];

  container.innerHTML = `
    <div class="pims-modal-overlay">
      <div class="pims-modal-content" style="max-width:840px;">
        <div class="pims-modal-header">
          <div>
            <div class="pims-modal-title">Capacidades Técnicas · Servidor MCP consent_pims</div>
            <div class="pims-modal-subtitle">13 Herramientas Estándar Model Context Protocol (ISO/IEC 27701:2025 & Ley N.° 29733)</div>
          </div>
          <button class="pims-btn pims-btn-secondary pims-modal-close" data-close-modal="true" style="padding:4px 8px;">${svgIcon("close")}</button>
        </div>

        <div class="pims-modal-body" style="max-height:70vh;overflow-y:auto;padding-right:8px;">
          <div class="pims-modal-banner">
            <strong>Protocolo MCP Activo:</strong> El Agente de Consentimiento interactúa con el sistema a través de contratos de herramientas estrictamente tipadas. Ninguna mutación se ejecuta sin validación determinística previa.
          </div>

          <div style="display:flex;flex-direction:column;gap:var(--sp-3);">
            ${tools.map((t, idx) => `
              <div class="pims-tool-item">
                <div class="pims-tool-item-header">
                  <div>
                    <span class="pims-font-mono" style="font-size:var(--fs-xs);color:var(--info);font-weight:600;margin-right:8px;">#0${idx + 1}</span>
                    <strong class="pims-tool-item-name">${t.name}</strong>
                  </div>
                  <div style="display:flex;gap:6px;flex-wrap:wrap;">
                    <span class="pims-badge pims-badge-info">${t.badge}</span>
                    <span class="pims-badge pims-badge-success">${t.legal}</span>
                  </div>
                </div>
                <div class="pims-tool-item-desc">
                  ${t.desc}
                </div>
                <div class="pims-codeblock" style="padding:var(--sp-2);margin:0;font-size:var(--fs-2xs);">
                  <div style="color:var(--text-3);font-size:10px;font-weight:700;margin-bottom:4px;letter-spacing:0.05em;">PARÁMETROS TIPADOS</div>
                  ${t.params.map(p => `<div>• ${p}</div>`).join("")}
                </div>
              </div>
            `).join("")}
          </div>
        </div>

        <div class="pims-modal-footer">
          <button class="pims-btn pims-btn-primary pims-modal-close" data-close-modal="true">Cerrar Catálogo MCP</button>
        </div>
      </div>
    </div>
  `;
}

export function openAuditOnWriteModal() {
  const container = document.getElementById("modal-container");
  if (!container) return;

  const rules = [
    { code: "R-001", cat: "ESTADOS", desc: "Transición válida de estados conforme al ciclo de vida ISO 27701 §7.2.3." },
    { code: "R-002", cat: "REVOCACIÓN", desc: "Derecho incondicional a revocar consentimientos en cualquier momento (Art. 13.7 Ley 29733)." },
    { code: "R-003", cat: "BLOQUEO", desc: "Prohibición de reactivar consentimientos revocados sin nueva manifestación de voluntad." },
    { code: "R-004", cat: "EXPIRACIÓN", desc: "Detección automática de caducidad temporal según vigencia del periodo académico." },
    { code: "R-005", cat: "BIOMETRÍA", desc: "Exigencia de consentimiento explícito e informado para huella dactilar y reconocimiento facial." },
    { code: "R-006", cat: "NO TÁCITO", desc: "Prohibición absoluta de casillas pre-marcadas o consentimiento por omisión (Art. 12 Ley 29733)." },
    { code: "R-007", cat: "FINALIDAD", desc: "Principio de finalidad: los datos no pueden usarse para fines incompatibles con los informados." },
    { code: "R-008", cat: "SHA-256", desc: "Verificación de integridad de la evidencia digital mediante digest SHA-256 inmutable." },
    { code: "R-009", cat: "TRAZABILIDAD", desc: "Registro mandatorio de dirección IP, canal de captura y marca temporal ISO 8601." },
    { code: "R-010", cat: "METADATOS", desc: "Validación de formato de documento de identidad (DNI de 8 dígitos numéricos válidos)." },
    { code: "R-011", cat: "POLÍTICAS", desc: "Vinculación con la versión activa del aviso institucional (ej. POL-UNSA-BIEN-v2.0)." },
    { code: "R-012", cat: "INFORMACIÓN", desc: "Verificación de los 6 elementos informativos obligatorios en la captura (Art. 18)." },
    { code: "R-013", cat: "TRANSFERENCIA", desc: "Consentimiento diferenciado e inequívoco para transferencias transfronterizas de datos." },
    { code: "R-014", cat: "MENORES", desc: "Verificación de mayoría de edad o representación legal en postulantes menores de 18 años." },
    { code: "R-015", cat: "BITÁCORA", desc: "Inserción forzada de evento en demo.core_consenthistory con usuario y timestamp." },
    { code: "R-016", cat: "CONSISTENCIA", desc: "Sincronización atómica entre memoria SQLite y base de datos relacional PostgreSQL." },
    { code: "R-017", cat: "CONFIDENCIALIDAD", desc: "Ofuscación de datos sensibles en bitácoras públicas y telemetría de auditoría." },
    { code: "R-018", cat: "FAIL-CLOSED", desc: "Bloqueo preventivo de escritura ante excepción o inconsistencia de reglas normativas." }
  ];

  container.innerHTML = `
    <div class="pims-modal-overlay">
      <div class="pims-modal-content" style="max-width:880px;">
        <div class="pims-modal-header">
          <div>
            <div class="pims-modal-title">Arquitectura Determinística · Audit-on-Write (&lt; 5 ms)</div>
            <div class="pims-modal-subtitle">Compuerta de validación matemática en memoria previa a la persistencia en PostgreSQL</div>
          </div>
          <button class="pims-btn pims-btn-secondary pims-modal-close" data-close-modal="true" style="padding:4px 8px;">${svgIcon("close")}</button>
        </div>

        <div class="pims-modal-body" style="max-height:70vh;overflow-y:auto;padding-right:8px;">
          <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:var(--sp-2);margin-bottom:var(--sp-3);">
            <div class="pims-card" style="padding:var(--sp-3);text-align:center;">
              <div class="pims-field-label">LATENCIA PROMEDIO</div>
              <div class="pims-kpi-value info" style="font-size:var(--fs-xl);">3.2 ms</div>
              <div style="font-size:var(--fs-2xs);color:var(--text-3);">Evaluación en memoria</div>
            </div>
            <div class="pims-card" style="padding:var(--sp-3);text-align:center;">
              <div class="pims-field-label">REGLAS PARALELAS</div>
              <div class="pims-kpi-value info" style="font-size:var(--fs-xl);">18 / 18</div>
              <div style="font-size:var(--fs-2xs);color:var(--text-3);">R-001 a R-018 activas</div>
            </div>
            <div class="pims-card" style="padding:var(--sp-3);text-align:center;">
              <div class="pims-field-label">FILOSOFÍA SEGURIDAD</div>
              <div class="pims-kpi-value warning" style="font-size:var(--fs-xl);">Fail-Closed</div>
              <div style="font-size:var(--fs-2xs);color:var(--text-3);">Rechaza por defecto</div>
            </div>
            <div class="pims-card" style="padding:var(--sp-3);text-align:center;">
              <div class="pims-field-label">PERSISTENCIA DUAL</div>
              <div class="pims-kpi-value success" style="font-size:var(--fs-xl);">Atómica</div>
              <div style="font-size:var(--fs-2xs);color:var(--text-3);">PostgreSQL + Historial</div>
            </div>
          </div>

          <div class="pims-modal-banner">
            <strong style="display:block;margin-bottom:4px;">¿Por qué no confiar la decisión de base de datos a un LLM?</strong>
            Los modelos probabilísticos (LLMs) pueden alucinar o ignorar normativas ante instrucciones ambiguas. La compuerta <em>Audit-on-Write</em> actúa como un firewall regulatorio determinístico en código puro: parsea la intención, verifica las 18 reglas normativas en menos de 5 ms, y solo si el dictamen es aprobatorio, autoriza la mutación en PostgreSQL.
          </div>

          <div class="pims-eyebrow" style="margin-bottom:var(--sp-2);">MATRIZ DE LAS 18 REGLAS FORMALES DE AUDITORÍA</div>
          <div class="pims-rule-grid">
            ${rules.map(r => `
              <div class="pims-rule-card">
                <span class="pims-rule-code">${r.code}</span>
                <div>
                  <div class="pims-rule-cat">${r.cat}</div>
                  <div class="pims-rule-desc">${r.desc}</div>
                </div>
              </div>
            `).join("")}
          </div>
        </div>

        <div class="pims-modal-footer">
          <button class="pims-btn pims-btn-primary pims-modal-close" data-close-modal="true">Cerrar Arquitectura</button>
        </div>
      </div>
    </div>
  `;
}

export function renderConsentModal(c) {
  const container = document.getElementById("modal-container");
  if (!container) return;

  container.innerHTML = `
    <div class="pims-modal-overlay">
      <div class="pims-modal-content" style="max-width:620px;">
        <div class="pims-modal-header">
          <div>
            <div class="pims-modal-title">Expediente de Consentimiento: ${c.consent_code}</div>
            <div class="pims-modal-subtitle">${c.data_subject_name} · DNI: ${c.data_subject_id}</div>
          </div>
          <button class="pims-btn pims-btn-secondary pims-btn-sm pims-modal-close" data-close-modal="true">${svgIcon("close")}</button>
        </div>

        <div class="pims-modal-body">
          <div class="pims-expediente-grid" style="margin-bottom:var(--sp-4);">
            <div><span class="pims-field-label">Finalidad:</span> <div class="pims-field-value">${c.purpose}</div></div>
            <div><span class="pims-field-label">Proceso:</span> <div class="pims-field-value">${c.purpose_category || '--'}</div></div>
            <div><span class="pims-field-label">Aviso de Privacidad:</span> <div class="pims-field-value pims-font-mono">${c.privacy_notice_version}</div></div>
            <div><span class="pims-field-label">Estado Actual:</span> <div>${getStatusBadge(c.status)}</div></div>
            <div><span class="pims-field-label">Fecha Otorgamiento:</span> <div class="pims-field-value">${c.granted_at || '--'}</div></div>
            <div><span class="pims-field-label">Fecha Expiración:</span> <div class="pims-field-value">${c.expires_at || '--'}</div></div>
          </div>

          <div class="pims-codeblock pims-font-mono" style="padding:var(--sp-3);font-size:var(--fs-2xs);margin-bottom:var(--sp-3);word-break:break-all;">
            <strong style="color:var(--text-3);display:block;margin-bottom:2px;">HASH SHA-256 EVIDENCIA:</strong>
            <span style="color:var(--info);">${c.evidence_hash || 'Sin evidencia hash'}</span>
          </div>

          <div class="pims-audit-banner ${c.observations && c.observations.includes('BLOQUEADO') ? 'bloqueado' : (c.observations && c.observations.includes('OBSERVADO') ? 'observado' : 'conforme')}">
            <strong>DICTAMEN DE AUDITORÍA:</strong><br/>
            ${c.observations || 'Conforme a norma.'}
          </div>
        </div>

        <div class="pims-modal-footer" style="justify-content:space-between;flex-wrap:wrap;">
          <div style="display:flex;align-items:center;gap:var(--sp-2);">
            <button class="pims-btn pims-btn-primary pims-btn-sm" data-action="ask-copilot-consent" data-code="${c.consent_code}">
              ${svgIcon("shield")}
              <span>Auditar con Copiloto</span>
            </button>
            <a href="${window.location.protocol}//${window.location.hostname}:8000/consents?id=${c.consent_code}&search=${c.consent_code}" target="gestitel_pims_window" class="pims-btn pims-btn-ghost pims-btn-sm">
              ${svgIcon("externalLink")}
              <span>Abrir en GESTITEL (:8000)</span>
            </a>
          </div>
          <button class="pims-btn pims-btn-secondary pims-btn-sm pims-modal-close" data-close-modal="true">Cerrar Expediente</button>
        </div>
      </div>
    </div>
  `;
}
