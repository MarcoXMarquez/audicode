import React from 'react';
import { 
  Home, 
  FileText, 
  GitBranch, 
  Target, 
  Sliders, 
  Boxes, 
  ShieldAlert, 
  FileCheck2, 
  Users, 
  ClipboardList, 
  AlertTriangle, 
  GraduationCap,
  ChevronRight,
  ShieldCheck,
  ExternalLink
} from 'lucide-react';

export default function Sidebar({ activeModule = 'consents', onSelectModule }) {
  const menuItems = [
    { id: 'home', label: 'Inicio', icon: Home, path: '/' },
  ];

  const modules = [
    { id: 'documents', label: 'Gestión Documental', icon: FileText, path: '/documents' },
    { id: 'pims-templates', label: 'Plantillas PIMS 27701', icon: FileText, path: '/pims-templates', badge: '39' },
    { id: 'processes', label: 'Procesos', icon: GitBranch, path: '/processes' },
    { id: 'gap-requirements', label: 'Análisis de brecha', icon: Target, path: '/gap-requirements' },
    { id: 'methodology', label: 'Metodología', icon: Sliders, path: '/methodology' },
    { id: 'assets', label: 'Inventario de activos', icon: Boxes, path: '/assets' },
    { id: 'risks', label: 'Riesgos', icon: ShieldAlert, path: '/risks' },
    { id: 'consents', label: 'Consentimientos', icon: FileCheck2, path: '/consents', badge: 'Activo' },
    { id: 'arcop-requests', label: 'Solicitudes ARCO-P', icon: Users, path: '/arcop-requests' },
    { id: 'audits', label: 'Auditorías', icon: ClipboardList, path: '/audits' },
    { id: 'incidents', label: 'Incidentes', icon: AlertTriangle, path: '/incidents' },
    { id: 'trainings', label: 'Capacitaciones', icon: GraduationCap, path: '/trainings' },
  ];

  return (
    <aside className="w-64 bg-[#0B1527] border-r border-slate-800 flex flex-col justify-between shrink-0 h-screen sticky top-0 text-slate-300">
      <div className="flex flex-col overflow-y-auto">
        {/* Header / Brand */}
        <div className="p-4 flex items-center gap-3 border-b border-slate-800/80">
          <div className="w-9 h-9 rounded-lg bg-red-700 flex items-center justify-center font-bold text-white text-lg shadow-md shadow-red-900/30">
            U
          </div>
          <div>
            <h1 className="font-bold text-white text-base leading-tight tracking-tight">UNSA</h1>
            <p className="text-xs text-slate-400 font-medium">Gestión Integrada</p>
          </div>
        </div>

        {/* Inicio */}
        <div className="p-3">
          <button
            onClick={() => onSelectModule && onSelectModule('home')}
            className={`w-full flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
              activeModule === 'home'
                ? 'bg-blue-600 text-white shadow-sm'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/50'
            }`}
          >
            <Home className="w-4 h-4 shrink-0" />
            <span>Inicio</span>
          </button>
        </div>

        {/* Módulos */}
        <div className="px-3 pb-4">
          <div className="px-3 py-2 text-[11px] font-semibold tracking-wider text-slate-500 uppercase">
            Módulos
          </div>
          <nav className="space-y-1">
            {modules.map((m) => {
              const Icon = m.icon;
              const isActive = activeModule === m.id;
              return (
                <button
                  key={m.id}
                  onClick={() => onSelectModule && onSelectModule(m.id)}
                  className={`w-full flex items-center justify-between px-3 py-2 rounded-lg text-sm font-medium transition-all ${
                    isActive
                      ? 'bg-blue-600/90 text-white shadow-sm font-semibold'
                      : 'text-slate-400 hover:text-slate-100 hover:bg-slate-800/60'
                  }`}
                >
                  <div className="flex items-center gap-3 truncate">
                    <Icon className={`w-4 h-4 shrink-0 ${isActive ? 'text-white' : 'text-slate-400'}`} />
                    <span className="truncate">{m.label}</span>
                  </div>
                  {isActive && (
                    <span className="w-1.5 h-1.5 rounded-full bg-blue-300 ml-2"></span>
                  )}
                </button>
              );
            })}
          </nav>

          <div className="pt-3 border-t border-slate-800/80 mt-3">
            <div className="px-3 py-1 text-[11px] font-semibold tracking-wider text-slate-500 uppercase">
              Auditoría Externa
            </div>
            <a
              href={`${window.location.protocol}//${window.location.hostname}:7000`}
              target="audicode_workbench_window"
              rel="noopener noreferrer"
              className="w-full flex items-center justify-between px-3 py-2 rounded-lg text-sm font-medium text-sky-400 hover:text-sky-200 hover:bg-sky-950/40 border border-sky-800/40 transition-all mt-1"
              title="Abrir AudiCode Workbench (:7000) en pantalla completa"
            >
              <div className="flex items-center gap-3 truncate">
                <ShieldCheck className="w-4 h-4 shrink-0 text-sky-400" />
                <span className="truncate">AudiCode Workbench</span>
              </div>
              <ExternalLink className="w-3.5 h-3.5 shrink-0" />
            </a>
          </div>
        </div>
      </div>

      {/* User Footer Profile */}
      <div className="p-3 border-t border-slate-800/80 bg-slate-950/40">
        <div className="flex items-center gap-3 px-2 py-1.5 rounded-lg">
          <div className="w-8 h-8 rounded-full bg-slate-800 border border-slate-700 flex items-center justify-center font-bold text-slate-200 text-sm">
            g
          </div>
          <div className="flex-1 min-w-0">
            <p className="text-sm font-semibold text-white truncate leading-tight">grupob7</p>
            <p className="text-xs text-slate-400 truncate">grupob7@unsa.edu.com</p>
          </div>
        </div>
      </div>
    </aside>
  );
}
