/** View 3: Consents Registry Table and KPI strip. */

import { fetchConsents, fetchFindings } from "../api.js";
import { svgIcon } from "../icons.js";
import { getAuditVerdictBadge, getStatusBadge, state } from "../state.js";

export function renderKPIs() {
  const total = state.consents.length;
  const otorgados = state.consents.filter(c => c.status === "O").length;
  const revocados = state.consents.filter(c => c.status === "R").length;
  const hallazgos = state.findings.length;

  const elTotal = document.getElementById("kpi-total");
  const elOtorgados = document.getElementById("kpi-otorgados");
  const elRevocados = document.getElementById("kpi-revocados");
  const elHallazgos = document.getElementById("kpi-hallazgos");
  const navCount = document.getElementById("nav-count-consents");

  if (elTotal) elTotal.textContent = total;
  if (elOtorgados) elOtorgados.textContent = otorgados;
  if (elRevocados) elRevocados.textContent = revocados;
  if (elHallazgos) elHallazgos.textContent = hallazgos;
  if (navCount) navCount.textContent = total;
}

export function renderTable() {
  const tbody = document.getElementById("consents-tbody");
  if (!tbody) return;

  const filtered = state.consents.filter(c => {
    if (state.statusFilter !== "all" && c.status !== state.statusFilter) return false;
    if (state.searchFilter) {
      const term = state.searchFilter;
      const code = (c.consent_code || "").toLowerCase();
      const name = (c.data_subject_name || "").toLowerCase();
      const id = (c.data_subject_id || "").toLowerCase();
      const proc = (c.purpose_category || c.purpose || "").toLowerCase();
      if (!code.includes(term) && !name.includes(term) && !id.includes(term) && !proc.includes(term)) {
        return false;
      }
    }
    return true;
  });

  if (filtered.length === 0) {
    tbody.innerHTML = `<tr><td colspan="9" style="text-align:center;padding:30px;color:#64748b;">No se encontraron consentimientos coincidentes.</td></tr>`;
    return;
  }

  tbody.innerHTML = filtered.map(c => {
    const code = c.consent_code || "";
    const statusBadge = getStatusBadge(c.status);
    const auditBadge = getAuditVerdictBadge(c.observations || "");
    const hashShort = c.evidence_hash ? `${c.evidence_hash.slice(0, 10)}...` : "<span class='pims-badge pims-badge-danger'>Ausente</span>";

    return `
      <tr>
        <td><span class="pims-font-mono" style="font-weight:600;">${code}</span></td>
        <td style="font-weight:500;">${c.data_subject_name || "Sin Nombre"}</td>
        <td><span class="pims-font-mono" style="color:var(--text-3);">${c.data_subject_id || "--"}</span></td>
        <td style="max-width:220px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;" title="${c.purpose || ''}">${c.purpose_category || c.purpose || "--"}</td>
        <td><span class="pims-badge pims-badge-neutral">${c.privacy_notice_version || "--"}</span></td>
        <td>${statusBadge}</td>
        <td><span class="pims-font-mono" style="font-size:11px;color:var(--text-3);" title="${c.evidence_hash || ''}">${hashShort}</span></td>
        <td>${auditBadge}</td>
        <td>
          <div class="pims-table-actions">
            <button class="pims-btn pims-btn-secondary pims-btn-sm" data-action="view-consent" data-code="${code}">Detalle</button>
            <a href="http://localhost:8000/consents?id=${code}&search=${code}" target="gestitel_pims_window" class="pims-btn pims-btn-ghost pims-btn-sm" title="Ver en GESTITEL (:8000)">${svgIcon("externalLink")}</a>
            ${c.status === 'O' ? `<button class="pims-btn pims-btn-danger pims-btn-sm" data-action="revoke-consent" data-code="${code}">Revocar</button>` : ''}
          </div>
        </td>
      </tr>
    `;
  }).join("");
}

