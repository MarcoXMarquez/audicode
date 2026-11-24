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
          <div style="display:flex;align-items:center;justify-content:space-between;">
            <span class="pims-eyebrow">HALLAZGOS (${filtered.length}/${state.findings.length})</span>
            <button id="btn-trigger-run" class="pims-btn pims-btn-secondary pims-btn-sm" title="Re-evaluar las 18 reglas sobre todo el padrón">
              ${svgIcon("refresh")} Corrida
            </button>
          </div>
          <input type="text" id="finding-search-input" class="pims-input" placeholder="Buscar por código, titular, DNI..." value="${state.findingsFilter.query}" />
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--sp-2);">
            <select id="finding-rule-select" class="pims-select">
              <option value="all">Todas las Reglas</option>
              ${Object.keys(RULES_METADATA).map(r => `<option value="${r}" ${ruleF === r ? 'selected' : ''}>${r}</option>`).join("")}
            </select>
            <select id="finding-proc-select" class="pims-select">
              <option value="all">Todos los Procesos</option>
              <option value="PROC-UNSA-01" ${procF === 'PROC-UNSA-01' ? 'selected' : ''}>PROC-01 Matrícula</option>
              <option value="PROC-UNSA-02" ${procF === 'PROC-UNSA-02' ? 'selected' : ''}>PROC-02 Comedor</option>
              <option value="PROC-UNSA-03" ${procF === 'PROC-UNSA-03' ? 'selected' : ''}>PROC-03 Empleo</option>
              <option value="PROC-UNSA-04" ${procF === 'PROC-UNSA-04' ? 'selected' : ''}>PROC-04 Biblioteca</option>
              <option value="PROC-UNSA-05" ${procF === 'PROC-UNSA-05' ? 'selected' : ''}>PROC-05 Docente</option>
              <option value="PROC-UNSA-06" ${procF === 'PROC-UNSA-06' ? 'selected' : ''}>PROC-06 CEPRUNSA</option>
            </select>
          </div>
        </div>

        <div class="pims-findings-list-body">
          ${filtered.length === 0 ?
            `<div style="padding:var(--sp-6);color:var(--text-3);font-size:var(--fs-sm);text-align:center;">No se hallaron discrepancias con los filtros actuales.</div>` :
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
          `<div style="padding:var(--sp-8);text-align:center;color:var(--text-3);">Selecciona un hallazgo para inspeccionar el dictamen forense.</div>` :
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
                  <div class="pims-field-value" style="color:var(--text-2);">${consentData ? consentData.email : "--"}</div>
                </div>
                <div>
                  <div class="pims-field-label">Macroproceso Vinculado:</div>
                  <div class="pims-field-value" style="color:var(--text-2);">${getFindingProcessCode(selected)} · ${consentData ? (consentData.purpose_category || "") : ""}</div>
                </div>
                <div>
                  <div class="pims-field-label">Versión de Aviso / Política:</div>
                  <div><span class="pims-badge pims-badge-neutral pims-font-mono">${consentData ? consentData.privacy_notice_version : "--"}</span></div>
                </div>
              </div>

              <div style="border-top:1px solid var(--border-subtle);padding-top:var(--sp-2);">
                <div class="pims-field-label">Finalidad Declarada:</div>
                <div style="color:var(--text-2);margin-top:2px;font-style:italic;font-size:var(--fs-sm);">"${consentData ? consentData.purpose : "--"}"</div>
              </div>

              <div style="border-top:1px solid var(--border-subtle);padding-top:var(--sp-3);display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:var(--sp-2);">
                <button class="pims-btn pims-btn-secondary pims-btn-sm" data-action="ask-copilot-finding" data-rule="${selected.rule_id || selected.rule_code}" data-consent="${selected.consent_code}">
                  ${svgIcon("shield")}
                  <span>Pedir Dictamen al Copiloto</span>
                </button>
                <a href="http://localhost:8000/consents?id=${selected.consent_code}&search=${selected.consent_code}" target="gestitel_pims_window" class="pims-btn pims-btn-ghost pims-btn-sm">
                  ${svgIcon("externalLink")}
                  <span>Ver expediente en GESTITEL (:8000)</span>
                </a>
              </div>
            </div>

            <div class="pims-callout pims-callout--danger">
              <div class="pims-callout__title">Detalle del Dictamen Forense</div>
              <div class="pims-callout__body">${selected.message}</div>
              ${selected.details ? `
                <div class="pims-codeblock" style="margin-top:var(--sp-2);max-height:160px;">${JSON.stringify(selected.details, null, 2)}</div>
              ` : ""}
            </div>
          </div>
        `}
      </div>

      <div class="pims-findings-col">
        ${!selected ?
          `<div style="padding:var(--sp-8);text-align:center;color:var(--text-3);">Sin selección</div>` :
          `
          <div class="pims-remediation-box">
            <div class="pims-eyebrow" style="border-bottom:1px solid var(--border-subtle);padding-bottom:var(--sp-2);">
              EVIDENCIA CRIPTOGRÁFICA Y REMEDIACIÓN
            </div>

            <div class="pims-card" style="padding:var(--sp-3);display:flex;flex-direction:column;gap:var(--sp-2);">
              <div style="display:flex;align-items:center;justify-content:space-between;">
                <span class="pims-field-label">Hash SHA-256 de Captura:</span>
                <span class="pims-badge ${consentData && consentData.evidence_hash && consentData.evidence_hash.length === 64 ? 'pims-badge-success' : 'pims-badge-danger'}">
                  ${consentData && consentData.evidence_hash && consentData.evidence_hash.length === 64 ? "VÁLIDO" : "NO CONFORME"}
                </span>
              </div>
              <div class="pims-codeblock pims-font-mono" style="font-size:var(--fs-2xs);padding:var(--sp-2);word-break:break-all;">
                ${consentData ? (consentData.evidence_hash || "Ausente (Infracción R-004)") : "--"}
              </div>
              <div style="display:flex;justify-content:space-between;font-size:var(--fs-2xs);color:var(--text-3);">
                <span>IP: <span class="pims-font-mono" style="color:var(--text-2);">${consentData?.ip_address || "--"}</span></span>
                <span>Método: <span class="pims-font-mono" style="color:var(--text-2);">${consentData?.capture_method || "--"}</span></span>
              </div>
            </div>

            <div class="pims-card" style="padding:var(--sp-4);display:flex;flex-direction:column;gap:var(--sp-3);">
              <div>
                <div style="font-size:var(--fs-sm);font-weight:600;color:var(--info);">Acción Correctiva de Auditoría</div>
                <div style="font-size:var(--fs-xs);color:var(--text-3);margin-top:2px;">
                  Cualquier mutación ejecutará la compuerta determinística Audit-on-Write y se sincronizará automáticamente con GESTITEL PostgreSQL.
                </div>
              </div>

              <div>
                <label class="pims-field-label" style="display:block;margin-bottom:var(--sp-1);">Nuevo Estado del Titular:</label>
                <select id="remediation-status-select" class="pims-select" style="width:100%;">
                  <option value="O" ${consentData && consentData.status === "O" ? "selected" : ""}>Otorgado (O) — Autorizar tratamiento</option>
                  <option value="N" ${consentData && consentData.status === "N" ? "selected" : ""}>No Otorgado (N) — Bloquear tratamiento</option>
                  <option value="R" ${consentData && consentData.status === "R" ? "selected" : ""}>Revocado (R) — Oposición o retiro</option>
                </select>
              </div>

              <div>
                <label class="pims-field-label" style="display:block;margin-bottom:var(--sp-1);">Motivo y Dictamen del Auditor:</label>
                <input type="text" id="remediation-reason-input" class="pims-input" value="Rectificación forense según ${selected.rule_id}" style="width:100%;" />
              </div>

              <button id="btn-apply-remediation" class="pims-btn pims-btn-primary" style="width:100%;justify-content:center;">
                ${svgIcon("shield")}
                <span>Aplicar Corrección con Audit Gate</span>
              </button>

              <div style="display:flex;justify-content:center;gap:var(--sp-2);margin-top:var(--sp-1);flex-wrap:wrap;align-items:center;">
                <button class="pims-btn pims-btn-ghost pims-btn-sm" data-action="ask-copilot-finding" data-rule="${selected.rule_id || selected.rule_code}" data-consent="${selected.consent_code}">
                  ${svgIcon("shield")} <span>Explicar con Copiloto</span>
                </button>
                <a href="http://localhost:8000/consents?id=${selected.consent_code}&search=${selected.consent_code}" target="gestitel_pims_window" class="pims-btn pims-btn-ghost pims-btn-sm">
                  ${svgIcon("externalLink")} <span>Abrir registro en GESTITEL (:8000)</span>
                </a>
              </div>

              <div id="remediation-gate-result" style="display:none;"></div>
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
        resultDiv.style.display = "block";
        const verdict = data.verdict || {};
        const isBlocked = verdict.status === "BLOQUEADO";
        resultDiv.innerHTML = `
          <div style="background:${isBlocked ? 'rgba(239,68,68,0.15)' : 'rgba(16,185,129,0.15)'};border:1px solid ${isBlocked ? '#ef4444' : '#10b981'};border-radius:6px;padding:10px;font-size:11px;display:flex;flex-direction:column;gap:4px;">
            <div style="font-weight:700;color:${isBlocked ? '#f87171' : '#34d399'};">Dictamen: ${verdict.status || "ACTUALIZADO"}</div>
            <div style="color:#cbd5e1;">Score: ${verdict.score || 100}/100 · Latencia: ${verdict.elapsed_ms || "< 5"} ms</div>
            <div style="color:#94a3b8;font-size:10px;">${verdict.summary || "Sincronizado con PostgreSQL gestitel_db."}</div>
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
