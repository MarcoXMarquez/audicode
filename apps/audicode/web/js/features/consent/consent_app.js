/** AudiCode Consent PIMS Workbench — modular ES entrypoint and workspace orchestrator. */

import {
  auditUploadedFile,
  fetchConsents,
  fetchDocuments,
  fetchFindings,
  fetchLLMConfig,
  fetchProcesses,
  fetchRecentHistory,
  fetchSummary,
  updateConsentStatus,
  updateNavigationBadges,
} from "./api.js";
import {
  handleSendMessage,
  injectCopilotPrompt,
  renderCopilotMessages,
} from "./copilot.js";
import { svgIcon } from "./icons.js";
import {
  closeModal,
  openAuditOnWriteModal,
  openLLMModal,
  openMcpToolsModal,
  renderAuditStepperModal,
  renderConsentModal,
  renderDocumentAuditResult,
} from "./modals.js";
import { RULES_METADATA, hooks, state } from "./state.js";
import { renderAuditorView } from "./views/auditor.js";
import { renderComplianceView } from "./views/compliance.js";
import { renderConsentsView, renderKPIs, renderTable } from "./views/consents.js";
import { renderDocumentsView } from "./views/documents.js";
import { renderFindingsView } from "./views/findings.js";
import { renderProcessesView } from "./views/processes.js";
import { renderTemplatesView } from "./views/templates.js";

