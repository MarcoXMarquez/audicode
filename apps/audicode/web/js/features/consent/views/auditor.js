/** View 6: Document and Batch Spreadsheet Forensic Auditor. */

import { svgIcon } from "../icons.js";
import { getReportHtml } from "../modals.js";
import { state } from "../state.js";

export function renderAuditorView(container) {
  container.innerHTML = `
    <div class="pims-dropzone">
      <div class="pims-dropzone-icon">
        ${svgIcon("uploadCloud", "pims-icon-lg")}
      </div>
      <div class="pims-dropzone-title">Arrastra un documento o padrón para auditar</div>
      <div class="pims-dropzone-help">
        Formatos aceptados: PDF · DOCX · XLSX · TXT (cálculo SHA-256 y evaluación determinística)
      </div>
      <button class="pims-btn pims-btn-primary" id="btn-upload-file-auditor-tab">
        Seleccionar archivo para auditar
      </button>
    </div>

    <div id="auditor-results-container">
      ${state.lastAuditReport ? getReportHtml(state.lastAuditReport) : `
        <div class="pims-empty-state">
          Aún no has auditado ningún archivo en esta sesión.
        </div>
      `}
    </div>
  `;
}
