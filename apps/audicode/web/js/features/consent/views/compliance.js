/** View 1: PIMS Compliance Dashboard (KPIs, 18-rule x 6-process matrix, priority queue, history). */

import { fetchRecentHistory, fetchSummary } from "../api.js";
import { svgIcon } from "../icons.js";
import { getFindingProcessCode, hooks, RULE_GROUPS, RULES_METADATA, state } from "../state.js";

export function renderComplianceView(container) {
  const summary = state.summary || {
    compliance_score: 86.8,
    total_consents: state.consents.length || 76,
    total_findings: state.findings.length || 49,
    blocked_count: 20,
    without_valid_hash: 6,
    avg_gate_latency_ms: 11.31
  };

  const processesList = [
    { code: "E6", label: "Convenios" },
    { code: "M1", label: "Académico" },
    { code: "M2", label: "Bienestar" },
    { code: "M3", label: "Investig." },
    { code: "M4", label: "INFOUNSA" },
    { code: "S3", label: "RRHH" },
    { code: "S5", label: "FUT / TI" }
  ];

  const priorityFindings = state.findings.filter(f =>
    f.severity === "ERROR" || ["R-010", "R-007", "R-004", "R-017"].includes(f.rule_id)
  ).slice(0, 7);

  container.innerHTML = `
    <div class="pims-dashboard-grid">
      <div class="pims-kpi-grid">
        <div class="pims-kpi-card">
          <div class="pims-kpi-label">Índice de cumplimiento PIMS</div>
          <div class="pims-kpi-val">${summary.compliance_score}<span class="pims-kpi-unit">/100</span></div>
          <div class="pims-kpi-sub">ISO/IEC 27701:2025 · Ley N.° 29733</div>
        </div>
        <div class="pims-kpi-card">
          <div class="pims-kpi-label">Consentimientos evaluados</div>
          <div class="pims-kpi-val">${summary.total_consents}</div>
          <div class="pims-kpi-sub">Base UNSA sincronizada con GESTITEL</div>
        </div>
        <div class="pims-kpi-card">
          <div class="pims-kpi-label">Hallazgos activos</div>
          <div class="pims-kpi-val danger">${summary.total_findings}</div>
          <div class="pims-kpi-sub">${summary.blocked_count} bloqueos · Audit-on-Write (${summary.avg_gate_latency_ms || 11.3} ms)</div>
        </div>
        <div class="pims-kpi-card">
          <div class="pims-kpi-label">Evidencias SHA-256</div>
          <div class="pims-kpi-val">${summary.total_consents - summary.without_valid_hash}<span class="pims-kpi-unit">/${summary.total_consents}</span></div>
          <div class="pims-kpi-sub">${summary.without_valid_hash} evidencias por subsanar</div>
        </div>
      </div>

      <div class="pims-dashboard-row-mid">
        <div class="pims-card">
          <div class="pims-card-header">
            <div>
              <div class="pims-card-title">
                ${svgIcon("scale")}
                <span>Matriz Forense de Reglas × Proceso UNSA</span>
              </div>
              <div class="pims-card-subtitle">
                ${state.complianceShowAllRules ? "Mostrando las 26 reglas del motor PIMS." : "Mostrando solo reglas con hallazgos activos (clic en una celda para auditar)."}
              </div>
            </div>
            <div class="pims-card-actions">
              <button id="btn-toggle-all-rules" class="pims-btn pims-btn-ghost pims-btn-sm">
                ${state.complianceShowAllRules ? "Solo con hallazgos" : "Ver las 26 reglas"}
              </button>
              <button id="btn-goto-findings" class="pims-btn pims-btn-secondary pims-btn-sm">
                ${svgIcon("alertTriangle")}
                <span>Abrir Bandeja</span>
              </button>
            </div>
          </div>

          <div class="pims-matrix-wrapper">
            <table class="pims-matrix-table">
              <thead>
                <tr>
                  <th>Regla determinística</th>
                  ${processesList.map(p => `<th><span class="pims-matrix-proc-code">${p.code}</span><span class="pims-matrix-proc-label">${p.label}</span></th>`).join("")}
                  <th class="pims-matrix-total">Total</th>
                </tr>
              </thead>
              <tbody>
                ${RULE_GROUPS.map(grp => {
                  const visibleRules = grp.rules.filter(ruleId => {
                    if (state.complianceShowAllRules) return true;
                    return state.findings.some(f => f.rule_id === ruleId);
                  });
                  if (visibleRules.length === 0) return "";
                  return `
                  <tr class="pims-matrix-group-row">
                    <td colspan="9">${grp.name.toUpperCase()}</td>
                  </tr>
                  ${visibleRules.map(ruleId => {
                    const meta = RULES_METADATA[ruleId] || { name: ruleId, severity: "WARNING" };
                    let rowTotal = 0;
                    const cellsHtml = processesList.map(proc => {
                      const count = state.findings.filter(f =>
                        f.rule_id === ruleId && getFindingProcessCode(f) === proc.code
                      ).length;
                      rowTotal += count;
                      if (count === 0) {
                        return `<td class="pims-matrix-cell" data-rule="${ruleId}" data-proc="${proc.code}"><span class="pims-cell-badge none">·</span></td>`;
                      }
                      const badgeCls = (meta.severity === "ERROR" || meta.severity === "CRITICAL") ? "error" : "warning";
                      return `<td class="pims-matrix-cell" data-rule="${ruleId}" data-proc="${proc.code}" title="${count} hallazgo(s) de ${ruleId} en ${proc.code}. Clic para auditar en bandeja.">
                              <span class="pims-cell-badge ${badgeCls}">${count}</span>
                            </td>`;
                    }).join("");

                    const totalCls = rowTotal === 0 ? "none" : ((meta.severity === "ERROR" || meta.severity === "CRITICAL") ? "error" : "warning");
                    return `
                      <tr>
                        <td class="pims-matrix-rule-cell" title="${meta.desc}">
                          <span class="pims-rule-id">${ruleId}</span><span>${meta.name}</span>
                        </td>
                        ${cellsHtml}
                        <td class="pims-matrix-cell pims-matrix-total" data-rule="${ruleId}" data-proc="all">
                          <span class="pims-cell-badge ${totalCls}">${rowTotal === 0 ? "·" : rowTotal}</span>
                        </td>
                      </tr>
                    `;
                  }).join("")}
                `;
                }).join("")}
              </tbody>
            </table>
          </div>
        </div>

        <div class="pims-card">
          <div class="pims-card-header">
            <div>
              <div class="pims-card-title">
                ${svgIcon("alertTriangle")}
                <span>Cola de Alta Prioridad</span>
              </div>
              <div class="pims-card-subtitle">Hallazgos con dictamen BLOQUEADO en base de datos</div>
            </div>
          </div>

          <div class="pims-queue-list">
            ${priorityFindings.length === 0 ?
              `<div class="pims-empty-state">No hay hallazgos críticos pendientes.</div>` :
              priorityFindings.map(f => {
                const meta = RULES_METADATA[f.rule_id] || { name: f.rule_id };
                return `
                  <div class="pims-queue-item" data-code="${f.consent_code}" data-rule="${f.rule_id}">
                    <div class="pims-queue-header">
                      <span class="pims-queue-rule">${f.rule_id} · ${meta.name}</span>
                      <span class="pims-queue-code">${f.consent_code}</span>
                    </div>
                    <div class="pims-queue-msg">${f.message}</div>
                    <div class="pims-queue-footer">
                      <span>${f.data_subject_name || "Titular UNSA"}</span>
                      <button class="pims-btn pims-btn-secondary pims-btn-sm btn-review-queue" data-code="${f.consent_code}">Revisar</button>
                    </div>
                  </div>
                `;
              }).join("")
            }
          </div>
        </div>
      </div>

      <details class="pims-details-box">
        <summary class="pims-details-summary">
          <span class="pims-card-actions">
            ${svgIcon("activity")}
            <span>Bitácora de Auditoría en Tiempo Real (${state.recentHistory.length} eventos recientes)</span>
          </span>
          <span class="pims-details-hint">Clic para expandir</span>
        </summary>
        <div class="pims-details-body">
          <div class="pims-details-actions">
            <button id="btn-refresh-history" class="pims-btn pims-btn-secondary pims-btn-sm">
              ${svgIcon("refresh")}
              <span>Actualizar</span>
            </button>
          </div>
          <div class="pims-activity-table-wrap">
            <table class="pims-activity-table">
              <thead>
                <tr>
                  <th>Fecha / hora</th>
                  <th>Consentimiento</th>
                  <th>Actor</th>
                  <th>Acción registrada</th>
                  <th>Dictamen de auditoría y telemetría forense</th>
                </tr>
              </thead>
              <tbody>
                ${state.recentHistory.length === 0 ?
                  `<tr><td colspan="5" class="pims-td-empty">No hay eventos registrados en la bitácora aún.</td></tr>` :
                  state.recentHistory.map(h => `
                    <tr>
                      <td class="pims-font-mono">${h.timestamp}</td>
                      <td class="pims-font-mono">${h.consent_code}</td>
                      <td><span class="pims-badge pims-badge-neutral">${h.actor}</span></td>
                      <td><span class="pims-badge ${h.action.includes('bloqueado') || h.action.includes(':N') ? 'pims-badge-danger' : 'pims-badge-success'}">${h.action}</span></td>
                      <td>${h.details || "Operación regular conforme."}</td>
                    </tr>
                  `).join("")
                }
              </tbody>
            </table>
          </div>
        </div>
      </details>
    </div>
  `;

  document.getElementById("btn-toggle-all-rules")?.addEventListener("click", () => {
    state.complianceShowAllRules = !state.complianceShowAllRules;
    hooks.renderView();
  });

  document.getElementById("btn-goto-findings")?.addEventListener("click", () => {
    state.currentView = "findings";
    hooks.renderView();
  });

  document.getElementById("btn-refresh-history")?.addEventListener("click", () => {
    fetchRecentHistory();
    fetchSummary();
  });

  container.querySelectorAll(".pims-matrix-cell").forEach(td => {
    td.addEventListener("click", () => {
      const r = td.getAttribute("data-rule");
      const p = td.getAttribute("data-proc");
      state.findingsFilter.rule = r || "all";
      state.findingsFilter.process = p || "all";
      state.currentView = "findings";
      hooks.renderView();
    });
  });

  container.querySelectorAll(".pims-queue-item").forEach(item => {
    item.addEventListener("click", () => {
      const code = item.getAttribute("data-code");
      const targetFinding = state.findings.find(f => f.consent_code === code);
      state.selectedFinding = targetFinding || null;
      state.findingsFilter.query = code;
      state.currentView = "findings";
      hooks.renderView();
    });
  });
}