function initDOM() {
  document.body.setAttribute("data-mode", "consent");
  let root = document.getElementById("pims-root");
  if (!root) {
    root = document.createElement("div");
    root.id = "pims-root";
    document.body.appendChild(root);
  }

  root.innerHTML = `
      <!-- Zone 1: Sidebar -->
      <aside class="pims-sidebar">
        <div>
          <div class="pims-brand">
            <div class="pims-brand-logo">U</div>
            <div>
              <div class="pims-brand-title">UNSA · AUDICODE</div>
              <div class="pims-brand-sub">Workbench Auditor PIMS ISO 27701</div>
            </div>
          </div>

          <div class="pims-nav-section-title">FLUJO DE AUDITORÍA</div>
          <ul class="pims-nav-list">
            <li class="pims-nav-item active" data-view="compliance">
              <span class="pims-nav-step">1</span>
              <span>Estado general</span>
              <span class="pims-nav-badge" id="nav-kpi-score">86.8%</span>
            </li>
            <li class="pims-nav-item" data-view="audit_hub">
              <span class="pims-nav-step">2</span>
              <span>Auditoría PIMS</span>
              <span class="pims-nav-badge is-alert" id="nav-count-findings">49</span>
            </li>
            <li class="pims-nav-item" data-view="library">
              <span class="pims-nav-step">3</span>
              <span>Biblioteca ISO 27701</span>
              <span class="pims-nav-badge" id="nav-count-library">15+24</span>
            </li>
            <li class="pims-nav-item" data-view="auditor">
              <span class="pims-nav-step">4</span>
              <span>Auditar archivos</span>
              <span class="pims-nav-badge">Batch</span>
            </li>
          </ul>
        </div>

        <div class="pims-sidebar-footer">
          <a href="${window.location.protocol}//${window.location.hostname}:8000" target="gestitel_pims_window" class="pims-nav-item pims-nav-item--external" title="Abrir plataforma operativa GESTITEL en puerto 8000">
            ${svgIcon("externalLink")}
            <span>Abrir GESTITEL (:8000)</span>
          </a>

          <div class="pims-tech-pills">
            <button type="button" class="pims-tech-pill" id="btn-nav-mcp-tools" title="Explorar las 13 herramientas MCP del agente">
              ${svgIcon("server")} <span>MCP · 13</span>
            </button>
            <button type="button" class="pims-tech-pill" id="btn-nav-audit-gate" title="Explorar compuerta determinística Audit-on-Write">
              ${svgIcon("shield")} <span>Audit Gate</span>
            </button>
          </div>

          <div class="pims-user-card">
            <div class="pims-avatar">A</div>
            <div class="pims-user-info">
              <div class="pims-user-name">Auditor PIMS UNSA</div>
              <div class="pims-user-role">auditor@unsa.edu.pe</div>
            </div>
          </div>
        </div>
      </aside>

      <!-- Zone 2: Main Workspace -->
      <main class="pims-main">
        <header class="pims-header">
          <div class="pims-breadcrumbs">
            <span>UNSA PIMS</span>
            <span>/</span>
            <span class="pims-crumb-active" id="header-crumb">Panel de Cumplimiento PIMS (ISO/IEC 27701:2025)</span>
          </div>
          <div class="pims-header-actions" id="header-pills">
            <!-- Rendered by renderHeaderPills() -->
          </div>
        </header>

        <div class="pims-body">
          <div class="pims-view-container" id="view-container">
            <!-- Dynamic view content -->
          </div>

          <!-- Zone 3: Copilot Drawer -->
          <aside class="pims-copilot ${state.copilotCollapsed ? "collapsed" : ""}">
            <div class="pims-copilot-header">
              <div class="pims-copilot-title">
                ${svgIcon("shield")}
                <span>Copiloto PIMS</span>
              </div>
              <div class="pims-copilot-actions">
                <span class="pims-badge pims-badge-success">Audit Gate</span>
              </div>
              <button id="btn-toggle-copilot" class="pims-icon-btn" title="Cerrar panel Copiloto IA">
                ${svgIcon("close")}
              </button>
            </div>

            <div class="pims-copilot-messages" id="copilot-messages">
              <!-- Rendered messages -->
            </div>

            <div class="pims-copilot-input-area">
              <div class="pims-prompt-suggestions">
                <button class="pims-prompt-chip" data-prompt="En AVISO-EMPLEO-v1.3 ¿quién es el titular?">AVISO-EMPLEO titular?</button>
                <button class="pims-prompt-chip" data-prompt="modifica el de Valeria Sofía Quispe Mamani DNI-72849102 Bienestar Universitario Digital POL-UNSA-BIEN-v2.0 y ponlo como estado no otorgado">Modificar Sofía a 'N'</button>
                <button class="pims-prompt-chip" data-prompt="¿Certificas que la UNSA cumple la ISO 27701?">¿Cumple ISO 27701?</button>
              </div>
              <div class="pims-copilot-input-row">
                <button id="copilot-attach-btn" class="pims-btn pims-btn-secondary pims-btn-sm" title="Adjuntar documento o padrón (.xlsx, .pdf, .docx, .txt)">
                  ${svgIcon("paperclip")}
                </button>
                <input type="text" id="copilot-input" class="pims-input" placeholder="Pregunta al agente o escribe una instrucción..." />
                <button id="copilot-send-btn" class="pims-btn pims-btn-primary pims-btn-sm">
                  ${svgIcon("send")}
                </button>
              </div>
            </div>
          </aside>
        </div>
      </main>

      <!-- Dropzone Overlay for Drag-and-Drop -->
      <div id="dropzone-overlay" class="pims-dropzone-overlay">
        ${svgIcon("uploadCloud", "pims-icon-lg")}
        <div class="pims-dropzone-overlay-title">Suelte el archivo para auditarlo en AudiCode</div>
        <div class="pims-dropzone-overlay-sub">Formatos soportados: Excel (.xlsx), Políticas en PDF (.pdf), Contratos DPA (.docx), Texto plano (.txt)</div>
      </div>

      <!-- Modal Placeholder -->
      <div id="modal-container"></div>
      <input type="file" id="general-file-input" class="is-hidden" accept=".xlsx,.pdf,.docx,.txt,.md" />
    `;

  const urlParams = new URLSearchParams(window.location.search);
  const directConsent = urlParams.get("consent") || (window.location.hash.startsWith("#CONS-") ? window.location.hash.slice(1) : null);
  const directDoc = urlParams.get("doc") || urlParams.get("doc_code");
  const directProc = urlParams.get("proc") || urlParams.get("process_code");
  const directTitular = urlParams.get("titular");
  const directView = urlParams.get("view");

  const directSlug = urlParams.get("slug");

  if (directConsent) {
    state.currentView = "audit_hub";
    state.auditSubTab = "findings";
    state.findingsFilter.query = directConsent;
  } else if (directDoc) {
    state.currentView = "library";
    state.librarySubTab = "documents";
    state.selectedDocCode = directDoc;
  } else if (directProc) {
    state.currentView = "audit_hub";
    state.auditSubTab = "processes";
    state.selectedProcCode = directProc;
  } else if (directTitular) {
    state.currentView = "audit_hub";
    state.auditSubTab = "findings";
    state.findingsFilter.query = directTitular;
  } else if (directView) {
    if (["findings", "consents", "processes"].includes(directView)) {
      state.currentView = "audit_hub";
      state.auditSubTab = directView;
    } else if (directView === "documents") {
      state.currentView = "library";
      state.librarySubTab = "documents";
    } else if (directView === "templates") {
      state.currentView = "library";
      state.librarySubTab = "templates";
    } else if (["compliance", "audit_hub", "library", "auditor"].includes(directView)) {
      state.currentView = directView;
    }
  }
  if (directSlug) {
    state.currentView = "library";
    state.librarySubTab = "templates";
    state.selectedTemplateSlug = directSlug;
  }

  const navItem = document.querySelector(`.pims-nav-item[data-view="${state.currentView}"]`);
  if (navItem) {
    document.querySelectorAll(".pims-nav-item").forEach(i => i.classList.remove("active"));
    navItem.classList.add("active");
  }

  bindGlobalEvents();
  renderCopilotMessages();

  async function loadInitialData() {
    try {
      await Promise.all([
        fetchSummary(),
        fetchRecentHistory(),
        fetchConsents(),
        fetchFindings(),
        fetchProcesses(),
        fetchDocuments(),
        fetchLLMConfig(),
      ]);

      if (directConsent && state.findings.length > 0) {
        state.selectedFinding = state.findings.find(f => f.consent_code === directConsent) || state.findings[0];
      }
      if (directDoc) {
        state.selectedDocCode = directDoc;
      }
    } catch (err) {
      console.error("loadInitialData error:", err);
    } finally {
      renderView();
      updateNavigationBadges();
      renderHeaderPills();

      const directChat = urlParams.get("chat") || urlParams.get("prompt") || urlParams.get("q");
      if (directChat) {
        setTimeout(() => {
          window.injectCopilotPrompt(directChat, true);
        }, 450);
      }
    }
  }
  loadInitialData();
}

