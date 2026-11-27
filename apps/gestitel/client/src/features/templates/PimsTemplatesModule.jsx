import React, { useEffect, useState, useMemo } from 'react';
import {
  FileText,
  FileSpreadsheet,
  BookOpen,
  Sparkles,
  CheckCircle2,
  AlertTriangle,
  ExternalLink,
  RefreshCw,
  Filter,
  Layers,
  ShieldCheck,
} from 'lucide-react';

const STATUS_BADGE = {
  V: 'bg-emerald-500/15 text-emerald-400 border-emerald-500/30',
  R: 'bg-amber-500/15 text-amber-400 border-amber-500/30',
  B: 'bg-sky-500/15 text-sky-400 border-sky-500/30',
  O: 'bg-slate-500/15 text-slate-400 border-slate-500/30',
};

export default function PimsTemplatesModule() {
  const [templates, setTemplates] = useState([]);
  const [instances, setInstances] = useState([]);
  const [orgProfile, setOrgProfile] = useState({ pims_role: 'BOTH', org_name: 'UNSA' });
  const [roadmap, setRoadmap] = useState({ steps: [], completed_count: 0, total_steps: 15 });
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('catalog');
  const [roleFilter, setRoleFilter] = useState('ALL');
  const [typeFilter, setTypeFilter] = useState('ALL');
  const [search, setSearch] = useState('');
  const [toast, setToast] = useState('');

  const loadAll = async () => {
    setLoading(true);
    try {
      const [tRes, iRes, oRes, rRes] = await Promise.all([
        fetch('/api/pims-templates/'),
        fetch('/api/pims-instances/'),
        fetch('/api/organization-profile/'),
        fetch('/api/pims-roadmap/'),
      ]);
      if (tRes.ok) {
        const td = await tRes.json();
        setTemplates(td.templates || td || []);
      }
      if (iRes.ok) {
        const id = await iRes.json();
        setInstances(id.instances || id || []);
      }
      if (oRes.ok) {
        const od = await oRes.json();
        if (od && od.pims_role) setOrgProfile(od);
      }
      if (rRes.ok) {
        const rd = await rRes.json();
        setRoadmap(rd);
      }
    } catch (e) {
      setToast(`Error cargando datos PIMS: ${e.message}`);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadAll();
  }, []);

  const handleRoleChange = async (newRole) => {
    setOrgProfile((p) => ({ ...p, pims_role: newRole }));
    try {
      await fetch('/api/organization-profile/', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ...orgProfile, pims_role: newRole }),
      });
      setToast(`Rol PIMS (cláusula 4.1) actualizado a ${newRole}.`);
    } catch (e) {
      setToast(`Error actualizando rol: ${e.message}`);
    }
  };

  const handleInstantiate = async (tpl) => {
    try {
      const res = await fetch(`/api/pims-templates/${tpl.slug}/instantiate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ tenant_slug: 'unsa' }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || 'Error al instanciar');
      setToast(`Instancia creada en Borrador ('B'): ${data.instance?.code || tpl.slug}`);
      loadAll();
    } catch (e) {
      setToast(`Error instanciando ${tpl.slug}: ${e.message}`);
    }
  };

  const handlePromote = async (inst) => {
    try {
      const res = await fetch(`/api/pims-instances/${inst.id}/promote`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ strip_template_notes: true }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail?.message || data.detail || 'Bloqueado por R-023');
      setToast(`Instancia ${inst.code} promovida a Vigente ('V').`);
      loadAll();
    } catch (e) {
      setToast(`Gate R-023: ${e.message}`);
    }
  };

  const filteredTemplates = useMemo(() => {
    const roleMap = { CONTROLLER: ['A', 'C', 'BOTH', 'CONTROLLER'], PROCESSOR: ['A', 'P', 'BOTH', 'PROCESSOR'] };
    return templates.filter((t) => {
      const ftype = t.file_format || t.file_type;
      const rscope = t.pims_role || t.role_scope || 'A';
      const folder = t.folder_group || t.folder || '';
      if (typeFilter !== 'ALL' && ftype !== typeFilter) return false;
      if (roleFilter !== 'ALL' && !(roleMap[roleFilter] || ['A', 'BOTH']).includes(rscope)) return false;
      if (search.trim()) {
        const q = search.toLowerCase();
        return (
          (t.title || '').toLowerCase().includes(q) ||
          (t.slug || '').toLowerCase().includes(q) ||
          folder.toLowerCase().includes(q)
        );
      }
      return true;
    });
  }, [templates, typeFilter, roleFilter, search]);

  const FileIcon = ({ type }) => {
    if (type === 'xlsx') return <FileSpreadsheet className="w-4 h-4 text-emerald-400" />;
    if (type === 'md') return <BookOpen className="w-4 h-4 text-purple-400" />;
    return <FileText className="w-4 h-4 text-sky-400" />;
  };

  return (
    <div className="flex-1 overflow-y-auto p-6 bg-slate-950 text-slate-100">
      <div className="max-w-7xl mx-auto space-y-6">
        <div className="flex flex-wrap items-center justify-between gap-4 border-b border-slate-800 pb-4">
          <div>
            <h2 className="text-2xl font-bold text-white flex items-center gap-2">
              <Layers className="w-6 h-6 text-sky-400" />
              Biblioteca PIMS ISO/IEC 27701:2025 (39 Plantillas)
            </h2>
            <p className="text-sm text-slate-400 mt-1">
              Gestión documental completa PIMS — {orgProfile.org_name}
            </p>
          </div>
          <div className="flex items-center gap-3">
            <select
              value={orgProfile.pims_role || 'BOTH'}
              onChange={(e) => handleRoleChange(e.target.value)}
              className="bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-sm text-slate-200"
              title="Rol PIMS según cláusula 4.1"
            >
              <option value="BOTH">Rol 4.1: Ambos (Controller + Processor)</option>
              <option value="CONTROLLER">Rol 4.1: PII Controller (Tabla A.1)</option>
              <option value="PROCESSOR">Rol 4.1: PII Processor (Tabla A.2)</option>
            </select>
            <button
              onClick={loadAll}
              className="flex items-center gap-2 px-3 py-2 bg-slate-800 hover:bg-slate-700 rounded-lg text-sm"
            >
              <RefreshCw className="w-4 h-4" />
              Actualizar
            </button>
          </div>
        </div>

        {toast && (
          <div className="bg-sky-950/60 border border-sky-700/60 text-sky-200 px-4 py-2.5 rounded-lg text-sm flex items-center justify-between">
            <span>{toast}</span>
            <button onClick={() => setToast('')} className="text-xs text-sky-400 hover:underline">
              Cerrar
            </button>
          </div>
        )}

        <div className="flex gap-2 border-b border-slate-800 pb-2">
          {[
            { id: 'catalog', label: `Catálogo Maestro (${templates.length})` },
            { id: 'instances', label: `Instancias UNSA (${instances.length})` },
            { id: 'roadmap', label: `Hoja de Ruta #02 (${roadmap.completed_count || 0}/15)` },
          ].map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`px-4 py-2 rounded-lg text-sm font-medium transition ${
                activeTab === tab.id
                  ? 'bg-blue-600 text-white'
                  : 'bg-slate-900 text-slate-400 hover:text-slate-200'
              }`}
            >
              {tab.label}
            </button>
          ))}
        </div>

        {loading ? (
          <div className="text-slate-400 py-12 text-center">Cargando biblioteca ISO/IEC 27701:2025...</div>
        ) : activeTab === 'catalog' ? (
          <div className="space-y-4">
            <div className="flex flex-wrap gap-3 items-center bg-slate-900/70 p-3 rounded-xl border border-slate-800">
              <Filter className="w-4 h-4 text-slate-400" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Buscar por nombre, código o carpeta..."
                className="flex-1 min-w-[220px] bg-slate-950 border border-slate-800 rounded-lg px-3 py-1.5 text-sm text-slate-200"
              />
              <select
                value={typeFilter}
                onChange={(e) => setTypeFilter(e.target.value)}
                className="bg-slate-950 border border-slate-800 rounded-lg px-3 py-1.5 text-sm"
              >
                <option value="ALL">Todos los formatos</option>
                <option value="docx">Word (.docx)</option>
                <option value="xlsx">Excel (.xlsx)</option>
                <option value="md">Markdown (.md)</option>
              </select>
              <select
                value={roleFilter}
                onChange={(e) => setRoleFilter(e.target.value)}
                className="bg-slate-950 border border-slate-800 rounded-lg px-3 py-1.5 text-sm"
              >
                <option value="ALL">Todos los roles</option>
                <option value="CONTROLLER">Solo Controller</option>
                <option value="PROCESSOR">Solo Processor</option>
              </select>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {filteredTemplates.map((tpl) => (
                <div
                  key={tpl.slug}
                  className="bg-slate-900/90 border border-slate-800 rounded-xl p-4 flex flex-col justify-between gap-3 hover:border-slate-700 transition"
                >
                  <div>
                    <div className="flex items-center justify-between gap-2 mb-2">
                      <span className="inline-flex items-center gap-1.5 text-xs font-mono text-slate-400">
                        <FileIcon type={tpl.file_format || tpl.file_type} />
                        #{String(tpl.id || tpl.order_index || 0).padStart(2, '0')} · {(tpl.file_format || tpl.file_type || '').toUpperCase()}
                      </span>
                      <span className="text-[11px] px-2 py-0.5 rounded bg-slate-800 text-slate-300">
                        {tpl.pims_role || tpl.role_scope || 'A'}
                      </span>
                    </div>
                    <h3 className="font-semibold text-white text-sm leading-snug">{tpl.title}</h3>
                    <p className="text-xs text-slate-400 mt-1 truncate" title={tpl.folder_group || tpl.folder}>
                      {tpl.folder_group || tpl.folder}
                    </p>
                  </div>
                  <div className="flex items-center justify-between gap-2 pt-2 border-t border-slate-800/80">
                    <button
                      onClick={() => handleInstantiate(tpl)}
                      className="px-3 py-1.5 bg-blue-600 hover:bg-blue-700 text-white rounded-lg text-xs font-medium"
                    >
                      Instanciar
                    </button>
                    <a
                      href={`${window.location.protocol}//${window.location.hostname}:7000/?view=templates&slug=${encodeURIComponent(tpl.slug)}`}
                      target="audicode_workbench_window"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1 text-xs text-sky-400 hover:text-sky-300"
                    >
                      <Sparkles className="w-3.5 h-3.5" />
                      Auditar en AudiCode
                      <ExternalLink className="w-3 h-3" />
                    </a>
                  </div>
                </div>
              ))}
            </div>
          </div>
        ) : activeTab === 'instances' ? (
          <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden">
            <table className="w-full text-left text-sm">
              <thead className="bg-slate-950/70 text-slate-400 text-xs uppercase">
                <tr>
                  <th className="px-4 py-3">Código</th>
                  <th className="px-4 py-3">Título</th>
                  <th className="px-4 py-3">Estado</th>
                  <th className="px-4 py-3">Placeholders / Comentarios</th>
                  <th className="px-4 py-3 text-right">Acciones</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800">
                {instances.map((inst) => (
                  <tr key={inst.id || inst.code} className="hover:bg-slate-800/40">
                    <td className="px-4 py-3 font-mono text-xs text-sky-300">{inst.code}</td>
                    <td className="px-4 py-3 text-slate-200">{inst.title}</td>
                    <td className="px-4 py-3">
                      <span
                        className={`inline-flex px-2 py-0.5 rounded border text-xs font-semibold ${
                          STATUS_BADGE[inst.status] || STATUS_BADGE.B
                        }`}
                      >
                        {inst.status}
                      </span>
                    </td>
                    <td className="px-4 py-3 text-xs">
                      {inst.placeholder_count > 0 || inst.comment_count > 0 ? (
                        <span className="inline-flex items-center gap-1 text-amber-400">
                          <AlertTriangle className="w-3.5 h-3.5" />
                          {inst.placeholder_count || 0} placeholders · {inst.comment_count || 0} comentarios
                        </span>
                      ) : (
                        <span className="inline-flex items-center gap-1 text-emerald-400">
                          <CheckCircle2 className="w-3.5 h-3.5" />
                          Limpio
                        </span>
                      )}
                    </td>
                    <td className="px-4 py-3 text-right">
                      {inst.status !== 'V' && (
                        <button
                          onClick={() => handlePromote(inst)}
                          className="inline-flex items-center gap-1 px-2.5 py-1 bg-emerald-600 hover:bg-emerald-700 text-white rounded text-xs font-medium"
                        >
                          <ShieldCheck className="w-3.5 h-3.5" />
                          Promover a V
                        </button>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <div className="space-y-3">
            {(roadmap.steps || []).map((st) => (
              <div
                key={st.step_number}
                className="bg-slate-900 border border-slate-800 rounded-xl p-4 flex items-center justify-between"
              >
                <div>
                  <span className="text-xs font-mono text-sky-400">Paso {st.step_number}</span>
                  <h4 className="font-semibold text-white text-sm">{st.title}</h4>
                  <p className="text-xs text-slate-400">{st.clause_ref}</p>
                </div>
                <span
                  className={`text-xs px-2.5 py-1 rounded font-semibold ${
                    st.completed
                      ? 'bg-emerald-500/15 text-emerald-400'
                      : 'bg-slate-800 text-slate-400'
                  }`}
                >
                  {st.completed ? 'Completado' : 'Pendiente'}
                </span>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
