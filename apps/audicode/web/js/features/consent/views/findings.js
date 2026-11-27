/** View 2: Findings Workbench and forensic remediation drawer. */

import { fetchConsents, fetchFindings, fetchRecentHistory, fetchSummary } from "../api.js";
import { svgIcon } from "../icons.js";
import { getFindingProcessCode, RULES_METADATA, state } from "../state.js";

export function renderFindingsView(container) {
  const q = (state.findingsFilter.query || "").toLowerCase().trim();
  const ruleF = state.findingsFilter.rule || "all";
  const sevF = state.findingsFilter.severity || "all";
  const procF = state.findingsFilter.process || "all";

  const filtered = state.findings.filter(f => {
    if (ruleF !== "all" && f.rule_id !== ruleF) return false;
    if (sevF !== "all" && f.severity !== sevF) return false;
    if (procF !== "all" && getFindingProcessCode(f) !== procF) return false;
    if (q) {
      const text = `${f.consent_code} ${f.data_subject_name} ${f.rule_id} ${f.message}`.toLowerCase();
      if (!text.includes(q)) return false;
    }
    return true;
  });

  let selected = state.selectedFinding;
  if (!selected || !filtered.some(x => x.consent_code === selected.consent_code)) {
    selected = filtered[0] || null;
    state.selectedFinding = selected;
  }

  const consentData = selected ? state.consents.find(c => c.consent_code === selected.consent_code) : null;
  const ruleMeta = selected ? (RULES_METADATA[selected.rule_id] || { name: selected.rule_id, norm: "ISO 27701", desc: "Regla determinística" }) : null;

  container.innerHTML = `
    <div class="pims-findings-layout">
      <div class="pims-findings-col">
        <div class="pims-findings-list-header">
          <div class="pims-findings-head-row">
            <span class="pims-eyebrow">HALLAZGOS (${filtered.length}/${state.findings.length})</span>
            <button id="btn-trigger-run" class="pims-btn pims-btn-secondary pims-btn-sm" title="Re-evaluar las 26 reglas sobre todo el padrón">
              ${svgIcon("refresh")} Corrida
            </button>
          </div>
          <input type="text" id="finding-search-input" class="pims-input" placeholder="Buscar por código, titular, DNI..." value="${state.findingsFilter.query}" />
          <div class="pims-findings-filter-grid">
            <select id="finding-rule-select" class="pims-select pims-select--sm">
              <option value="all">Todas las Reglas</option>
              ${Object.keys(RULES_METADATA).map(r => `<option value="${r}" ${ruleF === r ? 'selected' : ''}>${r}</option>`).join("")}
            </select>
            <select id="finding-proc-select" class="pims-select pims-select--sm">
              <option value="all">Todos los Procesos</option>
              <option value="E6" ${procF === 'E6' ? 'selected' : ''}>E6 Convenios</option>
              <option value="M1" ${procF === 'M1' ? 'selected' : ''}>M1 Académico</option>
              <option value="M2" ${procF === 'M2' ? 'selected' : ''}>M2 Bienestar</option>
              <option value="M3" ${procF === 'M3' ? 'selected' : ''}>M3 Investig.</option>
              <option value="M4" ${procF === 'M4' ? 'selected' : ''}>M4 INFOUNSA</option>
              <option value="S3" ${procF === 'S3' ? 'selected' : ''}>S3 RRHH</option>
              <option value="S5" ${procF === 'S5' ? 'selected' : ''}>S5 FUT / TI</option>
            </select>
          </div>
        </div>

        <div class="pims-findings-list-body">
          ${filtered.length === 0 ?
            `<div class="pims-empty-state">No se hallaron discrepancias con los filtros actuales.</div>` :
            filtered.map(f => {
              const isActive = selected && selected.consent_code === f.consent_code && selected.rule_id === f.rule_id;
              const sevClass = (f.severity === "ERROR" || f.severity === "CRITICAL") ? "error" : "warning";
              return `
                <div class="pims-finding-card ${sevClass} ${isActive ? 'active' : ''}" data-code="${f.consent_code}" data-rule="${f.rule_id}">
                  <div class="pims-finding-card-header">
                    <span class="pims-finding-card-code">${f.rule_id}</span>
                    <span class="pims-badge ${sevClass === 'error' ? 'pims-badge-danger' : 'pims-badge-warning'}">${f.severity}</span>
                  </div>
                  <div class="pims-finding-card-subject">${f.data_subject_name || f.consent_code}</div>
                  <div class="pims-finding-card-msg">${f.message}</div>
                  <div class="pims-finding-card-footer">
                    <span class="pims-font-mono">${f.consent_code}</span>
                    <span>${getFindingProcessCode(f)}</span>
                  </div>
                </div>
              `;
            }).join("")
          }
        </div>
      </div>

      <div class="pims-findings-col">
        ${!selected ?
          `<div class="pims-empty-state">Selecciona un hallazgo para inspeccionar el dictamen forense.</div>` :
          `
          <div class="pims-finding-detail-pane">
            <div class="pims-finding-header">
              <div class="pims-finding-title-group">
                <div class="pims-finding-title-row">
                  <span class="pims-finding-title-code">${selected.rule_id}</span>
                  <span class="pims-finding-title-text">${ruleMeta.name}</span>
                </div>
                <div class="pims-finding-subtitle">Inspección y Fundamentación de Infracción Normativa</div>
              </div>
              <span class="pims-badge ${selected.severity === 'ERROR' ? 'pims-badge-danger' : 'pims-badge-warning'}">
                Severidad: ${selected.severity}
              </span>
            </div>

            <div class="pims-callout pims-callout--info">
              <div class="pims-callout__title">${ruleMeta.norm}</div>
              <div class="pims-callout__body">${ruleMeta.desc}</div>
            </div>

            <div class="pims-expediente-card">
              <div class="pims-eyebrow">Expediente del Titular Afectado</div>
              <div class="pims-expediente-grid">
                <div>
                  <div class="pims-field-label">Código Consentimiento:</div>
                  <div class="pims-field-value pims-field-value--mono">${consentData ? consentData.consent_code : selected.consent_code}</div>
                </div>
                <div>
                  <div class="pims-field-label">DNI / Identificador:</div>
                  <div class="pims-field-value pims-field-value--mono">${consentData ? consentData.data_subject_id : "--"}</div>
                </div>
                <div>
                  <div class="pims-field-label">Titular Registrado:</div>
                  <div class="pims-field-value">${consentData ? consentData.data_subject_name : selected.data_subject_name}</div>
                </div>
                <div>
                  <div class="pims-field-label">Correo Institucional:</div>
                  <div class="pims-field-value pims-field-value--muted">${consentData ? consentData.email : "--"}</div>
                </div>
                <div>
                  <div class="pims-field-label">Macroproceso Vinculado:</div>
                  <div class="pims-field-value pims-field-value--muted">${getFindingProcessCode(selected)} · ${consentData ? (consentData.purpose_category || "") : ""}</div>
                </div>
                <div>
                  <div class="pims-field-label">Versión de Aviso / Política:</div>
                  <div><span class="pims-badge pims-badge-neutral pims-font-mono">${consentData ? consentData.privacy_notice_version : "--"}</span></div>
                </div>
              </div>

              <div class="pims-expediente-row">
                <div class="pims-field-label">Finalidad Declarada:</div>
                <div class="pims-field-value--italic">"${consentData ? consentData.purpose : "--"}"</div>
              </div>

              <div class="pims-expediente-actions">
                <button class="pims-btn pims-btn-secondary pims-btn-sm" data-action="ask-copilot-finding" data-rule="${selected.rule_id || selected.rule_code}" data-consent="${selected.consent_code}">
                  ${svgIcon("shield")}
                  <span>Pedir Dictamen al Copiloto</span>
                </button>
                <a href="${window.location.protocol}//${window.location.hostname}:8000/consents?id=${selected.consent_code}&search=${selected.consent_code}" target="gestitel_pims_window" class="pims-btn pims-btn-ghost pims-btn-sm">
                  ${svgIcon("externalLink")}
                  <span>Ver expediente en GESTITEL (:8000)</span>
                </a>
              </div>
            </div>

            <div class="pims-callout pims-callout--danger">
              <div class="pims-callout__title">Detalle del Dictamen Forense</div>
              <div class="pims-callout__body">${selected.message}</div>
              ${selected.details ? `
                <div class="pims-codeblock pims-codeblock--compact">${JSON.stringify(selected.details, null, 2)}</div>
              ` : ""}
            </div>
          </div>
        `}
      </div>

      <div class="pims-findings-col">
        ${!selected ?
          `<div class="pims-empty-state">Sin selección</div>` :
          `
          <div class="pims-remediation-box">
            <div class="pims-eyebrow">
              EVIDENCIA CRIPTOGRÁFICA Y REMEDIACIÓN
            </div>

            <div class="pims-remediation-section">
              <div class="pims-findings-head-row">
                <span class="pims-field-label">Hash SHA-256 de Captura:</span>
                <span class="pims-badge ${consentData && consentData.evidence_hash && consentData.evidence_hash.length === 64 ? 'pims-badge-success' : 'pims-badge-danger'}">
                  ${consentData && consentData.evidence_hash && consentData.evidence_hash.length === 64 ? "VÁLIDO" : "NO CONFORME"}
                </span>
              </div>
              <div class="pims-codeblock pims-codeblock--xs pims-font-mono">
                ${consentData ? (consentData.evidence_hash || "Ausente (Infracción R-004)") : "--"}
              </div>
              <div class="pims-remediation-meta">
                <span>IP: <span class="pims-font-mono">${consentData?.ip_address || "--"}</span></span>
                <span>Método: <span class="pims-font-mono">${consentData?.capture_method || "--"}</span></span>
              </div>
            </div>

            <div class="pims-remediation-section">
              <div>
                <div class="pims-remediation-title">Acción Correctiva de Auditoría</div>
                <div class="pims-remediation-desc">
                  Cualquier mutación ejecutará la compuerta determinística Audit-on-Write y se sincronizará automáticamente con GESTITEL PostgreSQL.
                </div>
              </div>

              <div>
                <label class="pims-field-label pims-form-label-block">Nuevo Estado del Titular:</label>
                <select id="remediation-status-select" class="pims-select">
                  <option value="O" ${consentData && consentData.status === "O" ? "selected" : ""}>Otorgado (O) — Autorizar tratamiento</option>
                  <option value="N" ${consentData && consentData.status === "N" ? "selected" : ""}>No Otorgado (N) — Bloquear tratamiento</option>
                  <option value="R" ${consentData && consentData.status === "R" ? "selected" : ""}>Revocado (R) — Oposición o retiro</option>
                </select>
              </div>

              <div>
                <label class="pims-field-label pims-form-label-block">Motivo y Dictamen del Auditor:</label>
                <input type="text" id="remediation-reason-input" class="pims-input" value="Rectificación forense según ${selected.rule_id}" />
              </div>

              <button id="btn-apply-remediation" class="pims-btn pims-btn-primary pims-btn-full">
                ${svgIcon("shield")}
                <span>Aplicar Corrección con Audit Gate</span>
              </button>

              <div id="remediation-gate-result" class="is-hidden"></div>
            </div>
          </div>
        `}
      </div>
    </div>
  `;

  document.getElementById("finding-search-input")?.addEventListener("input", (e) => {
    state.findingsFilter.query = e.target.value;
    renderFindingsView(container);
  });

  document.getElementById("finding-rule-select")?.addEventListener("change", (e) => {
    state.findingsFilter.rule = e.target.value;
    renderFindingsView(container);
  });

  document.getElementById("finding-proc-select")?.addEventListener("change", (e) => {
    state.findingsFilter.process = e.target.value;
    renderFindingsView(container);
  });

  document.getElementById("btn-trigger-run")?.addEventListener("click", async () => {
    const btn = document.getElementById("btn-trigger-run");
    if (btn) btn.textContent = "Evaluando...";
    try {
      await fetch("/api/ce/runs", { method: "POST" });
      await fetchFindings();
      await fetchSummary();
      await fetchRecentHistory();
      renderFindingsView(container);
    } catch (e) {
      alert("Error al ejecutar corrida: " + e.message);
    }
  });

  container.querySelectorAll(".pims-finding-card").forEach(card => {
    card.addEventListener("click", () => {
      const code = card.getAttribute("data-code");
      const rule = card.getAttribute("data-rule");
      const match = state.findings.find(f => f.consent_code === code && f.rule_id === rule);
      if (match) {
        state.selectedFinding = match;
        renderFindingsView(container);
      }
    });
  });

  document.getElementById("btn-apply-remediation")?.addEventListener("click", async () => {
    if (!selected) return;
    const btn = document.getElementById("btn-apply-remediation");
    const newStatus = document.getElementById("remediation-status-select").value;
    const reason = document.getElementById("remediation-reason-input").value;
    const resultDiv = document.getElementById("remediation-gate-result");

    if (btn) {
      btn.disabled = true;
      btn.innerHTML = `${svgIcon("refresh")} Evaluando compuerta...`;
    }

    try {
      const res = await fetch(`/api/ce/consents/${selected.consent_code}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          patch: { status: newStatus },
          reason: reason,
          actor: "Auditor PIMS Workbench"
        })
      });
      const data = await res.json();
      await fetchConsents();
      await fetchFindings();
      await fetchSummary();
      await fetchRecentHistory();

      if (resultDiv) {
        resultDiv.classList.remove("is-hidden");
        const verdict = data.verdict || {};
        const isBlocked = verdict.status === "BLOQUEADO";
        resultDiv.innerHTML = `
          <div class="pims-verdict-box ${isBlocked ? 'is-blocked' : 'is-success'}">
            <div class="pims-verdict-title">Dictamen: ${verdict.status || "ACTUALIZADO"}</div>
            <div class="pims-verdict-meta">Score: ${verdict.score || 100}/100 · Latencia: ${verdict.elapsed_ms || "< 5"} ms</div>
            <div class="pims-verdict-summary">${verdict.summary || "Sincronizado con PostgreSQL gestitel_db."}</div>
          </div>
        `;
      }

      setTimeout(() => {
        renderFindingsView(container);
      }, 1400);
    } catch (e) {
      alert("Error al aplicar remediación: " + e.message);
      if (btn) {
        btn.disabled = false;
        btn.innerHTML = `${svgIcon("shield")} Aplicar Corrección con Audit Gate`;
      }
    }
  });
}