function bindGlobalEvents() {
  document.querySelectorAll(".pims-nav-item[data-view]").forEach(item => {
    item.addEventListener("click", () => {
      document.querySelectorAll(".pims-nav-item").forEach(i => i.classList.remove("active"));
      item.classList.add("active");
      state.currentView = item.getAttribute("data-view");
      renderView();
    });
  });

  const toggleBtn = document.getElementById("btn-toggle-copilot");
  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      setCopilotOpen(false);
    });
  }

  document.getElementById("btn-nav-mcp-tools")?.addEventListener("click", () => {
    openMcpToolsModal();
  });
  document.getElementById("btn-nav-audit-gate")?.addEventListener("click", () => {
    openAuditOnWriteModal();
  });

  document.addEventListener("click", (e) => {
    const closeBtn = e.target.closest("[data-close-modal], .pims-modal-close, button[onclick*='closeModal']");
    if (closeBtn) {
      e.preventDefault();
      e.stopPropagation();
      closeModal();
      return;
    }
    if (e.target && (e.target.classList.contains("pims-modal-overlay") || e.target.classList.contains("pims-modal-backdrop"))) {
      closeModal();
      return;
    }

    const viewConsentBtn = e.target.closest('[data-action="view-consent"]');
    if (viewConsentBtn) {
      e.preventDefault();
      const code = viewConsentBtn.getAttribute("data-code");
      if (code) window._audicode_viewConsent(code);
      return;
    }

    const revokeConsentBtn = e.target.closest('[data-action="revoke-consent"]');
    if (revokeConsentBtn) {
      e.preventDefault();
      const code = revokeConsentBtn.getAttribute("data-code");
      if (code) window._audicode_revokeConsent(code);
      return;
    }

    const askFindingBtn = e.target.closest('[data-action="ask-copilot-finding"]');
    if (askFindingBtn) {
      e.preventDefault();
      const ruleCode = askFindingBtn.getAttribute("data-rule");
      const consentCode = askFindingBtn.getAttribute("data-consent");
      const f = state.findings.find(x => x.consent_code === consentCode && x.rule_code === ruleCode) || state.selectedFinding;
      const c = state.consents.find(x => x.consent_code === consentCode);
      const titular = c ? `${c.data_subject_name} (DNI: ${c.data_subject_id})` : "titular afectado";
      const proc = c ? (c.purpose_category || c.process_code || "PROC-UNSA-01") : "proceso institucional";
      const ruleMeta = RULES_METADATA[ruleCode] || {};
      const ruleTitle = ruleMeta.name || (f ? f.message : ruleCode);
      const prompt = `Auditoría Forense PIMS: Explica detalladamente la infracción ${ruleCode} (${ruleTitle}) detectada en el consentimiento ${consentCode} del titular ${titular} para el proceso ${proc}. Fundamenta jurídicamente según Ley N.° 29733 e ISO/IEC 27701:2025 Cláusula 7.2.2 e indica las medidas correctivas para subsanarla.`;
      window.injectCopilotPrompt(prompt, true);
      return;
    }

    const askConsentBtn = e.target.closest('[data-action="ask-copilot-consent"]');
    if (askConsentBtn) {
      e.preventDefault();
      const code = askConsentBtn.getAttribute("data-code");
      const c = state.consents.find(x => x.consent_code === code);
      closeModal();
      if (c) {
        const prompt = `Auditoría Forense PIMS: Evalúa la validez legal del consentimiento ${c.consent_code} del titular ${c.data_subject_name} (DNI: ${c.data_subject_id}). Proceso: ${c.purpose_category || "PROC-UNSA-01"}. Instrumento: ${c.privacy_notice_version}. Estado actual: ${c.status}. Revisa integridad de evidencia SHA-256 (${c.evidence_hash ? c.evidence_hash.substring(0, 16) + "..." : "N/A"}) y dictamina conformidad.`;
        window.injectCopilotPrompt(prompt, true);
      }
      return;
    }

    const askDocBtn = e.target.closest('[data-action="ask-copilot-doc"]');
    if (askDocBtn) {
      e.preventDefault();
      const code = askDocBtn.getAttribute("data-code");
      const doc = state.documents.find(d => d.code === code);
      if (doc) {
        const prompt = `Auditoría Forense Documental: Analiza si el instrumento normativo ${doc.code} (${doc.name}) cumple integralmente con los 6 elementos del Art. 18 de la Ley N.° 29733 y los controles ISO/IEC 27701:2025 Cláusula 7.2.7. Identifica si existen omisiones o cláusulas nulas de pleno derecho.`;
        window.injectCopilotPrompt(prompt, true);
      }
      return;
    }

    const subsanarBtn = e.target.closest('[data-action="subsanar-gap-btn"]');
    if (subsanarBtn) {
      e.preventDefault();
      e.stopPropagation();
      const docCode = subsanarBtn.getAttribute("data-doc") || state.selectedDocCode || "POL-UNSA-BIEN-v2.0";
      const num = subsanarBtn.getAttribute("data-num") || "3";
      const title = subsanarBtn.getAttribute("data-title") || "Destinatarios de Transferencia";
      const norm = subsanarBtn.getAttribute("data-norm") || "Art. 18 inc. c";
      const prompt = `Auditoría Documental: Subsanar omisión normativa de [${num}. ${title}] (${norm}) en el instrumento ${docCode}. Redactar cláusula modelo conforme a Ley N.° 29733 e ISO/IEC 27701:2025.`;
      window.injectCopilotPrompt(prompt, true);
      return;
    }

    const uploadTabBtn = e.target.closest("#btn-upload-file-auditor-tab");
    if (uploadTabBtn) {
      e.preventDefault();
      document.getElementById("general-file-input")?.click();
      return;
    }

    const chip = e.target.closest(".pims-prompt-chip");
    if (chip) {
      const prompt = chip.getAttribute("data-prompt");
      const inp = document.getElementById("copilot-input");
      if (inp) {
        inp.value = prompt;
        handleSendMessage();
      }
    }
  });

  document.addEventListener("contextmenu", (e) => {
    const gapItem = e.target.closest(".pims-check-item.gap");
    if (gapItem) {
      e.preventDefault();
      e.stopPropagation();
      const docCode = gapItem.getAttribute("data-doc") || state.selectedDocCode || "POL-UNSA-BIEN-v2.0";
      const num = gapItem.getAttribute("data-num") || "3";
      const title = gapItem.getAttribute("data-title") || "Destinatarios de Transferencia";
      const norm = gapItem.getAttribute("data-norm") || "Art. 18 inc. c";
      const prompt = `Auditoría Documental: Subsanar omisión normativa de [${num}. ${title}] (${norm}) en el instrumento ${docCode}. Redactar cláusula modelo conforme a Ley N.° 29733 e ISO/IEC 27701:2025.`;
      window.injectCopilotPrompt(prompt, true);
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      closeModal();
    }
  });

  const sendBtn = document.getElementById("copilot-send-btn");
  const input = document.getElementById("copilot-input");
  if (sendBtn && input) {
    sendBtn.addEventListener("click", handleSendMessage);
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter") handleSendMessage();
    });
  }

  const attachBtn = document.getElementById("copilot-attach-btn");
  const fileInput = document.getElementById("general-file-input");
  if (attachBtn && fileInput) {
    attachBtn.addEventListener("click", () => fileInput.click());
    fileInput.addEventListener("change", (e) => {
      if (e.target.files && e.target.files[0]) {
        auditUploadedFile(e.target.files[0]);
        e.target.value = "";
      }
    });
  }

  window.addEventListener("dragover", (e) => {
    e.preventDefault();
    const dropOverlay = document.getElementById("dropzone-overlay");
    if (dropOverlay) dropOverlay.classList.add("active");
  });

  window.addEventListener("dragleave", (e) => {
    if (e.relatedTarget === null) {
      const dropOverlay = document.getElementById("dropzone-overlay");
      if (dropOverlay) dropOverlay.classList.remove("active");
    }
  });

  window.addEventListener("drop", (e) => {
    e.preventDefault();
    const dropOverlay = document.getElementById("dropzone-overlay");
    if (dropOverlay) dropOverlay.classList.remove("active");
    if (e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]) {
      auditUploadedFile(e.dataTransfer.files[0]);
    }
  });
}

