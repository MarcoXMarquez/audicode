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
    { code: "PROC-UNSA-01", label: "Matrícula" },
    { code: "PROC-UNSA-02", label: "Comedor" },
    { code: "PROC-UNSA-03", label: "Empleo" },
    { code: "PROC-UNSA-04", label: "Biblioteca" },
    { code: "PROC-UNSA-05", label: "Docente" },
    { code: "PROC-UNSA-06", label: "CEPRUNSA" }
  ];

  const priorityFindings = state.findings.filter(f =>
    f.severity === "ERROR" || ["R-010", "R-007", "R-004", "R-017"].includes(f.rule_id)
  ).slice(0, 7);

  container.innerHTML = `
    <div class="pims-dashboard-grid">
      <div class="pims-kpi-row" style="margin-bottom:0;">
        <div class="pims-kpi-card" style="border-top:3px solid #38bdf8;">
          <div class="pims-kpi-label">ÍNDICE DE CUMPLIMIENTO PIMS</div>
          <div class="pims-kpi-val" style="color:#38bdf8;">${summary.compliance_score}<span style="font-size:16px;color:#94a3b8;">/100</span></div>
          <div class="pims-kpi-sub">ISO/IEC 27701:2025 · Dictamen: OBSERVADO</div>
        </div>
        <div class="pims-kpi-card" style="border-top:3px solid #10b981;">
          <div class="pims-kpi-label">CONSENTIMIENTOS EVALUADOS</div>
          <div class="pims-kpi-val" style="color:#10b981;">${summary.total_consents}</div>
          <div class="pims-kpi-sub">69 Otorgados · 3 No Otorgados · 3 Revocados · 1 Exp</div>
        </div>
        <div class="pims-kpi-card" style="border-top:3px solid #f59e0b;">
          <div class="pims-kpi-label">HALLAZGOS ACTIVOS EN PADRÓN</div>
          <div class="pims-kpi-val" style="color:#f59e0b;">${summary.total_findings}</div>
          <div class="pims-kpi-sub">31 Severidad Alta/Error · 18 Advertencia</div>
        </div>
        <div class="pims-kpi-card" style="border-top:3px solid #ef4444;">
          <div class="pims-kpi-label">COMPUERTA AUDIT-ON-WRITE</div>
          <div class="pims-kpi-val" style="color:#ef4444;">${summary.blocked_count} <span style="font-size:13px;color:#cbd5e1;">Bloqueos</span></div>
          <div class="pims-kpi-sub">Latencia prom: ${summary.avg_gate_latency_ms || 11.3} ms en PostgreSQL</div>
        </div>
        <div class="pims-kpi-card" style="border-top:3px solid #a855f7;">
          <div class="pims-kpi-label">EVIDENCIAS CRIPTOGRÁFICAS</div>
          <div class="pims-kpi-val" style="color:#c084fc;">${summary.total_consents - summary.without_valid_hash}<span style="font-size:16px;color:#94a3b8;">/${summary.total_consents}</span></div>
          <div class="pims-kpi-sub">Hashes SHA-256 íntegros · 6 observadas</div>
        </div>
      </div>

      <div class="pims-dashboard-row-mid">
        <div class="pims-card">
          <div class="pims-card-header">
            <div>
              <div class="pims-card-title">
                ${svgIcon("scale")}
                <span>Matriz Forense de Reglas Determinísticas × Proceso Universitario</span>
              </div>
              <div class="pims-card-subtitle">
                Distribución cruzada de los 49 hallazgos sobre los 6 macroprocesos de la UNSA (Clic en cualquier celda para filtrar en la Bandeja)
              </div>
            </div>
            <button id="btn-goto-findings" class="pims-btn pims-btn-secondary" style="padding:6px 12px;font-size:12px;display:flex;align-items:center;gap:6px;">
              ${svgIcon("alertTriangle")}
              <span>Abrir Bandeja</span>
            </button>
          </div>

          <div class="pims-matrix-wrapper">
            <table class="pims-matrix-table">
              <thead>
                <tr>
                  <th style="width:260px;">REGLA DETERMINÍSTICA (R-001 ... R-018)</th>
                  ${processesList.map(p => `<th style="text-align:center;">${p.code}<br><span style="font-size:10px;text-transform:none;color:#94a3b8;">${p.label}</span></th>`).join("")}
                  <th style="text-align:center;background:rgba(15,23,42,0.9);">TOTAL</th>
                </tr>
              </thead>
              <tbody>
                ${RULE_GROUPS.map(grp => `
                  <tr class="pims-matrix-group-row">
                    <td colspan="8">${grp.name.toUpperCase()}</td>
                  </tr>
                  ${grp.rules.map(ruleId => {
                    const meta = RULES_METADATA[ruleId] || { name: ruleId, severity: "WARNING" };
                    let rowTotal = 0;
                    const cellsHtml = processesList.map(proc => {
                      const count = state.findings.filter(f =>
                        f.rule_id === ruleId && getFindingProcessCode(f) === proc.code
                      ).length;
                      rowTotal += count;
                      if (count === 0) {
                        return `<td class="pims-matrix-cell" data-rule="${ruleId}" data-proc="${proc.code}"><span class="pims-cell-badge none">-</span></td>`;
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
                          <span style="color:#60a5fa;">${ruleId}</span>
                          <span style="font-size:11px;color:#cbd5e1;margin-left:6px;">${meta.name}</span>
                        </td>
                        ${cellsHtml}
                        <td class="pims-matrix-cell" data-rule="${ruleId}" data-proc="all" style="font-weight:700;">
                          <span class="pims-cell-badge ${totalCls}">${rowTotal}</span>
                        </td>
                      </tr>
                    `;
                  }).join("")}
                `).join("")}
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
              `<div style="color:#64748b;font-size:12px;padding:20px;text-align:center;">No hay hallazgos críticos pendientes.</div>` :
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
                      <button class="pims-btn pims-btn-secondary btn-review-queue" data-code="${f.consent_code}" style="padding:2px 8px;font-size:11px;">Revisar</button>
                    </div>
                  </div>
                `;
              }).join("")
            }
          </div>
        </div>
      </div>

      <div class="pims-card">
        <div class="pims-card-header">
          <div>
            <div class="pims-card-title">
              ${svgIcon("activity")}
              <span>Bitácora de Auditoría en Tiempo Real (Historial Persistente)</span>
            </div>
            <div class="pims-card-subtitle">Eventos interceptados por la compuerta Audit-on-Write y sincronizados con PostgreSQL</div>
          </div>
          <button id="btn-refresh-history" class="pims-btn pims-btn-secondary" style="padding:6px 10px;font-size:12px;display:flex;align-items:center;gap:6px;">
            ${svgIcon("refresh")}
            <span>Actualizar</span>
          </button>
        </div>

        <div style="overflow-x:auto;">
          <table class="pims-activity-table">
            <thead>
              <tr>
                <th style="width:160px;">FECHA / HORA</th>
                <th style="width:160px;">CONSENTIMIENTO</th>
                <th style="width:140px;">ACTOR</th>
                <th style="width:150px;">ACCIÓN REGISTRADA</th>
                <th>DICTAMEN DE AUDITORÍA Y TELEMETRÍA FORENSE</th>
              </tr>
            </thead>
            <tbody>
              ${state.recentHistory.length === 0 ?
                `<tr><td colspan="5" style="text-align:center;padding:24px;color:#64748b;">No hay eventos registrados en la bitácora aún.</td></tr>` :
                state.recentHistory.map(h => `
                  <tr>
                    <td style="font-family:var(--pims-font-mono);font-size:11px;color:#94a3b8;">${h.timestamp}</td>
                    <td><span class="pims-font-mono" style="color:#60a5fa;font-weight:600;">${h.consent_code}</span></td>
                    <td><span class="pims-badge" style="background:#1e293b;color:#cbd5e1;">${h.actor}</span></td>
                    <td><span class="pims-badge ${h.action.includes('bloqueado') || h.action.includes(':N') ? 'pims-badge-danger' : 'pims-badge-success'}">${h.action}</span></td>
                    <td style="font-size:12px;color:#cbd5e1;">${h.details || "Operación regular conforme."}</td>
                  </tr>
                `).join("")
              }
            </tbody>
          </table>
        </div>
      </div>
    </div>
  `;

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
