/** Biblioteca Interactiva ISO/IEC 27701:2025 (39 Plantillas + 9 Documentos UNSA). */

import { api } from "../api.js";
import { svgIcon } from "../icons.js";
import { escapeHtml, renderCleanMarkdown } from "../markdown.js";
import { state } from "../state.js";

export async function renderTemplatesView(container) {
  container.innerHTML = `<div class="pims-empty-state">Cargando Biblioteca ISO/IEC 27701:2025...</div>`;

  let templates = state.pimsTemplates || [];
  try {
    const data = await api.listPimsTemplates();
    templates = data.templates || [];
    state.pimsTemplates = templates;
  } catch (e) {
    container.innerHTML = `<div class="pims-callout pims-callout--danger">Error cargando plantillas: ${escapeHtml(e.message)}</div>`;
    return;
  }

  let filterMode = "unsa"; // 'unsa' | 'all' | 'blank' | 'docx' | 'xlsx'
  let roleFilter = "ALL";
  let searchQuery = "";

  if (!state.selectedTemplateSlug) {
    const firstUnsa = templates.find(t => t.unsa_filled);
    state.selectedTemplateSlug = (firstUnsa || templates[0] || {}).slug || null;
  }

  const unsaTotal = templates.filter(t => t.unsa_filled).length;
  const blankTotal = templates.length - unsaTotal;

  container.innerHTML = `
    <div class="pims-tpl-shell">
      <div class="pims-tpl-toolbar">
        <div class="pims-search-wrapper pims-tpl-search">
          <span class="pims-search-icon">${svgIcon("search")}</span>
          <input type="text" id="tpl-search-input" class="pims-input pims-search-input" placeholder="Buscar plantilla, código o cláusula ISO..." />
        </div>

        <div class="pims-tpl-filters">
          <button class="pims-tpl-pill active" data-mode="unsa">Llenadas UNSA (${unsaTotal})</button>
          <button class="pims-tpl-pill" data-mode="all">Todas (${templates.length})</button>
          <button class="pims-tpl-pill" data-mode="blank">Formatos Base (${blankTotal})</button>
          <button class="pims-tpl-pill" data-mode="docx">Word (.docx)</button>
          <button class="pims-tpl-pill" data-mode="xlsx">Excel (.xlsx)</button>
          <select id="tpl-role-select" class="pims-select pims-select--sm">
            <option value="ALL">Todos los roles</option>
            <option value="CONTROLLER">PII Controller</option>
            <option value="PROCESSOR">PII Processor</option>
          </select>
        </div>
      </div>

      <div class="pims-tpl-layout">
        <div class="pims-tpl-list" id="tpl-master-list"></div>
        <div class="pims-tpl-detail" id="tpl-detail-pane"></div>
      </div>
    </div>
  `;

  const listEl = container.querySelector("#tpl-master-list");
  const detailEl = container.querySelector("#tpl-detail-pane");
  const gestitelUrl = `${window.location.protocol}//${window.location.hostname}:8000/?tab=pims-templates`;

  const getFiltered = () => {
    const roleMap = { CONTROLLER: ["A", "C", "BOTH", "CONTROLLER"], PROCESSOR: ["A", "P", "BOTH", "PROCESSOR"] };
    const q = searchQuery.trim().toLowerCase();
    return templates.filter(t => {
      const fmt = (t.file_format || t.file_type || "").toLowerCase();
      const roleVal = t.pims_role || t.role_scope || "A";
      if (filterMode === "unsa" && !t.unsa_filled) return false;
      if (filterMode === "blank" && t.unsa_filled) return false;
      if (filterMode === "docx" && fmt !== "docx") return false;
      if (filterMode === "xlsx" && fmt !== "xlsx") return false;
      if (roleFilter !== "ALL" && !(roleMap[roleFilter] || ["A", "BOTH"]).includes(roleVal)) return false;
      if (q) {
        const hay = [
          t.title,
          t.template_code,
          t.slug,
          t.phase_label,
          (t.iso_clauses || []).join(" "),
        ].join(" ").toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  };

  const renderDetail = async (slug) => {
    const tpl = templates.find(t => t.slug === slug);
    if (!tpl) {
      detailEl.innerHTML = `<div class="pims-empty-state">Selecciona una plantilla de la lista para ver su propósito y contenido.</div>`;
      return;
    }

    detailEl.innerHTML = `<div class="pims-empty-state">Cargando vista previa de ${escapeHtml(tpl.title)}...</div>`;

    let preview;
    try {
      preview = await api.previewPimsTemplate(slug);
    } catch (e) {
      detailEl.innerHTML = `<div class="pims-callout pims-callout--danger">No se pudo cargar la vista previa: ${escapeHtml(e.message)}</div>`;
      return;
    }

    const fmt = (preview.file_format || "docx").toUpperCase();
    const dlSource = preview.unsa_filled ? "unsa" : "auto";
    const downloadHref = api.getTemplateDownloadUrl(slug, dlSource);
    const clausesHtml = (preview.iso_clauses || []).map(c => `<span class="pims-tpl-chip">ISO ${escapeHtml(c)}</span>`).join("");
    const lawHtml = (preview.law_29733_refs || []).map(l => `<span class="pims-tpl-chip">${escapeHtml(l)}</span>`).join("");

    detailEl.innerHTML = `
      <div class="pims-tpl-detail-header">
        <div class="pims-tpl-title-row">
          <div>
            <div class="pims-tpl-meta-row">
              <span class="pims-tpl-fmt-tag">${escapeHtml(preview.template_code || slug)}</span>
              <span class="pims-tpl-fmt-tag">${fmt}</span>
              <span class="pims-tpl-fmt-tag">Rol: ${escapeHtml(preview.pims_role)}</span>
              ${preview.unsa_filled
                ? `<span class="pims-tpl-unsa-tag">Llenado UNSA · ${escapeHtml(preview.unsa_file_name || "Datos sintéticos")}</span>`
                : `<span class="pims-tpl-fmt-tag">Plantilla Base ISO 27701</span>`}
            </div>
            <h3>${escapeHtml(preview.title)}</h3>
          </div>
        </div>

        <div class="pims-tpl-purpose">
          <div class="pims-tpl-purpose-label">¿Para qué sirve esta plantilla en el PIMS UNSA?</div>
          <div class="pims-tpl-purpose-text">${escapeHtml(preview.purpose_summary)}</div>
          ${(clausesHtml || lawHtml) ? `<div class="pims-tpl-chips">${clausesHtml}${lawHtml}</div>` : ""}
        </div>

        <div class="pims-tpl-actions">
          <button id="btn-tpl-audit-ai" class="pims-btn pims-btn-primary pims-btn-sm">
            ${svgIcon("shield")}
            <span>Auditar con Agente IA</span>
          </button>
          <a href="${downloadHref}" download class="pims-btn pims-btn-secondary pims-btn-sm">
            ${svgIcon("fileText")}
            <span>Descargar .${fmt.toLowerCase()}</span>
          </a>
          <button id="btn-tpl-remediate" class="pims-btn pims-btn-secondary pims-btn-sm">
            ${svgIcon("check")}
            <span>Cláusulas Modelo</span>
          </button>
          <button id="btn-tpl-instantiate" class="pims-btn pims-btn-ghost pims-btn-sm">
            ${svgIcon("zap")}
            <span>Instanciar UNSA</span>
          </button>
          <a href="${gestitelUrl}" target="gestitel_pims_window" class="pims-btn pims-btn-ghost pims-btn-sm pims-tpl-actions-end">
            ${svgIcon("externalLink")}
            <span>Gestionar en GESTITEL</span>
          </a>
        </div>

        <div id="tpl-inline-feedback" class="is-hidden"></div>
      </div>

      <div id="tpl-remed-drawer" class="is-hidden"></div>

      <div class="pims-tpl-preview">
        <div class="pims-tpl-preview-meta">
          <span>Vista previa del documento (${preview.preview_source === "unsa_filled" ? "Documento UNSA con datos sintéticos" : "Estructura base ISO/IEC 27701:2025"})</span>
          <span>${(preview.placeholder_schema || []).length} campos configurables</span>
        </div>
        ${renderCleanMarkdown(preview.markdown, { highlightPlaceholders: true })}
      </div>
    `;

    const feedbackEl = detailEl.querySelector("#tpl-inline-feedback");
    const remedEl = detailEl.querySelector("#tpl-remed-drawer");

    detailEl.querySelector("#btn-tpl-audit-ai")?.addEventListener("click", () => {
      const clausesTxt = (preview.iso_clauses || []).join(", ") || "ISO/IEC 27701:2025";
      const prompt = `Audita la plantilla/documento "${preview.title}" (${preview.template_code || slug}, ${preview.unsa_filled ? "versión UNSA " + preview.unsa_file_name : "plantilla base"}). Evalúa su cumplimiento frente a ${clausesTxt} y la Ley N.° 29733, señala qué datos críticos debe validar el auditor y detecta si existen placeholders o brechas.`;
      window.injectCopilotPrompt(prompt, true);
    });

    detailEl.querySelector("#btn-tpl-instantiate")?.addEventListener("click", async () => {
      feedbackEl.classList.remove("is-hidden");
      feedbackEl.innerHTML = `<div class="pims-tpl-toast"><span>Generando instancia UNSA para ${escapeHtml(preview.title)}...</span></div>`;
      try {
        const res = await api.instantiatePimsTemplate(slug, {});
        const instHref = api.getTemplateDownloadUrl(slug, "instance");
        feedbackEl.innerHTML = `
          <div class="pims-tpl-toast">
            <span>Instancia generada correctamente (${res.placeholder_count ?? 0} campos pendientes por completar).</span>
            <a href="${instHref}" download class="pims-btn pims-btn-success pims-btn-sm">Descargar copia</a>
          </div>
        `;
      } catch (err) {
        feedbackEl.innerHTML = `<div class="pims-tpl-toast error"><span>Error al instanciar: ${escapeHtml(err.message)}</span></div>`;
      }
    });

    detailEl.querySelector("#btn-tpl-remediate")?.addEventListener("click", async () => {
      if (!remedEl.classList.contains("is-hidden")) {
        remedEl.classList.add("is-hidden");
        return;
      }
      remedEl.className = "pims-tpl-remed-panel";
      remedEl.innerHTML = `<div class="pims-empty-state">Cargando cláusulas modelo ISO/IEC 27701 (0-Tokens)...</div>`;
      try {
        const res = await api.remediatePimsTemplate(slug, []);
        const clauses = res.suggested_clauses || [];
        remedEl.innerHTML = `
          <div class="pims-tpl-remed-head">
            <span class="pims-eyebrow">Cláusulas Modelo Recomendadas (0-Tokens)</span>
            <button id="btn-close-remed" class="pims-btn pims-btn-ghost pims-btn-sm">Cerrar</button>
          </div>
          ${clauses.length === 0
            ? `<div class="pims-tpl-remed-item">Sin cláusulas adicionales requeridas.</div>`
            : clauses.map(c => `<div class="pims-tpl-remed-item">${escapeHtml(c)}</div>`).join("")}
        `;
        remedEl.querySelector("#btn-close-remed")?.addEventListener("click", () => {
          remedEl.classList.add("is-hidden");
        });
      } catch (err) {
        remedEl.innerHTML = `<div class="pims-callout pims-callout--danger">Error cargando cláusulas: ${escapeHtml(err.message)}</div>`;
      }
    });
  };

  const renderList = () => {
    const items = getFiltered();
    if (items.length === 0) {
      listEl.innerHTML = `<div class="pims-empty-state">No hay plantillas que coincidan con el filtro.</div>`;
      return;
    }

    const groups = new Map();
    items.forEach(t => {
      const g = t.phase_label || "General";
      if (!groups.has(g)) groups.set(g, []);
      groups.get(g).push(t);
    });

    const html = [];
    for (const [groupName, groupItems] of groups.entries()) {
      html.push(`<div class="pims-tpl-group-header"><span>${escapeHtml(groupName)}</span><span class="pims-tpl-group-count">${groupItems.length}</span></div>`);
      groupItems.forEach(t => {
        const isActive = t.slug === state.selectedTemplateSlug;
        const fmt = (t.file_format || t.file_type || "docx").toUpperCase();
        html.push(`
          <button type="button" class="pims-tpl-item ${isActive ? "active" : ""}" data-slug="${escapeHtml(t.slug)}">
            <div class="pims-tpl-item-top">
              <span>#${String(t.id || t.order_index || 0).padStart(2, "0")} · ${escapeHtml(t.pims_role || "A")}</span>
              <span class="pims-tpl-badges">
                ${t.unsa_filled ? `<span class="pims-tpl-unsa-tag">UNSA</span>` : ""}
                <span class="pims-tpl-fmt-tag">${fmt}</span>
              </span>
            </div>
            <div class="pims-tpl-item-title">${escapeHtml(t.title)}</div>
          </button>
        `);
      });
    }
    listEl.innerHTML = html.join("");

    listEl.querySelectorAll(".pims-tpl-item").forEach(btn => {
      btn.addEventListener("click", () => {
        state.selectedTemplateSlug = btn.getAttribute("data-slug");
        listEl.querySelectorAll(".pims-tpl-item").forEach(x => x.classList.remove("active"));
        btn.classList.add("active");
        renderDetail(state.selectedTemplateSlug);
      });
    });
  };

  container.querySelectorAll(".pims-tpl-pill").forEach(pill => {
    pill.addEventListener("click", () => {
      container.querySelectorAll(".pims-tpl-pill").forEach(p => p.classList.remove("active"));
      pill.classList.add("active");
      filterMode = pill.getAttribute("data-mode");
      renderList();
    });
  });

  container.querySelector("#tpl-role-select")?.addEventListener("change", (e) => {
    roleFilter = e.target.value;
    renderList();
  });

  container.querySelector("#tpl-search-input")?.addEventListener("input", (e) => {
    searchQuery = e.target.value;
    renderList();
  });

  renderList();
  renderDetail(state.selectedTemplateSlug);
}
