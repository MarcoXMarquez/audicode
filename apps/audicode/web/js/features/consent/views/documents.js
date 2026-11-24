/** View 5: Comparative Document Viewer for Privacy Notices (Ley 29733 Art. 18) and DPAs (ISO 27701 7.2.7). */

import { svgIcon } from "../icons.js";
import { state } from "../state.js";

function formatDocumentMarkdown(text) {
  if (!text) return '<p class="pims-doc-p" style="color:#64748b;font-style:italic;">Texto normativo no disponible en catálogo.</p>';
  const lines = text.split('\n');
  const out = [];

  for (const rawLine of lines) {
    let line = rawLine.trim();
    if (!line) continue;

    line = line.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    line = line.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    line = line.replace(/`([^`]+)`/g, '<code class="pims-code-inline">$1</code>');

    if (line.startsWith("### ")) {
      out.push(`<h4 class="pims-doc-h3">${line.substring(4)}</h4>`);
    } else if (line.startsWith("## ")) {
      out.push(`<h3 class="pims-doc-h2">${line.substring(3)}</h3>`);
    } else if (line.startsWith("# ")) {
      out.push(`<div style="margin-bottom:10px;"><span class="pims-doc-h1">${line.substring(2)}</span></div>`);
    } else {
      const clauseMatch = line.match(/^(\d+)\.\s+([^:]+):(?:\s*(.*))?$/);
      if (clauseMatch) {
        const num = clauseMatch[1];
        const title = clauseMatch[2].trim();
        const body = (clauseMatch[3] || "").trim();
        out.push(
          `<div class="pims-doc-clause-card">` +
            `<div class="pims-doc-clause-badge">${num}</div>` +
            `<div class="pims-doc-clause-body">` +
              `<strong class="pims-doc-clause-title">${title}:</strong> ` +
              `<span class="pims-doc-clause-text">${body}</span>` +
            `</div>` +
          `</div>`
        );
      } else {
        const simpleNumbered = line.match(/^(\d+)\.\s+(.*)$/);
        if (simpleNumbered) {
          out.push(
            `<div class="pims-doc-clause-card">` +
              `<div class="pims-doc-clause-badge">${simpleNumbered[1]}</div>` +
              `<div class="pims-doc-clause-body"><span class="pims-doc-clause-text">${simpleNumbered[2]}</span></div>` +
            `</div>`
          );
        } else {
          out.push(`<p class="pims-doc-p">${line}</p>`);
        }
      }
    }
  }

  return `<div class="pims-doc-markdown-container">${out.join("")}</div>`;
}

export function renderDocumentsView(container) {
  const selectedCode = state.selectedDocCode || (state.documents[0] ? state.documents[0].code : "POL-UNSA-BIEN-v2.0");
  const doc = state.documents.find(d => d.code === selectedCode) || state.documents[0] || {};
  const isDPA = (doc.category || "").includes("DPA") || (doc.category || "").includes("CONTRATO");

  const avisoElements = [
    {
      num: 1,
      title: "Identidad y Domicilio del Responsable",
      norm: "Art. 18 inc. a",
      desc: "Identificación clara de la UNSA como titular del banco de datos.",
      match: doc.content_md && (doc.content_md.toLowerCase().includes("universidad nacional de san agustín") || doc.content_md.includes("20163646499")),
      remediation: {
        diag: "El instrumento no identifica explícitamente el RUC o domicilio legal de la UNSA.",
        action: "Incorporar cláusula de personería jurídica con RUC 20163646499 y domicilio en Calle Santa Catalina 117.",
        clause: "El responsable del tratamiento es la Universidad Nacional de San Agustín de Arequipa (UNSA), con RUC 20163646499, domicilio en Calle Santa Catalina N.° 117, Arequipa."
      }
    },
    {
      num: 2,
      title: "Finalidad Determinada y Lícita",
      norm: "Art. 18 inc. b",
      desc: "Explicación de las finalidades específicas del tratamiento.",
      match: doc.content_md && doc.content_md.toLowerCase().includes("finalidad"),
      remediation: {
        diag: "Finalidades genéricas o sin desglose de usos primarios y secundarios.",
        action: "Describir taxativamente las finalidades académicas y operativas del servicio.",
        clause: "Los datos recopilados serán tratados exclusivamente para la gestión académica, matrícula y control institucional. Queda prohibido su uso para fines distintos a los declarados."
      }
    },
    {
      num: 3,
      title: "Destinatarios de Transferencia",
      norm: "Art. 18 inc. c",
      desc: "Identificación de receptores nacionales o internacionales.",
      match: doc.content_md && (doc.content_md.toLowerCase().includes("destinatario") || doc.content_md.toLowerCase().includes("transferencia")),
      remediation: {
        diag: "Omisión de destinatarios de cesión, transferencia a terceros o flujo transfronterizo.",
        action: "Indicar destinatarios públicos (SUNEDU/MINEDU) y proveedores bajo contrato DPA.",
        clause: "Los datos personales podrán ser comunicados a entidades públicas por mandato de ley (SUNEDU, MINEDU) o a encargados bajo contrato DPA. No se realiza transferencia comercial ni internacional."
      }
    },
    {
      num: 4,
      title: "Carácter Obligatorio o Facultativo",
      norm: "Art. 18 inc. d",
      desc: "Consecuencias expresas de la negativa o reticencia a brindar datos.",
      match: doc.content_md && (doc.content_md.toLowerCase().includes("facultativo") || doc.content_md.toLowerCase().includes("consecuencia")),
      remediation: {
        diag: "Falta de advertencia de voluntariedad o de alternativa no biométrica.",
        action: "Consignar carácter facultativo para datos sensibles y prever verificación presencial alternativa.",
        clause: "La entrega de datos de identificación es obligatoria; la entrega de datos biométricos es facultativa, pudiendo el titular identificarse mediante carnet universitario físico en caso de negativa."
      }
    },
    {
      num: 5,
      title: "Ejercicio de Derechos ARCO-P",
      norm: "Art. 18 inc. e",
      desc: "Procedimiento y canales para acceso, rectificación, cancelación u oposición.",
      match: doc.content_md && doc.content_md.toLowerCase().includes("arco"),
      remediation: {
        diag: "Falta de canal electrónico oficial y plazos para atención de derechos ARCO.",
        action: "Consignar correo institucional de privacidad y mesa de partes virtual con plazos de ley.",
        clause: "El titular podrá ejercer sus derechos ARCO de forma gratuita mediante correo a privacidad@unsa.edu.pe o en Mesa de Partes Virtual, con plazos de atención según D.S. 003-2013-JUS."
      }
    },
    {
      num: 6,
      title: "Plazo de Conservación y Banco de Datos",
      norm: "Art. 18 inc. f",
      desc: "Denominación del banco registrado ante la Autoridad Nacional de Protección de Datos.",
      match: doc.content_md && (doc.content_md.toLowerCase().includes("banco de datos") || doc.content_md.toLowerCase().includes("plazo")),
      remediation: {
        diag: "Omisión del nombre del banco de datos registrado ante la ANPD o tiempo de conservación.",
        action: "Indicar el banco de datos oficial y definir plazo razonable según ciclo de vida institucional.",
        clause: "Los datos formarán parte del banco de datos 'Usuarios y Beneficiarios Institucionales' inscrito ante la ANPD y se conservarán por el plazo de la relación institucional y 5 años adicionales de archivo legal."
      }
    }
  ];

  const dpaClauses = [
    {
      num: 1, title: "Instrucciones documentadas del Responsable", norm: "ISO 27701 §7.2.7 a",
      match: doc.content_md && doc.content_md.toLowerCase().includes("instrucciones"),
      remediation: {
        diag: "El acuerdo carece de limitación expresa a instrucciones documentadas de la UNSA.",
        action: "Estipular que el encargado actúa solo bajo orden escrita del Responsable.",
        clause: "El Encargado tratará los datos única y exclusivamente conforme a las instrucciones documentadas de la UNSA, prohibiéndose cualquier uso ajeno al contrato."
      }
    },
    {
      num: 2, title: "Compromiso de Confidencialidad del personal", norm: "ISO 27701 §7.2.7 b",
      match: doc.content_md && doc.content_md.toLowerCase().includes("confidencialidad"),
      remediation: {
        diag: "Falta de obligación formal de suscripción de acuerdos de confidencialidad con el personal.",
        action: "Garantizar compromiso formal de secreto profesional por escrito.",
        clause: "El Encargado garantiza que su personal autorizado ha suscrito compromisos formales de confidencialidad vigentes incluso tras la terminación contractual."
      }
    },
    {
      num: 3, title: "Medidas de seguridad técnicas y organizativas", norm: "ISO 27701 §7.2.7 c",
      match: doc.content_md && doc.content_md.toLowerCase().includes("seguridad"),
      remediation: {
        diag: "Ausencia de especificación de estándares de cifrado y controles de acceso.",
        action: "Exigir medidas técnicas alineadas a ISO/IEC 27001 e ISO/IEC 27701.",
        clause: "El Encargado aplicará cifrado en tránsito TLS 1.3, cifrado en reposo AES-256 y control de acceso basado en roles."
      }
    },
    {
      num: 4, title: "Restricción de subencargados sin autorización", norm: "ISO 27701 §7.2.7 d",
      match: doc.content_md && (doc.content_md.toLowerCase().includes("subencargado") || doc.content_md.toLowerCase().includes("subcontrat")),
      remediation: {
        diag: "Permite subcontratación tácita sin autorización previa de la UNSA.",
        action: "Exigir consentimiento previo por escrito para cualquier subencargo.",
        clause: "Queda prohibida la subcontratación de terceros sin autorización previa, expresa y por escrito de la UNSA."
      }
    },
    {
      num: 5, title: "Asistencia en derechos de los titulares (ARCO)", norm: "ISO 27701 §7.2.7 e",
      match: doc.content_md && (doc.content_md.toLowerCase().includes("titulares") || doc.content_md.toLowerCase().includes("arco")),
      remediation: {
        diag: "No se establece plazo ni obligación técnica de asistencia en solicitudes ARCO.",
        action: "Estipular canal de asistencia técnica en un plazo máximo de 48 horas.",
        clause: "El Encargado asistirá técnicamente a la UNSA para atender solicitudes ARCO en un plazo no mayor a 48 horas hábiles."
      }
    },
    {
      num: 6, title: "Notificación inmediata de brechas e incidentes", norm: "ISO 27701 §7.2.7 f",
      match: doc.content_md && (doc.content_md.toLowerCase().includes("incidente") || doc.content_md.toLowerCase().includes("brecha") || doc.content_md.toLowerCase().includes("notificac")),
      remediation: {
        diag: "Omisión de protocolo perentorio de notificación de violaciones de seguridad.",
        action: "Obligar a notificar incidentes de seguridad en menos de 24 horas a la UNSA.",
        clause: "El Encargado notificará formalmente cualquier incidente de seguridad o brecha de datos en un plazo perentorio máximo de 24 horas."
      }
    },
    {
      num: 7, title: "Supresión o devolución de datos al término", norm: "ISO 27701 §7.2.7 g",
      match: doc.content_md && (doc.content_md.toLowerCase().includes("supresión") || doc.content_md.toLowerCase().includes("devolución") || doc.content_md.toLowerCase().includes("destrucc")),
      remediation: {
        diag: "No se define el destino final de los datos al extinguirse el servicio.",
        action: "Exigir devolución íntegra o destrucción certificada irrecuperable.",
        clause: "A la terminación del contrato, el Encargado devolverá o destruirá de forma certificada e irrecuperable todos los datos personales en su poder."
      }
    },
    {
      num: 8, title: "Disposición a auditorías e inspecciones", norm: "ISO 27701 §7.2.7 h",
      match: doc.content_md && (doc.content_md.toLowerCase().includes("auditoría") || doc.content_md.toLowerCase().includes("inspección")),
      remediation: {
        diag: "Restringe el acceso del Responsable para auditar el cumplimiento de controles.",
        action: "Garantizar derecho de auditoría in situ y revisión de evidencias forenses.",
        clause: "El Encargado pondrá a disposición de la UNSA y la ANPD toda evidencia necesaria y permitirá auditorías e inspecciones in situ."
      }
    }
  ];

  const checklist = isDPA ? dpaClauses : avisoElements;
  const compliesCount = checklist.filter(item => item.match).length;

  container.innerHTML = `
    <div class="pims-toolbar" style="margin-bottom:var(--sp-4);justify-content:space-between;">
      <div>
        <h2 style="font-size:var(--fs-lg);font-weight:600;margin:0 0 2px 0;color:var(--text-1);">Visor Forense Comparativo Side-by-Side (Avisos de Privacidad & DPAs)</h2>
        <p style="font-size:var(--fs-xs);color:var(--text-3);margin:0;">
          Inspección textual directa del instrumento normativo frente a la matriz de verificación de Ley N.° 29733 (Art. 18) e ISO/IEC 27701:2025 Cláusula 7.2.7.
        </p>
      </div>
      <div style="display:flex;align-items:center;gap:var(--sp-2);">
        <label style="font-size:var(--fs-xs);color:var(--text-3);white-space:nowrap;">Documento:</label>
        <select id="doc-selector" class="pims-select" style="min-width:240px;">
          ${state.documents.map(d => `<option value="${d.code}" ${d.code === doc.code ? "selected" : ""}>${d.code} (${d.category || "DOC"})</option>`).join("")}
        </select>
      </div>
    </div>

    <div class="pims-doc-comparative-layout">
      <div class="pims-doc-panel">
        <div style="padding:var(--sp-3) var(--sp-4);border-bottom:1px solid var(--border-subtle);background:var(--surface-1);display:flex;align-items:center;justify-content:space-between;gap:var(--sp-2);">
          <div style="min-width:0;">
            <div style="font-size:var(--fs-sm);font-weight:600;color:var(--text-1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">${doc.name || doc.code}</div>
            <div style="font-size:var(--fs-2xs);color:var(--text-3);">Resp: ${doc.responsible || "UNSA"} · Aprobado: ${doc.approved_at || "2026-01"}</div>
          </div>
          <div style="display:flex;align-items:center;gap:var(--sp-2);flex-shrink:0;">
            <button class="pims-btn pims-btn-secondary pims-btn-sm" data-action="ask-copilot-doc" data-code="${doc.code}" style="white-space:nowrap;">
              ${svgIcon("shield")} <span>Auditar con Copiloto</span>
            </button>
            <span class="pims-badge pims-badge-neutral pims-font-mono">${doc.code}</span>
            <a href="http://localhost:8000/documents?doc=${doc.code}&search=${doc.code}" target="gestitel_pims_window" class="pims-btn pims-btn-ghost pims-btn-sm" title="Ver instrumento en GESTITEL (:8000)" style="white-space:nowrap;">
              ${svgIcon("externalLink")} <span>GESTITEL</span>
            </a>
          </div>
        </div>

        <div class="pims-doc-text-body">
          <div class="pims-doc-text-inner pims-prose">
            ${formatDocumentMarkdown(doc.content_md)}
          </div>
        </div>
      </div>

      <div class="pims-doc-panel">
        <div style="padding:var(--sp-3) var(--sp-4);border-bottom:1px solid var(--border-subtle);background:var(--surface-1);display:flex;align-items:center;justify-content:space-between;gap:var(--sp-2);">
          <div>
            <div style="font-size:var(--fs-sm);font-weight:600;color:var(--info);">
              ${isDPA ? "Control ISO 27701 §7.2.7 (8 Cláusulas DPA)" : "Matriz Art. 18 Ley 29733 (6 Elementos Informativos)"}
            </div>
            <div style="font-size:var(--fs-2xs);color:var(--text-3);">Cumplimiento verificable: ${compliesCount} de ${checklist.length} elementos conformes</div>
          </div>
          <span class="pims-badge ${compliesCount === checklist.length ? 'pims-badge-success' : 'pims-badge-warning'}">
            ${compliesCount === checklist.length ? "CONFORME" : "BRECHA DETECTADA"}
          </span>
        </div>

        <div class="pims-doc-checklist-body">
          ${checklist.map(item => `
            <div class="pims-check-item ${item.match ? 'conforme' : 'gap'}" data-doc="${doc.code}" data-num="${item.num}" data-title="${item.title}" data-norm="${item.norm}" data-is-dpa="${isDPA ? 'true' : 'false'}" ${item.match ? '' : 'title="Clic derecho o botón para subsanar con Copiloto PIMS"'}>
              <div class="pims-check-header">
                <span class="pims-check-title">${item.num}. ${item.title}</span>
                <div style="display:flex;align-items:center;gap:var(--sp-2);">
                  ${item.match ? '' : '<span class="pims-anticlick-hint">Anticlic: Subsanar</span>'}
                  <span class="pims-check-badge ${item.match ? 'conforme' : 'gap'}">
                    ${item.match ? "CUMPLE" : "GAP (OMISIÓN)"}
                  </span>
                </div>
              </div>
              <div class="pims-check-desc">Exigencia legal: <span class="pims-font-mono" style="color:var(--info);">${item.norm}</span></div>
              ${item.match ?
                `<div class="pims-check-quote">Cláusula presente e identificada en el cuerpo del documento evaluado.</div>` :
                `<div class="pims-gap-summary">
                  Infracción ${isDPA ? "R-015" : "R-014"}: El documento carece de estipulación expresa para esta exigencia.
                 </div>
                 <div class="pims-gap-popover">
                   <div class="pims-popover-header">
                     <span class="pims-popover-tag">${isDPA ? 'Control ISO 27701 §7.2.7' : 'Ley 29733 Art. 18'}</span>
                     <span class="pims-popover-status">Infracción ${isDPA ? 'R-015' : 'R-014'}</span>
                   </div>
                   <div class="pims-popover-body">
                     <div class="pims-popover-section">
                       <div class="pims-popover-label">Diagnóstico de la Brecha:</div>
                       <div class="pims-popover-text">${item.remediation?.diag || 'Omisión detectada en el cuerpo del instrumento.'}</div>
                     </div>
                     <div class="pims-popover-section">
                       <div class="pims-popover-label">Medida Correctiva Requerida:</div>
                       <div class="pims-popover-text">${item.remediation?.action || 'Incorporar cláusula conforme para subsanar la observación.'}</div>
                     </div>
                     <div class="pims-popover-section">
                       <div class="pims-popover-label">Cláusula Modelo Recomendada:</div>
                       <div class="pims-popover-code">${item.remediation?.clause || 'Redacción conforme lista para incorporar.'}</div>
                     </div>
                   </div>
                   <div class="pims-popover-footer">
                     <span class="pims-popover-shortcut">Anticlic en esta tarjeta para enviar al Copiloto</span>
                     <button class="pims-btn pims-btn-primary pims-btn-xs" data-action="subsanar-gap-btn" data-doc="${doc.code}" data-num="${item.num}" data-title="${item.title}" data-norm="${item.norm}">
                       Subsanar con Copiloto
                     </button>
                   </div>
                 </div>`
              }
            </div>
          `).join("")}
        </div>
      </div>
    </div>
  `;

  document.getElementById("doc-selector")?.addEventListener("change", (e) => {
    state.selectedDocCode = e.target.value;
    renderDocumentsView(container);
  });
}
