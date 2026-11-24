/** Copilot drawer messaging, markdown formatting, and prompt injection helpers. */

import { fetchConsents, fetchFindings } from "./api.js";
import { svgIcon } from "./icons.js";
import { state } from "./state.js";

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
  if (!text) return "";
  let s = text;

  s = s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

  const codeBlocks = [];
  s = s.replace(/```([a-zA-Z0-9_-]*)\n?([\s\S]*?)```/g, (match, lang, code) => {
    const trimmedLang = (lang || "").trim().toLowerCase();
    const cleanCode = code.replace(/^\n+|\n+$/g, "");
    const langHeader = trimmedLang ? `<div class="pims-codeblock__lang">${trimmedLang}</div>` : '';
    const html = `<div class="pims-codeblock">${langHeader}<pre><code>${cleanCode}</code></pre></div>`;
    const idx = codeBlocks.length;
    codeBlocks.push(html);
    return `__PIMS_CODEBLOCK_${idx}__`;
  });

  s = s.replace(/`([^`]+)`/g, '<code class="pims-code-inline">$1</code>');
  s = s.replace(/^### (.*$)/gim, '<h4 class="pims-md-h3">$1</h4>');
  s = s.replace(/^## (.*$)/gim, '<h3 class="pims-md-h2">$1</h3>');
  s = s.replace(/^# (.*$)/gim, '<h2 class="pims-md-h1">$1</h2>');
  s = s.replace(/^---$/gim, '<hr class="pims-md-hr"/>');
  s = s.replace(/^&gt; (.*$)/gim, '<blockquote class="pims-md-quote">$1</blockquote>');
  s = s.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
  s = s.replace(/\*([^*]+)\*/g, '<em>$1</em>');

  const lines = s.split('\n');
  let inList = false;
  const outLines = [];

  for (const line of lines) {
    const trimmed = line.trim();
    if (trimmed.startsWith('- ') || trimmed.startsWith('* ')) {
      if (!inList) {
        outLines.push('<ul class="pims-md-list">');
        inList = true;
      }
      outLines.push(`<li>${trimmed.slice(2)}</li>`);
    } else {
      if (inList) {
        outLines.push('</ul>');
        inList = false;
      }
      outLines.push(line);
    }
  }
  if (inList) {
    outLines.push('</ul>');
  }

  s = outLines.join('\n');
  s = s.replace(/\n\n+/g, '</p><p class="pims-md-p">');
  s = s.replace(/\n/g, '<br/>');

  s = s.replace(/__PIMS_CODEBLOCK_(\d+)__/g, (match, idx) => {
    return codeBlocks[parseInt(idx, 10)] || "";
  });

  s = s.replace(/<p class="pims-md-p">\s*<\/p>/g, "");
  s = s.replace(/<p class="pims-md-p">\s*(<div class="pims-codeblock">[\s\S]*?<\/div>)\s*<\/p>/g, "$1");
  s = s.replace(/<p class="pims-md-p">\s*(<ul class="pims-md-list">[\s\S]*?<\/ul>)\s*<\/p>/g, "$1");

  return `<div class="pims-md-content pims-prose"><p class="pims-md-p">${s}</p></div>`;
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
    state.copilotCollapsed = false;
    localStorage.setItem("pims_copilot_collapsed", "false");
    const copilotAside = document.querySelector(".pims-copilot");
    if (copilotAside) copilotAside.classList.remove("collapsed");
    const toggleBtn = document.getElementById("btn-toggle-copilot");
    if (toggleBtn) toggleBtn.innerHTML = svgIcon("chevronRight");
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
