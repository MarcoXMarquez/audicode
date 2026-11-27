// views/templates.js — ISO/IEC 27701:2025 39-Template Library View for AudiCode Workbench
import { api } from '../api.js';

export async function renderTemplatesView(container) {
  container.innerHTML = `<div class="p-6 text-slate-400">Cargando catálogo ISO/IEC 27701:2025 (39 plantillas)...</div>`;
  try {
    const data = await api.listPimsTemplates();
    const templates = data.templates || [];
    container.innerHTML = `
      <div class="p-6 space-y-4">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-4">
          <div>
            <h2 class="text-xl font-bold text-white">Biblioteca Maestra ISO/IEC 27701:2025 (${templates.length} Plantillas)</h2>
            <p class="text-xs text-slate-400 mt-1">Catálogo oficial PIMS integrado con Auditoría Forense v2, Remediación 0-Tokens y Sync Excel.</p>
          </div>
          <div class="flex gap-2">
            <select id="tpl-role-filter" class="bg-slate-900 border border-slate-700 rounded px-2.5 py-1.5 text-xs text-slate-200">
              <option value="ALL">Todos los roles (4.1)</option>
              <option value="CONTROLLER">PII Controller</option>
              <option value="PROCESSOR">PII Processor</option>
            </select>
            <select id="tpl-type-filter" class="bg-slate-900 border border-slate-700 rounded px-2.5 py-1.5 text-xs text-slate-200">
              <option value="all">Todos los formatos</option>
              <option value="docx">Word (.docx)</option>
              <option value="xlsx">Excel (.xlsx)</option>
              <option value="md">Markdown (.md)</option>
            </select>
          </div>
        </div>
        <div id="tpl-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3"></div>
      </div>
    `;

    const grid = container.querySelector('#tpl-grid');
    const renderCards = (items) => {
      grid.innerHTML = items.map(t => `
        <div class="bg-slate-900/80 border border-slate-800 rounded-lg p-3.5 flex flex-col justify-between gap-2">
          <div>
            <div class="flex items-center justify-between text-[11px] font-mono text-slate-400 mb-1">
              <span>#${String(t.id || t.order_index || 0).padStart(2, '0')} · ${(t.file_format || t.file_type || '').toUpperCase()}</span>
              <span class="px-1.5 py-0.5 rounded bg-slate-800 text-slate-300">${t.pims_role || t.role_scope || 'A'}</span>
            </div>
            <div class="font-semibold text-sm text-slate-100 leading-snug">${t.title}</div>
            <div class="text-[11px] text-slate-500 mt-1 truncate">${t.folder_group || t.folder || ''}</div>
          </div>
          <div class="flex items-center justify-between pt-2 border-t border-slate-800/80 gap-2">
            <button data-inst="${t.slug}" class="px-2.5 py-1 bg-blue-600 hover:bg-blue-700 text-white rounded text-xs">Instanciar</button>
            <button data-remed="${t.slug}" class="px-2.5 py-1 bg-slate-800 hover:bg-slate-700 text-sky-300 rounded text-xs">Cláusulas Modelo</button>
          </div>
        </div>
      `).join('');

      grid.querySelectorAll('[data-inst]').forEach(btn => {
        btn.addEventListener('click', async () => {
          const slug = btn.getAttribute('data-inst');
          const res = await api.instantiatePimsTemplate(slug, {});
          alert(`Instancia generada: ${res.output_path || res.code || slug}\nPlaceholders: ${res.placeholder_count || 0}`);
        });
      });

      grid.querySelectorAll('[data-remed]').forEach(btn => {
        btn.addEventListener('click', async () => {
          const slug = btn.getAttribute('data-remed');
          const res = await api.remediatePimsTemplate(slug, []);
          alert(`Remediación 0-Tokens (${slug}):\n\n${(res.suggested_clauses || []).join('\n\n')}`);
        });
      });
    };

    renderCards(templates);

    const applyFilter = () => {
      const r = container.querySelector('#tpl-role-filter').value;
      const ft = container.querySelector('#tpl-type-filter').value;
      const roleMap = { CONTROLLER: ['A', 'C', 'BOTH', 'CONTROLLER'], PROCESSOR: ['A', 'P', 'BOTH', 'PROCESSOR'] };
      const filtered = templates.filter(t => {
        const roleVal = t.pims_role || t.role_scope || 'A';
        const typeVal = t.file_format || t.file_type;
        if (r !== 'ALL' && !(roleMap[r] || ['A', 'BOTH']).includes(roleVal)) return false;
        if (ft !== 'all' && typeVal !== ft) return false;
        return true;
      });
      renderCards(filtered);
    };
    container.querySelector('#tpl-role-filter').addEventListener('change', applyFilter);
    container.querySelector('#tpl-type-filter').addEventListener('change', applyFilter);
  } catch (e) {
    container.innerHTML = `<div class="p-6 text-rose-400">Error cargando plantillas: ${e.message}</div>`;
  }
}
