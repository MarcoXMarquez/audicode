/** Consent Engine REST API client and UI refresh triggers. */

import { hooks, state } from "./state.js";

export async function fetchHealth() {
  try {
    const res = await fetch("/api/ce/health");
    return await res.json();
  } catch (e) {
    console.error("fetchHealth error:", e);
    return null;
  }
}

export async function fetchConsents() {
  try {
    const res = await fetch("/api/ce/consents");
    const data = await res.json();
    state.consents = data.consents || [];
    hooks.renderTable();
    hooks.renderKPIs();
    if (state.currentView === "compliance" || state.currentView === "audit_hub") hooks.renderView();
  } catch (e) {
    console.error("fetchConsents error:", e);
  }
}

export function updateNavigationBadges() {
  if (state.summary) {
    const kpiScoreBadge = document.getElementById("nav-kpi-score");
    if (kpiScoreBadge) kpiScoreBadge.textContent = `${state.summary.compliance_score}%`;
    const findingsBadge = document.getElementById("nav-count-findings");
    if (findingsBadge) findingsBadge.textContent = state.summary.total_findings;
    const subFindings = document.getElementById("subtab-count-findings");
    if (subFindings) subFindings.textContent = state.summary.total_findings;
    const subConsents = document.getElementById("subtab-count-consents");
    if (subConsents) subConsents.textContent = state.summary.total_consents;
    const subProcs = document.getElementById("subtab-count-processes");
    if (subProcs && state.processes) subProcs.textContent = state.processes.length || 6;
  }
}

export async function fetchSummary() {
  try {
    const res = await fetch("/api/ce/summary");
    state.summary = await res.json();
    updateNavigationBadges();
    if (state.currentView === "compliance") {
      hooks.renderView();
    }
  } catch (e) {
    console.error("fetchSummary error:", e);
  }
}

export async function fetchRecentHistory() {
  try {
    const res = await fetch("/api/ce/history/recent?limit=15");
    const data = await res.json();
    state.recentHistory = data.history || [];
    if (state.currentView === "compliance") {
      hooks.renderView();
    }
  } catch (e) {
    console.error("fetchRecentHistory error:", e);
  }
}

export async function fetchProcesses() {
  try {
    const res = await fetch("/api/ce/processes/determination");
    const data = await res.json();
    state.processes = data.processes || [];
    if (state.currentView === "processes" || (state.currentView === "audit_hub" && state.auditSubTab === "processes")) hooks.renderView();
  } catch (e) {
    console.error("fetchProcesses error:", e);
  }
}

export async function fetchFindings() {
  try {
    const res = await fetch("/api/ce/findings");
    const data = await res.json();
    state.findings = data.findings || [];
    hooks.renderKPIs();
    if (state.currentView === "compliance" || state.currentView === "findings" || state.currentView === "audit_hub") hooks.renderView();
  } catch (e) {
    console.error("fetchFindings error:", e);
  }
}

export async function fetchDocuments() {
  try {
    const res = await fetch("/api/ce/documents");
    const data = await res.json();
    state.documents = data.documents || [];
  } catch (e) {
    console.error("fetchDocuments error:", e);
  }
}

export async function fetchLLMConfig() {
  try {
    const res = await fetch("/api/ce/llm-config");
    state.llmConfig = await res.json();
    hooks.renderHeaderPills();
  } catch (e) {
    console.error("fetchLLMConfig error:", e);
  }
}

export async function updateConsentStatus(consentCode, newStatus, reason = "Actualización via Interfaz AudiCode") {
  try {
    const res = await fetch(`/api/ce/consents/${consentCode}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        patch: { status: newStatus },
        reason: reason,
        actor: "audicode_ui"
      })
    });
    const data = await res.json();
    await fetchConsents();
    await fetchFindings();
    return data;
  } catch (e) {
    console.error("updateConsentStatus error:", e);
    return null;
  }
}

export async function auditUploadedFile(file) {
  state.isAuditing = true;
  state.auditStep = 1; // Ingestion
  hooks.renderAuditStepperModal(file.name);

  const formData = new FormData();
  formData.append("file", file);

  try {
    setTimeout(() => {
      state.auditStep = 2; // Rules evaluation
      hooks.renderAuditStepperModal(file.name);
    }, 350);

    const res = await fetch("/api/ce/audit/document", {
      method: "POST",
      body: formData
    });
    const data = await res.json();

    setTimeout(() => {
      state.auditStep = 3; // Hash verification
      hooks.renderAuditStepperModal(file.name);
    }, 700);

    setTimeout(() => {
      state.auditStep = 4; // Final verdict
      state.isAuditing = false;
      state.lastAuditReport = data;
      hooks.renderDocumentAuditResult(data);

      const verdictBadge = data.verdict === "CONFORME" ? "[CONFORME]" : (data.verdict === "BLOQUEADO" ? "[BLOQUEADO]" : "[OBSERVADO]");
      const summaryText = `**Auditoría de Archivo:** \`${data.filename}\`\n\n` +
        `- **Tipo:** ${data.document_type_label || data.document_type}\n` +
        `- **Dictamen:** **${verdictBadge}** (Score: ${data.score || 0}/100)\n` +
        `- **Resumen:** ${data.summary || "Auditoría completada."}\n` +
        `- **Hash SHA-256:** \`${(data.evidence_hash || "").slice(0, 24)}...\``;

      state.chatMessages.push({
        sender: "agent",
        text: summaryText,
        tool: "document_auditor",
        citations: [data.filename]
      });
      hooks.renderCopilotMessages();

      fetchConsents();
      fetchFindings();
    }, 1100);
  } catch (e) {
    console.error("auditUploadedFile error:", e);
    state.isAuditing = false;
    hooks.closeModal();
    alert("Error al auditar el archivo: " + e.message);
  }
}

export const api = {
  async listPimsTemplates(role = "", fileType = "") {
    const params = new URLSearchParams();
    if (role) params.set("role", role);
    if (fileType) params.set("file_type", fileType);
    const res = await fetch(`/api/ce/pims-templates?${params.toString()}`);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  },
  async previewPimsTemplate(slug) {
    const res = await fetch(`/api/ce/pims-templates/${encodeURIComponent(slug)}/preview`);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  },
  getTemplateDownloadUrl(slug, source = "auto") {
    return `/api/ce/pims-templates/${encodeURIComponent(slug)}/download?source=${encodeURIComponent(source)}`;
  },
  async instantiatePimsTemplate(slug, context = {}, stripNotes = false) {
    const res = await fetch(`/api/ce/pims-templates/${encodeURIComponent(slug)}/instantiate`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ context, strip_template_notes: stripNotes }),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  },
  async remediatePimsTemplate(templateSlug, gaps = []) {
    const res = await fetch("/api/ce/pims-templates/remediate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ template_slug: templateSlug, gaps }),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  },
  async auditPimsTemplate(payload) {
    const res = await fetch("/api/ce/pims-templates/audit", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  },
};