function setCopilotOpen(isOpen) {
  state.copilotCollapsed = !isOpen;
  localStorage.setItem("pims_copilot_open_v3", isOpen ? "true" : "false");
  const copilotAside = document.querySelector(".pims-copilot");
  if (copilotAside) copilotAside.classList.toggle("collapsed", !isOpen);
  const headerBtn = document.getElementById("btn-header-copilot");
  if (headerBtn) headerBtn.classList.toggle("active", isOpen);
}

function renderHeaderPills() {
  const container = document.getElementById("header-pills");
  if (!container) return;

  const prov = state.llmConfig.provider || "ollama";
  const mod = prov === "gemini" ? state.llmConfig.gemini_model : state.llmConfig.ollama_model;
  const copilotOpen = !state.copilotCollapsed;
  const isDark = document.documentElement.dataset.theme === "dark";

  container.innerHTML = `
      <span class="pims-status clickable" id="pill-llm-config" title="Configurar motor de IA">
        <span class="pims-status-dot idle"></span>
        <span>${prov.toUpperCase()} · ${mod || "qwen2.5-coder:7b"}</span>
        ${svgIcon("settings")}
      </span>

      <button id="btn-theme-toggle" class="pims-btn pims-btn-ghost pims-btn-sm pims-theme-toggle" title="${isDark ? "Cambiar a tema claro (Proyección)" : "Cambiar a tema oscuro"}">
        ${svgIcon(isDark ? "sun" : "moon")}
        <span>${isDark ? "Claro" : "Oscuro"}</span>
      </button>

      <button id="btn-upload-header" class="pims-btn pims-btn-secondary pims-btn-sm">
        ${svgIcon("uploadCloud")}
        <span>Subir archivo</span>
      </button>

      <button id="btn-header-copilot" class="pims-btn-copilot-trigger ${copilotOpen ? "active" : ""}" title="Abrir o cerrar el Copiloto IA">
        ${svgIcon("shield")}
        <span>Copiloto IA</span>
      </button>
    `;

  document.getElementById("btn-theme-toggle")?.addEventListener("click", () => {
    const nextDark = document.documentElement.dataset.theme !== "dark";
    if (nextDark) {
      document.documentElement.dataset.theme = "dark";
    } else {
      delete document.documentElement.dataset.theme;
    }
    try {
      localStorage.setItem("pims_theme", nextDark ? "dark" : "light");
    } catch (e) {}
    const gestitelLink = document.querySelector('a.pims-nav-item--external[target="gestitel_pims_window"]');
    if (gestitelLink) {
      const base = `${window.location.protocol}//${window.location.hostname}:8000`;
      gestitelLink.setAttribute("href", nextDark ? `${base}?theme=dark` : base);
    }
    renderHeaderPills();
  });

  document.getElementById("btn-upload-header")?.addEventListener("click", () => {
    document.getElementById("general-file-input")?.click();
  });

  document.getElementById("pill-llm-config")?.addEventListener("click", () => {
    openLLMModal();
  });

  document.getElementById("btn-header-copilot")?.addEventListener("click", () => {
    setCopilotOpen(state.copilotCollapsed);
  });
}

