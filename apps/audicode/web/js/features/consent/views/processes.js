/** View 4: Process Consent Necessity Matrix (SK-C01 / ISO 27701 7.2.2). */

import { svgIcon } from "../icons.js";
import { getFindingProcessCode, hooks, state } from "../state.js";

export function renderProcessesView(container) {
  container.innerHTML = `
    <div style="margin-bottom:var(--sp-5);">
      <h2 style="font-size:var(--fs-lg);font-weight:600;margin:0 0 4px 0;color:var(--text-1);">Determinación de Requerimiento de Consentimiento por Proceso (SK-C01 / Cláusula 7.2.2)</h2>
      <p style="font-size:var(--fs-xs);color:var(--text-3);margin:0;">
        Evaluación estricta de licitud conforme a los Arts. 12, 13 y 14 de la Ley N.° 29733 e ISO/IEC 27701:2025 §7.2.2.
        Distingue tratamientos donde el consentimiento es obligatorio frente a excepciones legales legítimas.
      </p>
    </div>

    <div class="pims-table-wrapper">
      <table class="pims-table">
        <thead>
          <tr>
            <th style="width:140px;">CÓDIGO</th>
            <th>MACROPROCESO UNIVERSITARIO</th>
            <th style="text-align:center;width:180px;">REQUIERE CONSENTIMIENTO</th>
            <th>BASE JURÍDICA APLICABLE</th>
            <th style="width:160px;text-align:center;">ARTÍCULO LEY 29733</th>
            <th style="text-align:center;width:160px;">DISCREPANCIAS DETECTADAS</th>
          </tr>
        </thead>
        <tbody>
          ${state.processes.map(p => {
            const isReq = p.requires_consent || p.requiere_consentimiento === "SÍ";
            const pFindings = state.findings.filter(f => getFindingProcessCode(f) === p.process_code);
            return `
              <tr>
                <td><span class="pims-font-mono" style="color:var(--info);font-weight:700;">${p.process_code}</span></td>
                <td>
                  <div style="font-weight:600;color:var(--text-1);">${p.process_name}</div>
                  <div style="font-size:var(--fs-2xs);color:var(--text-3);">${p.description || ""}</div>
                </td>
                <td style="text-align:center;">
                  ${isReq ?
                    `<span class="pims-badge pims-badge-warning">SÍ REQUIERE</span>` :
                    `<span class="pims-badge pims-badge-success">NO REQUIERE (EXCEPCIÓN)</span>`
                  }
                </td>
                <td style="font-size:var(--fs-xs);color:var(--text-2);">${p.base_legal}</td>
                <td style="text-align:center;font-size:var(--fs-xs);font-family:var(--font-mono);color:var(--info);">${p.articulo_ley}</td>
                <td style="text-align:center;">
                  <div style="display:flex;gap:var(--sp-1);justify-content:center;align-items:center;">
                    ${pFindings.length === 0 ?
                      `<span class="pims-badge pims-badge-success">0 hallazgos</span>` :
                      `<button class="pims-btn pims-btn-secondary pims-btn-sm btn-filter-proc-findings" data-proc="${p.process_code}">
                        ${pFindings.length} hallazgos
                      </button>`
                    }
                    <a href="http://localhost:8000/processes?proc=${p.process_code}&search=${p.process_code}" target="gestitel_pims_window" class="pims-btn pims-btn-ghost pims-btn-sm" title="Ver activos y flujo en GESTITEL (:8000)">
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
