/** Copilot drawer messaging, markdown formatting, and prompt injection helpers. */

import { fetchConsents, fetchFindings } from "./api.js";
import { svgIcon } from "./icons.js";
import { renderCleanMarkdown } from "./markdown.js";
import { hooks, state } from "./state.js";

export function getFriendlyToolName(tool) {
  if (!tool) return null;
  const toolMap = {
    "system_init": "Inicio de Sesión PIMS",
    "deterministic_router:consent_update": "Compuerta de Actualización (Audit Gate)",
    "consent_update": "Compuerta de Actualización (Audit Gate)",
    "semantic_agent:titular_profile": "Expediente del Titular PIMS",
    "titular_profile": "Expediente del Titular PIMS",
    "clarification_engine:confirmed": "Verificación Asistida de Expediente",
    "clarification_engine:prompt": "Aclaración Proactiva",
    "deterministic_router:process_determination": "Determinación de Licitud (SK-C01)",
    "process_determination": "Determinación de Licitud (SK-C01)",
    "deterministic_router:query_document": "Ficha Técnica Documental PIMS",
    "query_document": "Ficha Técnica Documental PIMS",
    "deterministic_router:query_titular": "Consulta de Titular PIMS",
    "audit_guard:zero_certification_rule": "Regla Deontológica (Zero-Certification)",
    "document_auditor": "Auditor Forense Documental (ISO 27701)",
    "llm_adapter:grounded": "Copiloto Asistencial PIMS",
    "llm_adapter": "Copiloto Asistencial PIMS"
  };
  return toolMap[tool] || tool.replace(/^[a-z_]+:/, "").replace(/_/g, " ").replace(/\b\w/g, l => l.toUpperCase());
}

export function formatMarkdown(text) {
  return renderCleanMarkdown(text, { highlightPlaceholders: false, containerClass: "pims-md-content pims-prose pims-tpl-md" });
}

export function renderCopilotMessages() {
  const container = document.getElementById("copilot-messages");
  if (!container) return;

  container.innerHTML = state.chatMessages.map(m => {
    const isUser = m.sender === "user";
    const friendlyTool = !isUser && m.tool ? getFriendlyToolName(m.tool) : null;

    return `
      <div class="pims-msg ${isUser ? 'user' : 'agent'}">
        <div class="pims-msg-bubble">
          ${formatMarkdown(m.text)}
        </div>
        ${friendlyTool ? `<div class="pims-tool-badge">${svgIcon("shield")} <span>${friendlyTool}</span></div>` : ''}
      </div>
    `;
  }).join("");

  container.scrollTop = container.scrollHeight;
}

export async function handleSendMessage() {
  const input = document.getElementById("copilot-input");
  if (!input || !input.value.trim()) return;

  const userText = input.value.trim();
  input.value = "";

  state.chatMessages.push({ sender: "user", text: userText });
  renderCopilotMessages();

  try {
    const res = await fetch("/api/v1/gestitel/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        message: userText,
        conversation_history: state.chatMessages.map(m => ({
          role: m.sender === "user" ? "user" : "assistant",
          content: m.text
        }))
      })
    });

    const data = await res.json();
    state.chatMessages.push({
      sender: "agent",
      text: data.reply || "Sin respuesta.",
      tool: data.tool_used || "router",
      citations: data.citations || []
    });

    renderCopilotMessages();
    fetchConsents();
    fetchFindings();
  } catch (e) {
    console.error("handleSendMessage error:", e);
    state.chatMessages.push({
      sender: "agent",
      text: "Error de comunicación con el motor de consentimiento: " + e.message,
      tool: "error"
    });
    renderCopilotMessages();
  }
}

export function injectCopilotPrompt(promptText, autoSend = true) {
  if (!promptText || !promptText.trim()) return;

  if (state.copilotCollapsed) {
    hooks.setCopilotOpen(true);
  }

  const input = document.getElementById("copilot-input");
  if (input) {
    input.value = promptText.trim();
    input.focus();
    if (autoSend) {
      setTimeout(() => {
        handleSendMessage();
      }, 250);
    }
  }
}
