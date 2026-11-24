/** View 6: Document and Batch Spreadsheet Forensic Auditor. */

import { svgIcon } from "../icons.js";
import { getReportHtml } from "../modals.js";
import { state } from "../state.js";

export function renderAuditorView(container) {
  container.innerHTML = `
    <div style="margin-bottom:var(--sp-5);">
      <h2 style="font-size:var(--fs-lg);font-weight:600;margin:0 0 4px 0;color:var(--text-1);">Módulo de Auditoría Forense de Documentos y Padrones</h2>
      <p style="font-size:var(--fs-xs);color:var(--text-3);margin:0;">
        Sube o arrastra archivos para someterlos a verificación determinística inmediata con cálculo de hash SHA-256.
      </p>
    </div>

    <div class="pims-dropzone">
      <div class="pims-dropzone-icon">
        ${svgIcon("uploadCloud", "pims-icon-lg")}
      </div>
      <div class="pims-dropzone-title">Arrastra tus archivos aquí o selecciónalos desde tu equipo</div>
      <div class="pims-dropzone-help">
        Soporta plantillas Excel (.xlsx), Políticas en PDF (.pdf), Contratos DPA (.docx) y textos normativos (.txt)
      </div>
      <button class="pims-btn pims-btn-primary" id="btn-upload-file-auditor-tab">
        Seleccionar Archivo
      </button>
    </div>

    <div id="auditor-results-container">
      ${state.lastAuditReport ? getReportHtml(state.lastAuditReport) : `
        <div style="padding:var(--sp-6);text-align:center;color:var(--text-3);font-size:var(--fs-sm);">
          Aún no has auditado ningún archivo en esta sesión.
        </div>
      `}
    </div>
  `;
}
