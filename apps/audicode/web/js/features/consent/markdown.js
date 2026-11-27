/** Shared, zero-residue Markdown renderer for AudiCode (tables, inline formatting, quotes, links, placeholders). */

export function escapeHtml(raw) {
  return String(raw == null ? "" : raw)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function sanitizeUrl(url) {
  const u = String(url || "").trim();
  if (/^(https?:\/\/|\/|#)/i.test(u)) return u;
  return "#";
}

function formatInline(raw, { highlightPlaceholders = false } = {}) {
  let s = String(raw || "");
  s = s.replace(/\[\^[^\]]+\]/g, "");

  const codeTokens = [];
  s = s.replace(/`([^`]+)`/g, (_, code) => {
    const idx = codeTokens.length;
    codeTokens.push(`<code class="pims-code-inline">${escapeHtml(code)}</code>`);
    return `__PIMS_CODE_${idx}__`;
  });

  const linkTokens = [];
  s = s.replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_, label, href) => {
    const idx = linkTokens.length;
    linkTokens.push(
      `<a href="${escapeHtml(sanitizeUrl(href))}" target="_blank" rel="noopener noreferrer" class="pims-inline-link">${escapeHtml(label)}</a>`
    );
    return `__PIMS_LINK_${idx}__`;
  });

  s = escapeHtml(s);
  s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  s = s.replace(/\*([^*]+)\*/g, "<em>$1</em>");

  if (highlightPlaceholders) {
    s = s.replace(/(\[(?!\^)[^\]]{2,80}\])/g, '<span class="pims-placeholder-chip">$1</span>');
  }

  s = s.replace(/__PIMS_LINK_(\d+)__/g, (_, i) => linkTokens[Number(i)] || "");
  s = s.replace(/__PIMS_CODE_(\d+)__/g, (_, i) => codeTokens[Number(i)] || "");
  return s;
}

export function renderCleanMarkdown(mdText, opts = {}) {
  const { highlightPlaceholders = true, containerClass = "pims-tpl-md pims-prose" } = opts;
  if (!mdText || !String(mdText).trim()) {
    return '<p class="pims-empty-state">Vista previa no disponible.</p>';
  }

  const cleanInput = String(mdText)
    .replace(/\r\n/g, "\n")
    .replace(/^\[\^[^\]]+\]:.*$/gm, "")
    .replace(/\[\^[^\]]+\]/g, "");

  const lines = cleanInput.split("\n");
  const out = [];
  let inList = null; // 'ul' | 'ol' | null
  let inQuote = false;
  let inCode = false;
  let codeLang = "";
  let codeBuf = [];
  let tableHeader = null;
  let tableRows = [];

  const closeList = () => {
    if (inList) {
      out.push(`</${inList}>`);
      inList = null;
    }
  };
  const closeQuote = () => {
    if (inQuote) {
      out.push("</blockquote>");
      inQuote = false;
    }
  };
  const flushTable = () => {
    if (!tableHeader) return;
    const nonEmptyRows = tableRows.filter(r => r.some(c => c.trim() !== ""));
    out.push('<div class="pims-md-table-wrap"><table><thead><tr>');
    tableHeader.forEach(c => out.push(`<th>${formatInline(c, { highlightPlaceholders })}</th>`));
    out.push("</tr></thead><tbody>");
    if (nonEmptyRows.length === 0) {
      out.push(`<tr><td colspan="${tableHeader.length}" class="pims-td-empty">Tabla de formato base ISO 27701 (se completa al instanciar con datos UNSA)</td></tr>`);
    } else {
      nonEmptyRows.forEach(row => {
        out.push("<tr>");
        for (let i = 0; i < tableHeader.length; i++) {
          out.push(`<td>${formatInline(row[i] || "", { highlightPlaceholders })}</td>`);
        }
        out.push("</tr>");
      });
    }
    out.push("</tbody></table></div>");
    tableHeader = null;
    tableRows = [];
  };

  for (const rawLine of lines) {
    const trimmed = rawLine.trim();

    if (trimmed.startsWith("```")) {
      closeList();
      closeQuote();
      flushTable();
      if (!inCode) {
        inCode = true;
        codeLang = trimmed.slice(3).trim();
        codeBuf = [];
      } else {
        const hdr = codeLang ? `<div class="pims-codeblock__lang">${escapeHtml(codeLang)}</div>` : "";
        out.push(`<div class="pims-codeblock">${hdr}<pre><code>${escapeHtml(codeBuf.join("\n"))}</code></pre></div>`);
        inCode = false;
        codeLang = "";
        codeBuf = [];
      }
      continue;
    }
    if (inCode) {
      codeBuf.push(rawLine);
      continue;
    }

    if (!trimmed) {
      closeList();
      closeQuote();
      flushTable();
      continue;
    }

    if (/^(-{3,}|\*{3,}|_{3,})$/.test(trimmed)) {
      closeList();
      closeQuote();
      flushTable();
      out.push('<hr class="pims-md-hr" />');
      continue;
    }

    if (trimmed.startsWith("|") && trimmed.endsWith("|")) {
      closeList();
      closeQuote();
      const cells = trimmed.slice(1, -1).split("|").map(c => c.trim());
      if (cells.every(c => /^[-:\s]+$/.test(c))) {
        continue;
      }
      if (!tableHeader) {
        tableHeader = cells;
      } else {
        tableRows.push(cells);
      }
      continue;
    } else {
      flushTable();
    }

    if (trimmed.startsWith(">")) {
      closeList();
      if (!inQuote) {
        out.push('<blockquote class="pims-md-quote">');
        inQuote = true;
      }
      out.push(`<p>${formatInline(trimmed.replace(/^>\s?/, ""), { highlightPlaceholders })}</p>`);
      continue;
    } else {
      closeQuote();
    }

    const hMatch = trimmed.match(/^(#{1,4})\s+(.*)$/);
    if (hMatch) {
      closeList();
      const lvl = hMatch[1].length;
      out.push(`<h${lvl}>${formatInline(hMatch[2], { highlightPlaceholders })}</h${lvl}>`);
      continue;
    }

    if (/^[-*]\s+/.test(trimmed)) {
      if (inList !== "ul") {
        closeList();
        out.push('<ul class="pims-md-list">');
        inList = "ul";
      }
      out.push(`<li>${formatInline(trimmed.replace(/^[-*]\s+/, ""), { highlightPlaceholders })}</li>`);
      continue;
    }

    if (/^\d+\.\s+/.test(trimmed)) {
      if (inList !== "ol") {
        closeList();
        out.push('<ol class="pims-md-list pims-md-list--ol">');
        inList = "ol";
      }
      out.push(`<li>${formatInline(trimmed.replace(/^\d+\.\s+/, ""), { highlightPlaceholders })}</li>`);
      continue;
    }

    closeList();
    out.push(`<p>${formatInline(trimmed, { highlightPlaceholders })}</p>`);
  }

  closeList();
  closeQuote();
  flushTable();
  if (inCode) {
    out.push(`<div class="pims-codeblock"><pre><code>${escapeHtml(codeBuf.join("\n"))}</code></pre></div>`);
  }
  return `<div class="${containerClass}">${out.join("")}</div>`;
}
