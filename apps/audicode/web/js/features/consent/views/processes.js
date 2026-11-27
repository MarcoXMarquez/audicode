/** View 4: Process Consent Necessity Matrix (SK-C01 / ISO 27701 7.2.2). */

import { svgIcon } from "../icons.js";
import { getFindingProcessCode, hooks, state } from "../state.js";

export function renderProcessesView(container) {
  container.innerHTML = `
    <div class="pims-table-wrapper">
      <table class="pims-table">
        <thead>
          <tr>
            <th>Código</th>
            <th>Macroproceso universitario</th>
            <th class="pims-th-center">Requiere consentimiento</th>
            <th>Base jurídica aplicable</th>
            <th class="pims-th-center">Artículo Ley 29733</th>
            <th class="pims-th-center">Discrepancias</th>
          </tr>
        </thead>
        <tbody>
          ${state.processes.map(p => {
            const pCode = p.process_code || p.code || "";
            const pName = p.process_name || p.name || "";
            const pDesc = p.description || p.objective || "";
            const isReq = p.requires_consent === true || p.requires_consent === "SÍ" || p.requiere_consentimiento === "SÍ";
            const baseLegal = p.base_legal || p.legal_basis || "--";
            const artLey = p.articulo_ley || (isReq ? "Art. 13" : "Art. 14");
            const pFindings = state.findings.filter(f => getFindingProcessCode(f) === pCode);
            return `
              <tr>
                <td><span class="pims-font-mono">${pCode}</span></td>
                <td>
                  <div class="pims-td-strong">${pName}</div>
                  <div class="pims-td-sub">${pDesc}</div>
                </td>
                <td class="pims-td-center">
                  ${isReq ?
                    `<span class="pims-badge pims-badge-warning">SÍ REQUIERE</span>` :
                    `<span class="pims-badge pims-badge-success">NO REQUIERE (EXCEPCIÓN)</span>`
                  }
                </td>
                <td>${baseLegal}</td>
                <td class="pims-td-center pims-font-mono">${artLey}</td>
                <td class="pims-td-center">
                  <div class="pims-table-actions">
                    ${pFindings.length === 0 ?
                      `<span class="pims-badge pims-badge-success">0 hallazgos</span>` :
                      `<button class="pims-btn pims-btn-secondary pims-btn-sm btn-filter-proc-findings" data-proc="${pCode}">
                        ${pFindings.length} hallazgos
                      </button>`
                    }
                    <a href="${window.location.protocol}//${window.location.hostname}:8000/processes?proc=${pCode}&search=${pCode}" target="gestitel_pims_window" class="pims-btn pims-btn-ghost pims-btn-sm" title="Ver activos y flujo en GESTITEL (:8000)">
                      ${svgIcon("externalLink")}
                    </a>
                  </div>
                </td>
              </tr>
            `;
          }).join("")}
        </tbody>
      </table>
    </div>
  `;

  container.querySelectorAll(".btn-filter-proc-findings").forEach(btn => {
    btn.addEventListener("click", () => {
      const proc = btn.getAttribute("data-proc");
      state.findingsFilter.process = proc;
      state.currentView = "findings";
      hooks.renderView();
    });
  });
}
