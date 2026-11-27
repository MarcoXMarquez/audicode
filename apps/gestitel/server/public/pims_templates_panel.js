/* GESTITEL PIMS — Panel de Gestión de las 39 Plantillas ISO/IEC 27701:2025 e Instancias UNSA */
(function () {
  "use strict";

  var STYLE_ID = "gt-pims-panel-styles";
  var OVERLAY_ID = "gt-pims-panel-overlay";
  var SIDEBAR_BTN_ID = "gt-sidebar-pims-templates-btn";

  function esc(val) {
    return String(val == null ? "" : val)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function injectStyles() {
    /* Styles live in /static/assets/editorial-theme.css */
  }

  var state = {
    open: false,
    tab: "instances",
    instances: [],
    templates: [],
    roadmap: { steps: [], completed_count: 0, total_steps: 15 },
    query: "",
    statusFilter: "ALL",
    roleFilter: "ALL",
    toast: null,
  };

  function statusLabel(st) {
    if (st === "V") return "Vigente (V)";
    if (st === "R") return "En Revisión (R)";
    if (st === "B") return "Borrador (B)";
    return st || "B";
  }

  function audicodeBase() {
    return window.location.protocol + "//" + window.location.hostname + ":7000";
  }

  async function fetchData() {
    try {
      var results = await Promise.all([
        fetch("/api/pims-instances/"),
        fetch("/api/pims-templates/"),
        fetch("/api/pims-roadmap/"),
      ]);
      if (results[0].ok) {
        var d0 = await results[0].json();
        state.instances = d0.instances || [];
      }
      if (results[1].ok) {
        var d1 = await results[1].json();
        state.templates = d1.templates || [];
      }
      if (results[2].ok) {
        state.roadmap = await results[2].json();
      }
    } catch (e) {
      state.toast = { err: true, text: "Error cargando datos PIMS: " + e.message };
    }
  }

  function ensureOverlay() {
    var el = document.getElementById(OVERLAY_ID);
    if (!el) {
      el = document.createElement("div");
      el.id = OVERLAY_ID;
      document.body.appendChild(el);
    }
    return el;
  }

  function render() {
    var el = ensureOverlay();
    if (!state.open) {
      el.classList.remove("open");
      return;
    }
    el.classList.add("open");

    var tplById = {};
    state.templates.forEach(function (t) {
      tplById[t.id] = t;
    });

    var bodyHtml = "";
    if (state.toast) {
      bodyHtml +=
        '<div class="gt-pims-toast ' + (state.toast.err ? "err" : "") + '">' +
        "<span>" + esc(state.toast.text) + "</span>" +
        '<button class="gt-pims-btn gt-pims-btn--xs" id="gt-pims-close-toast">Cerrar</button>' +
        "</div>";
    }

    if (state.tab === "instances") {
      var q = state.query.trim().toLowerCase();
      var rows = state.instances.filter(function (inst) {
        if (state.statusFilter !== "ALL" && inst.status !== state.statusFilter) return false;
        var tpl = tplById[inst.template_id] || {};
        if (q) {
          var hay = ((inst.instance_code || "") + " " + (tpl.title || "") + " " + (tpl.slug || "")).toLowerCase();
          if (hay.indexOf(q) === -1) return false;
        }
        return true;
      });

      bodyHtml +=
        '<div class="gt-pims-toolbar">' +
        '  <input id="gt-pims-search" class="gt-pims-input" placeholder="Buscar instancia UNSA..." value="' + esc(state.query) + '" />' +
        '  <select id="gt-pims-status" class="gt-pims-select">' +
        '    <option value="ALL"' + (state.statusFilter === "ALL" ? " selected" : "") + ">Todos los estados (" + state.instances.length + ")</option>" +
        '    <option value="R"' + (state.statusFilter === "R" ? " selected" : "") + ">En Revisión (R)</option>" +
        '    <option value="B"' + (state.statusFilter === "B" ? " selected" : "") + ">Borrador (B)</option>" +
        '    <option value="V"' + (state.statusFilter === "V" ? " selected" : "") + ">Vigente (V)</option>" +
        "  </select>" +
        "</div>" +
        '<div class="gt-pims-table-wrap"><table class="gt-pims-table"><thead><tr>' +
        '<th>Código UNSA</th><th>Plantilla / Documento</th><th>Estado</th><th>Completitud</th><th class="gt-pims-th-right">Acciones</th>' +
        "</tr></thead><tbody>" +
        (rows.length === 0
          ? '<tr><td colspan="5" class="gt-pims-td-empty">No hay instancias que coincidan con el filtro.</td></tr>'
          : rows
              .map(function (inst) {
                var tpl = tplById[inst.template_id] || {};
                var slug = tpl.slug || "";
                var pct = Math.round(Number(inst.completeness_pct || 0));
                var darkParam = document.documentElement.dataset.theme === "dark" ? "&theme=dark" : "";
                var auditUrl = audicodeBase() + "/?view=templates" + (slug ? "&slug=" + encodeURIComponent(slug) : "") + darkParam;
                return (
                  "<tr>" +
                  '<td class="gt-pims-td-code">' + esc(inst.instance_code) + "</td>" +
                  '<td><div class="gt-pims-td-title">' + esc(tpl.title || "Plantilla #" + inst.template_id) + '</div><div class="gt-pims-td-sub">' + esc(slug) + "</div></td>" +
                  '<td><span class="gt-pims-badge gt-pims-badge-' + esc(inst.status || "B") + '">' + esc(statusLabel(inst.status)) + "</span></td>" +
                  "<td>" + pct + "%</td>" +
                  '<td class="gt-pims-td-actions">' +
                  '  <a class="gt-pims-btn" href="/api/pims-instances/' + inst.id + '/download/" download>Descargar</a> ' +
                  (inst.status !== "V"
                    ? '<button class="gt-pims-btn gt-pims-btn-success gt-approve-btn" data-id="' + inst.id + '">Aprobar (V)</button> '
                    : "") +
                  '  <a class="gt-pims-btn gt-pims-btn-primary" href="' + auditUrl + '" target="audicode_workbench_window">Auditar en AudiCode</a>' +
                  "</td>" +
                  "</tr>"
                );
              })
              .join("")) +
        "</tbody></table></div>";
    } else if (state.tab === "catalog") {
      var qc = state.query.trim().toLowerCase();
      var tpls = state.templates.filter(function (t) {
        if (state.roleFilter !== "ALL") {
          var r = t.pims_role || t.role_scope || "A";
          if (state.roleFilter === "CONTROLLER" && ["A", "C", "BOTH", "CONTROLLER"].indexOf(r) === -1) return false;
          if (state.roleFilter === "PROCESSOR" && ["A", "P", "BOTH", "PROCESSOR"].indexOf(r) === -1) return false;
        }
        if (qc && ((t.title || "") + " " + (t.slug || "")).toLowerCase().indexOf(qc) === -1) return false;
        return true;
      });

      bodyHtml +=
        '<div class="gt-pims-toolbar">' +
        '  <input id="gt-pims-search" class="gt-pims-input" placeholder="Buscar en catálogo ISO 27701..." value="' + esc(state.query) + '" />' +
        '  <select id="gt-pims-role" class="gt-pims-select">' +
        '    <option value="ALL"' + (state.roleFilter === "ALL" ? " selected" : "") + ">Todos los roles</option>" +
        '    <option value="CONTROLLER"' + (state.roleFilter === "CONTROLLER" ? " selected" : "") + ">PII Controller</option>" +
        '    <option value="PROCESSOR"' + (state.roleFilter === "PROCESSOR" ? " selected" : "") + ">PII Processor</option>" +
        "  </select>" +
        "</div>" +
        '<div class="gt-pims-grid">' +
        tpls
          .map(function (t) {
            var fmt = (t.file_format || t.file_type || "docx").toUpperCase();
            return (
              '<div class="gt-pims-card">' +
              '  <div><div class="gt-pims-card-meta">#' +
              String(t.id || 0).padStart(2, "0") + " · " + esc(fmt) + " · Rol " + esc(t.pims_role || "A") +
              '</div><div class="gt-pims-card-title">' + esc(t.title) + "</div></div>" +
              '  <div class="gt-pims-card-actions">' +
              '    <button class="gt-pims-btn gt-pims-btn-primary gt-inst-btn" data-slug="' + esc(t.slug) + '">Instanciar UNSA</button>' +
              '    <a class="gt-pims-btn" href="/api/pims-templates/' + encodeURIComponent(t.slug) + '/download-blank/" download>Base .' + fmt.toLowerCase() + "</a>" +
              "  </div>" +
              "</div>"
            );
          })
          .join("") +
        "</div>";
    } else {
      var steps = state.roadmap.steps || [];
      bodyHtml +=
        '<div class="gt-pims-roadmap-list">' +
        steps
          .map(function (s) {
            return (
              '<div class="gt-pims-roadmap-step">' +
              '  <div><span class="gt-pims-roadmap-num">Paso ' + esc(s.step) + '</span><span class="gt-pims-roadmap-title">' + esc(s.title) + "</span></div>" +
              '  <span class="gt-pims-badge ' + (s.status === "completed" ? "gt-pims-badge-V" : "gt-pims-badge-B") + '">' + esc(s.status || "pending") + "</span>" +
              "</div>"
            );
          })
          .join("") +
        "</div>";
    }

    el.innerHTML =
      '<div class="gt-pims-header">' +
      '  <div class="gt-pims-title-wrap">' +
      '    <div><div class="gt-pims-title">GESTITEL · Gestión PIMS ISO/IEC 27701:2025 (UNSA)</div><div class="gt-pims-sub">Administración de instancias documentales, catálogo maestro y hoja de ruta</div></div>' +
      "  </div>" +
      '  <div class="gt-pims-tabs">' +
      '    <button class="gt-pims-tab ' + (state.tab === "instances" ? "active" : "") + '" data-tab="instances">Instancias UNSA (' + state.instances.length + ")</button>" +
      '    <button class="gt-pims-tab ' + (state.tab === "catalog" ? "active" : "") + '" data-tab="catalog">Catálogo ISO (' + state.templates.length + ")</button>" +
      '    <button class="gt-pims-tab ' + (state.tab === "roadmap" ? "active" : "") + '" data-tab="roadmap">Hoja de Ruta (15)</button>' +
      "  </div>" +
      '  <button class="gt-pims-btn" id="gt-pims-close-btn">Volver a GESTITEL</button>' +
      "</div>" +
      '<div class="gt-pims-body">' + bodyHtml + "</div>";

    el.querySelector("#gt-pims-close-btn").onclick = function () {
      state.open = false;
      render();
    };
    var toastBtn = el.querySelector("#gt-pims-close-toast");
    if (toastBtn) {
      toastBtn.onclick = function () {
        state.toast = null;
        render();
      };
    }
    el.querySelectorAll(".gt-pims-tab").forEach(function (b) {
      b.onclick = function () {
        state.tab = b.getAttribute("data-tab");
        render();
      };
    });
    var searchInp = el.querySelector("#gt-pims-search");
    if (searchInp) {
      searchInp.oninput = function (e) {
        state.query = e.target.value;
        render();
        var nextInp = document.getElementById("gt-pims-search");
        if (nextInp) {
          nextInp.focus();
          nextInp.setSelectionRange(nextInp.value.length, nextInp.value.length);
        }
      };
    }
    var stSel = el.querySelector("#gt-pims-status");
    if (stSel) {
      stSel.onchange = function (e) {
        state.statusFilter = e.target.value;
        render();
      };
    }
    var roleSel = el.querySelector("#gt-pims-role");
    if (roleSel) {
      roleSel.onchange = function (e) {
        state.roleFilter = e.target.value;
        render();
      };
    }
    el.querySelectorAll(".gt-approve-btn").forEach(function (btn) {
      btn.onclick = async function () {
        var id = btn.getAttribute("data-id");
        try {
          var r = await fetch("/api/pims-instances/" + id + "/approve/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ approved_by: "DPO UNSA" }),
          });
          var d = await r.json();
          if (!r.ok) throw new Error(d.detail || ("HTTP " + r.status));
          state.toast = { err: false, text: "Instancia aprobada a estado Vigente (V)." };
          await fetchData();
          render();
        } catch (err) {
          state.toast = { err: true, text: "No se pudo aprobar: " + err.message };
          render();
        }
      };
    });
    el.querySelectorAll(".gt-inst-btn").forEach(function (btn) {
      btn.onclick = async function () {
        var slug = btn.getAttribute("data-slug");
        try {
          var r = await fetch("/api/pims-templates/" + encodeURIComponent(slug) + "/instantiate/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({}),
          });
          var d = await r.json();
          if (!r.ok) throw new Error(d.detail || ("HTTP " + r.status));
          state.toast = { err: false, text: "Instancia creada para " + slug + " (" + (d.instance_code || "UNSA") + ")." };
          state.tab = "instances";
          await fetchData();
          render();
        } catch (err) {
          state.toast = { err: true, text: "Error instanciando: " + err.message };
          render();
        }
      };
    });
  }

  async function openPanel() {
    injectStyles();
    state.open = true;
    render();
    await fetchData();
    render();
  }

  function injectSidebarButton() {
    var anchor = document.getElementById("pims-sidebar-audicode-link");
    if (!anchor || document.getElementById(SIDEBAR_BTN_ID)) return;
    var wrap = document.createElement("div");
    wrap.id = SIDEBAR_BTN_ID;
    wrap.innerHTML =
      '<button type="button" class="gt-sidebar-tpl-btn">' +
      "<span>Plantillas ISO 27701</span>" +
      '<span class="gt-sidebar-tpl-count">39</span>' +
      "</button>";
    wrap.querySelector("button").onclick = openPanel;
    anchor.parentNode.insertBefore(wrap, anchor);
  }

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && state.open) {
      state.open = false;
      render();
    }
  });

  var obs = new MutationObserver(injectSidebarButton);
  obs.observe(document.documentElement, { childList: true, subtree: true });
  injectSidebarButton();

  if (window.location.search.indexOf("tab=pims-templates") !== -1 || window.location.hash === "#pims-templates") {
    openPanel();
  }
})();