export function renderConsentsView(container) {
  container.innerHTML = `
    <div class="pims-kpi-row" id="kpi-row">
      <div class="pims-kpi-card">
        <div class="pims-kpi-label">TOTAL CONSENTIMIENTOS</div>
        <div class="pims-kpi-val" id="kpi-total">--</div>
        <div class="pims-kpi-sub">Titulares registrados UNSA</div>
      </div>
      <div class="pims-kpi-card">
        <div class="pims-kpi-label">OTORGADOS VIGENTES</div>
        <div class="pims-kpi-val success" id="kpi-otorgados">--</div>
        <div class="pims-kpi-sub">Estado 'O' con hash íntegro</div>
      </div>
      <div class="pims-kpi-card">
        <div class="pims-kpi-label">REVOCADOS / OPUESTOS</div>
        <div class="pims-kpi-val warning" id="kpi-revocados">--</div>
        <div class="pims-kpi-sub">Estado 'R' con fecha trazable</div>
      </div>
      <div class="pims-kpi-card">
        <div class="pims-kpi-label">HALLAZGOS DE AUDITORÍA</div>
        <div class="pims-kpi-val danger" id="kpi-hallazgos">--</div>
        <div class="pims-kpi-sub">Reglas R-001 a R-018 activadas</div>
      </div>
    </div>

    <div class="pims-toolbar">
      <div class="pims-toolbar-group" style="flex:1;">
        <div class="pims-search-wrapper">
          <span class="pims-search-icon">${svgIcon("search")}</span>
          <input type="text" id="consent-search" class="pims-input pims-search-input" placeholder="Buscar por código, titular o DNI..." value="${state.searchFilter}" />
        </div>

        <select id="consent-status-filter" class="pims-select" style="min-width:170px;">
          <option value="all" ${state.statusFilter === 'all' ? 'selected' : ''}>Todos los Estados</option>
          <option value="O" ${state.statusFilter === 'O' ? 'selected' : ''}>Otorgado (O)</option>
          <option value="N" ${state.statusFilter === 'N' ? 'selected' : ''}>No Otorgado (N)</option>
          <option value="R" ${state.statusFilter === 'R' ? 'selected' : ''}>Revocado (R)</option>
          <option value="E" ${state.statusFilter === 'E' ? 'selected' : ''}>Expirado (E)</option>
        </select>
      </div>

      <div class="pims-toolbar-group">
        <button id="btn-export-excel" class="pims-btn pims-btn-secondary pims-btn-sm">Exportar XLSX</button>
        <button id="btn-seed-unsa" class="pims-btn pims-btn-secondary pims-btn-sm">${svgIcon("refresh")} <span>Cargar Dataset</span></button>
      </div>
    </div>

    <div class="pims-table-wrapper">
      <table class="pims-table" id="consents-table">
        <thead>
          <tr>
            <th>CÓDIGO</th>
            <th>TITULAR</th>
            <th>DNI</th>
            <th>PROCESO / FINALIDAD</th>
            <th>AVISO / POLÍTICA</th>
            <th>ESTADO</th>
            <th>HASH SHA-256</th>
            <th>DICTAMEN</th>
            <th>ACCIONES</th>
          </tr>
        </thead>
        <tbody id="consents-tbody">
          <tr><td colspan="9" style="text-align:center;padding:30px;color:#64748b;">Cargando padrón de consentimientos...</td></tr>
        </tbody>
      </table>
    </div>
  `;

  document.getElementById("consent-search")?.addEventListener("input", (e) => {
    state.searchFilter = e.target.value.toLowerCase();
    renderTable();
  });

  document.getElementById("consent-status-filter")?.addEventListener("change", (e) => {
    state.statusFilter = e.target.value;
    renderTable();
  });

  document.getElementById("btn-export-excel")?.addEventListener("click", () => {
    window.location.href = "/api/ce/export/consent";
  });

  document.getElementById("btn-seed-unsa")?.addEventListener("click", async () => {
    if (confirm("¿Cargar dataset sintético oficial UNSA 2026-B?")) {
      const res = await fetch("/api/ce/dataset/unsa/load", { method: "POST" });
      const data = await res.json();
      alert(data.message || "Dataset cargado.");
      fetchConsents();
      fetchFindings();
    }
  });

  renderKPIs();
  renderTable();
}