function renderView() {
  const container = document.getElementById("view-container");
  const crumb = document.getElementById("header-crumb");
  if (!container) return;

  if (["findings", "consents", "processes"].includes(state.currentView)) {
    state.auditSubTab = state.currentView;
    state.currentView = "audit_hub";
  } else if (state.currentView === "documents") {
    state.librarySubTab = "documents";
    state.currentView = "library";
  } else if (state.currentView === "templates") {
    state.librarySubTab = "templates";
    state.currentView = "library";
  }

  document.querySelectorAll(".pims-nav-item[data-view]").forEach(item => {
    item.classList.toggle("active", item.getAttribute("data-view") === state.currentView);
  });

  if (state.currentView === "compliance") {
    if (crumb) crumb.textContent = "Estado general";
    container.innerHTML = `
      <section data-pane="compliance">
        <header class="pims-view-head">
          <h1 class="pims-view-title">Estado general</h1>
          <p class="pims-view-lede">Panorama de cumplimiento PIMS de la UNSA bajo ISO/IEC 27701:2025 y Ley N.° 29733.</p>
        </header>
        <div id="compliance-pane-body"></div>
      </section>
    `;
    renderComplianceView(document.getElementById("compliance-pane-body"));
  } else if (state.currentView === "audit_hub") {
    const fCount = state.findings.length || (state.summary && state.summary.total_findings) || 49;
    const cCount = state.consents.length || (state.summary && state.summary.total_consents) || 76;
    const pCount = state.processes.length || 7;
    if (crumb) crumb.textContent = "Auditoría PIMS";
    container.innerHTML = `
      <section data-pane="audit_hub" class="pims-subview-container">
        <header class="pims-view-head">
          <h1 class="pims-view-title">Auditoría PIMS</h1>
          <p class="pims-view-lede">Inspección forense de hallazgos, consentimientos y determinación por proceso según ISO/IEC 27701:2025 · Ley N.° 29733.</p>
        </header>
        <div class="pims-subtabs-bar">
          <div class="pims-subtabs">
            <button class="pims-subtab ${state.auditSubTab === "findings" ? "active" : ""}" data-subtab="findings">
              <span>Hallazgos</span>
              <span class="pims-subtab-count" id="subtab-count-findings">${fCount}</span>
            </button>
            <button class="pims-subtab ${state.auditSubTab === "consents" ? "active" : ""}" data-subtab="consents">
              <span>Consentimientos</span>
              <span class="pims-subtab-count" id="subtab-count-consents">${cCount}</span>
            </button>
            <button class="pims-subtab ${state.auditSubTab === "processes" ? "active" : ""}" data-subtab="processes">
              <span>Procesos SÍ/NO</span>
              <span class="pims-subtab-count" id="subtab-count-processes">${pCount}</span>
            </button>
          </div>
        </div>
        <div id="subview-container" class="pims-subview-container"></div>
      </section>
    `;
    container.querySelectorAll(".pims-subtab").forEach(btn => {
      btn.addEventListener("click", () => {
        state.auditSubTab = btn.getAttribute("data-subtab");
        renderView();
      });
    });
    const sub = document.getElementById("subview-container");
    if (state.auditSubTab === "consents") renderConsentsView(sub);
    else if (state.auditSubTab === "processes") renderProcessesView(sub);
    else renderFindingsView(sub);
  } else if (state.currentView === "library") {
    if (crumb) crumb.textContent = "Biblioteca ISO 27701";
    container.innerHTML = `
      <section data-pane="library" class="pims-subview-container">
        <header class="pims-view-head">
          <h1 class="pims-view-title">Biblioteca ISO 27701</h1>
          <p class="pims-view-lede">Catálogo de 39 plantillas ISO/IEC 27701:2025, 15 documentos UNSA y visor comparativo de avisos y DPAs.</p>
        </header>
        <div class="pims-subtabs-bar">
          <div class="pims-subtabs">
            <button class="pims-subtab ${state.librarySubTab === "templates" ? "active" : ""}" data-subtab="templates">
              <span>Plantillas ISO 27701</span>
              <span class="pims-subtab-count">39</span>
            </button>
            <button class="pims-subtab ${state.librarySubTab === "documents" ? "active" : ""}" data-subtab="documents">
              <span>Visor Comparativo UNSA (DPAs &amp; Avisos)</span>
              <span class="pims-subtab-count">${state.documents.length || 16}</span>
            </button>
          </div>
        </div>
        <div id="subview-container" class="pims-subview-container"></div>
      </section>
    `;
    container.querySelectorAll(".pims-subtab").forEach(btn => {
      btn.addEventListener("click", () => {
        state.librarySubTab = btn.getAttribute("data-subtab");
        renderView();
      });
    });
    const sub = document.getElementById("subview-container");
    if (state.librarySubTab === "documents") renderDocumentsView(sub);
    else renderTemplatesView(sub);
  } else if (state.currentView === "auditor") {
    if (crumb) crumb.textContent = "Auditar archivos";
    container.innerHTML = `
      <section data-pane="auditor">
        <header class="pims-view-head">
          <h1 class="pims-view-title">Auditar archivos</h1>
          <p class="pims-view-lede">Verificación determinística inmediata de políticas, contratos DPA y padrones con cálculo SHA-256.</p>
        </header>
        <div id="auditor-pane-body"></div>
      </section>
    `;
    renderAuditorView(document.getElementById("auditor-pane-body"));
  }
  updateContextualPromptChips();
}

function updateContextualPromptChips() {
  const container = document.querySelector(".pims-prompt-suggestions");
  if (!container) return;

  let chips = [];
  if ((state.currentView === "audit_hub" && state.auditSubTab === "findings" && state.selectedFinding) || (state.currentView === "findings" && state.selectedFinding)) {
    const f = state.selectedFinding;
    const ruleCode = f.rule_id || f.rule || f.rule_code || "R-017";
    chips = [
      { label: `Explicar ${ruleCode}`, prompt: `Auditoría Forense PIMS: Explica detalladamente la infracción ${ruleCode} detectada en ${f.consent_code} y qué estándar ISO/IEC 27701 aplica.` },
      { label: `Remediar ${f.consent_code}`, prompt: `¿Qué acciones de remediación técnica y bitácora histórica se requieren para subsanar el hallazgo ${ruleCode} en ${f.consent_code}?` },
      { label: "Base Legal Ley 29733", prompt: `¿Cuál es la fundamentación legal y posibles observaciones de la ANPD para la infracción ${ruleCode}?` },
    ];
  } else if (state.currentView === "library" && state.librarySubTab === "templates") {
    const tplSlug = state.selectedTemplateSlug || "tpl-pims-policy";
    chips = [
      { label: `Auditar ${tplSlug}`, prompt: `Audita la plantilla ISO/IEC 27701:2025 '${tplSlug}' para la UNSA: verifica cláusulas obligatorias, brechas frente a Ley N.° 29733 y placeholders pendientes.` },
      { label: "Detectar placeholders", prompt: `¿Qué campos [entre corchetes] faltan completar en '${tplSlug}' antes de pasarla a estado Vigente ('V')?` },
      { label: "Resumen ISO 27701", prompt: `Explica brevemente para qué sirve la plantilla '${tplSlug}' dentro del PIMS de la UNSA.` },
    ];
  } else if (state.currentView === "documents" || (state.currentView === "library" && state.librarySubTab === "documents")) {
    const selectedCode = state.selectedDocCode || "POL-UNSA-BIEN-v2.0";
    chips = [
      { label: `Art. 18 en ${selectedCode}`, prompt: `Auditoría Documental: Verifica si ${selectedCode} cumple los 6 elementos obligatorios del Art. 18 de la Ley N.° 29733.` },
      { label: "¿Tiene cláusulas nulas?", prompt: `¿Presenta ${selectedCode} cláusulas abusivas o consentimiento tácito prohibido por ley?` },
      { label: "¿Cumple ISO 27701?", prompt: `¿Certificas que ${selectedCode} cumple con ISO/IEC 27701:2025 Cláusula 7.2.7?` },
    ];
  } else {
    chips = [
      { label: "Auditar Valeria Sofía", prompt: "Auditoría Forense PIMS: Evalúa la validez del consentimiento CONS-2026-UNSA-001 de Valeria Sofía Quispe Mamani en PROC-UNSA-02." },
      { label: "Modificar Sofía a 'N'", prompt: "modifica el de Valeria Sofía Quispe Mamani DNI-72849102 Bienestar Universitario Digital POL-UNSA-BIEN-v2.0 y ponlo como estado no otorgado" },
      { label: "Auditar Daniela Pinto", prompt: "Auditoría Forense PIMS: Evalúa el expediente de Daniela Stephanie Pinto Arispe (DNI 74859683) bajo el consentimiento CONS-2026-UNSA-018." },
    ];
  }

  container.innerHTML = chips.map(c => `
      <button class="pims-prompt-chip" data-prompt="${c.prompt.replace(/"/g, "&quot;")}">${c.label}</button>
    `).join("");
}

Object.assign(hooks, {
  renderView,
  renderHeaderPills,
  renderTable,
  renderKPIs,
  renderCopilotMessages,
  renderAuditStepperModal,
  renderDocumentAuditResult,
  closeModal,
  setCopilotOpen,
});

window.injectCopilotPrompt = injectCopilotPrompt;

window._audicode_viewConsent = (code) => {
  const c = state.consents.find(x => x.consent_code === code);
  if (!c) return;
  state.selectedConsent = c;
  renderConsentModal(c);
};

window._audicode_revokeConsent = async (code) => {
  if (confirm(`¿Confirma revocar el consentimiento ${code}? Se registrará en la bitácora inmutable.`)) {
    await updateConsentStatus(code, "R", "Revocado a solicitud del titular");
  }
};

window._audicode_closeModal = closeModal;

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", initDOM);
} else {
  initDOM();
}
