import React, { useState, useMemo } from 'react';
import { 
  Plus, 
  Search, 
  FileDown, 
  Upload, 
  Download, 
  CheckCircle2, 
  XCircle, 
  Clock, 
  ShieldCheck, 
  FileText,
  AlertCircle,
  ExternalLink,
  ChevronLeft,
  ChevronRight,
  Filter
} from 'lucide-react';
import * as XLSX from 'xlsx';

export default function ConsentsModule({ 
  consents = [], 
  onOpenNewModal, 
  onRevokeConsent, 
  onImportExcel,
  onOpenDetailModal
}) {
  const [searchTerm, setSearchTerm] = useState(() => {
    try {
      const params = new URLSearchParams(window.location.search);
      return params.get('id') || params.get('search') || '';
    } catch (e) {
      return '';
    }
  });
  const [statusFilter, setStatusFilter] = useState('ALL');
  const [pageSize, setPageSize] = useState(20);
  const [currentPage, setCurrentPage] = useState(1);

  // Compute stats
  const stats = useMemo(() => {
    const total = consents.length;
    const granted = consents.filter(c => c.status === 'A').length;
    const revoked = consents.filter(c => c.status === 'R').length;
    const expired = consents.filter(c => c.status === 'E').length;
    return { total, granted, revoked, expired };
  }, [consents]);

  // Filtered consents
  const filteredConsents = useMemo(() => {
    return consents.filter((item) => {
      // Status filter
      if (statusFilter !== 'ALL' && item.status !== statusFilter) {
        return false;
      }
      // Search term
      if (!searchTerm.trim()) return true;
      const term = searchTerm.toLowerCase();
      return (
        item.data_subject_name?.toLowerCase().includes(term) ||
        item.data_subject_id?.toLowerCase().includes(term) ||
        item.email?.toLowerCase().includes(term) ||
        item.purpose?.toLowerCase().includes(term) ||
        item.consent_code?.toLowerCase().includes(term)
      );
    });
  }, [consents, statusFilter, searchTerm]);

  // Pagination
  const paginatedConsents = useMemo(() => {
    const start = (currentPage - 1) * pageSize;
    return filteredConsents.slice(start, start + pageSize);
  }, [filteredConsents, currentPage, pageSize]);

  const totalPages = Math.max(1, Math.ceil(filteredConsents.length / pageSize));

  // Handler for Plantilla Excel download
  const handleDownloadTemplate = () => {
    const templateData = [
      {
        "Identificador Titular": "DNI-70809010",
        "Nombre Completo": "Ejemplo Estudiante UNSA",
        "Email": "estudiante@unsa.edu.pe",
        "Teléfono": "+51 958 000 111",
        "Finalidad": "Acceso y uso de servicios de biblioteca digital UNSA 2026",
        "Categoría Finalidad": "Servicios Académicos",
        "Base Legal": "Consentimiento Explícito (ISO 27701 7.2.2)",
        "Versión Aviso Privacidad": "AVISO-BIBLIO-v2.0",
        "Método Captura (1=Web, 2=Físico)": "1",
        "Estado (A=Otorgado, R=Revocado, E=Expirado)": "A",
        "Observaciones": "Registro importado mediante plantilla masiva GESTITEL"
      }
    ];

    const worksheet = XLSX.utils.json_to_sheet(templateData);
    const workbook = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(workbook, worksheet, "Plantilla_Consentimientos");
    XLSX.writeFile(workbook, "consents_template.xlsx");
  };

  // Handler for Export Excel
  const handleExportExcel = () => {
    const exportData = filteredConsents.map(c => ({
      "Código": c.consent_code,
      "Identificador Titular": c.data_subject_id,
      "Nombre Completo": c.data_subject_name,
      "Email": c.email || '',
      "Teléfono": c.phone || '',
      "Finalidad": c.purpose,
      "Categoría Finalidad": c.purpose_category || '',
      "Base Legal": c.legal_basis || '',
      "Versión Aviso": c.privacy_notice_version || '',
      "Método Captura": c.capture_method === '1' ? 'Digital' : 'Físico',
      "Fecha Otorgado": c.granted_at ? new Date(c.granted_at).toLocaleDateString() : '',
      "Estado": c.status === 'A' ? 'Otorgado' : (c.status === 'R' ? 'Revocado' : 'Expirado'),
      "Hash Evidencia": c.evidence_hash || '',
      "Observaciones": c.observations || ''
    }));

    const worksheet = XLSX.utils.json_to_sheet(exportData);
    const workbook = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(workbook, worksheet, "Consentimientos_UNSA");
    XLSX.writeFile(workbook, "consents_unsa_export.xlsx");
  };

  // Hidden file input for Excel Import
  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (evt) => {
      try {
        const bstr = evt.target.result;
        const wb = XLSX.read(bstr, { type: 'binary' });
        const wsName = wb.SheetNames[0];
        const ws = wb.Sheets[wsName];
        const rawData = XLSX.utils.sheet_to_json(ws);
        
        // Map raw data to consent objects
        const imported = rawData.map((row, idx) => ({
          id: `imp-${Date.now()}-${idx}`,
          consent_code: `CONS-IMP-${Date.now().toString().slice(-4)}-${idx + 1}`,
          data_subject_id: row["Identificador Titular"] || row["Titular ID"] || `DNI-${idx}`,
          data_subject_name: row["Nombre Completo"] || row["Titular"] || "Usuario Importado",
          email: row["Email"] || row["Correo"] || null,
          phone: row["Teléfono"] || null,
          purpose: row["Finalidad"] || "Finalidad institucional",
          purpose_category: row["Categoría Finalidad"] || "General",
          legal_basis: row["Base Legal"] || "Consentimiento Explícito",
          privacy_notice_version: row["Versión Aviso Privacidad"] || row["Versión Aviso"] || "v1.0",
          capture_method: String(row["Método Captura (1=Web, 2=Físico)"] || row["Método Captura"] || "1"),
          granted_at: new Date().toISOString(),
          status: (row["Estado (A=Otorgado, R=Revocado, E=Expirado)"] || row["Estado"] || "A").toUpperCase(),
          observations: row["Observaciones"] || "Importado vía Excel",
          evidence_hash: "sha256-import-hash-" + Math.random().toString(36).substring(2, 10)
        }));

        if (onImportExcel) {
          onImportExcel(imported);
        }
        alert(`¡Se importaron ${imported.length} consentimientos exitosamente!`);
      } catch (err) {
        alert("Error al leer el archivo Excel: " + err.message);
      }
    };
    reader.readAsBinaryString(file);
    e.target.value = '';
  };

  return (
    <div className="flex-1 flex flex-col min-w-0 bg-slate-50 dark:bg-slate-950 overflow-y-auto">
      {/* Top Banner Bar */}
      <header className="h-14 border-b border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 px-8 flex items-center justify-between sticky top-0 z-10 shadow-xs">
        <div className="flex items-center gap-2 text-xs font-medium text-slate-500 dark:text-slate-400">
          <span className="text-slate-400">Módulo Activo</span>
          <span>/</span>
          <span className="text-slate-800 dark:text-slate-200 font-semibold">Consentimientos</span>
        </div>
        <div className="flex items-center gap-2 text-xs font-semibold px-2.5 py-1 rounded-full bg-emerald-50 dark:bg-emerald-950/40 text-emerald-700 dark:text-emerald-400 border border-emerald-200 dark:border-emerald-800/40">
          <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
          Servicio Activo
        </div>
      </header>

      {/* Main Content Area */}
      <div className="p-8 max-w-7xl mx-auto w-full space-y-6">
        
        {/* Module Title & Action */}
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div>
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white tracking-tight">
              Consentimientos de titulares
            </h1>
            <p className="text-sm text-slate-500 dark:text-slate-400 mt-1">
              Captura, evidencia y trazabilidad de consentimientos para protección de datos personales (ISO/IEC 27701:2025)
            </p>
          </div>
          <button
            onClick={onOpenNewModal}
            className="flex items-center justify-center gap-2 px-4 py-2.5 bg-blue-600 hover:bg-blue-700 text-white rounded-lg text-sm font-semibold shadow-sm transition-colors shrink-0 cursor-pointer"
          >
            <Plus className="w-4 h-4" />
            <span>Nuevo consentimiento</span>
          </button>
        </div>

        {/* 4 Metrics Cards */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {/* Total */}
          <div className="bg-white dark:bg-slate-900 p-5 rounded-xl border border-slate-200 dark:border-slate-800 shadow-xs flex items-center justify-between">
            <div>
              <p className="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                Total
              </p>
              <p className="text-2xl font-bold text-slate-900 dark:text-white mt-1 tabular-nums">
                {stats.total}
              </p>
            </div>
            <div className="w-10 h-10 rounded-lg bg-blue-50 dark:bg-blue-900/30 flex items-center justify-center text-blue-600 dark:text-blue-400">
              <ShieldCheck className="w-5 h-5" />
            </div>
          </div>

          {/* Otorgados */}
          <div className="bg-white dark:bg-slate-900 p-5 rounded-xl border border-slate-200 dark:border-slate-800 shadow-xs flex items-center justify-between">
            <div>
              <p className="text-xs font-semibold uppercase tracking-wider text-emerald-600 dark:text-emerald-400">
                Otorgados
              </p>
              <p className="text-2xl font-bold text-slate-900 dark:text-white mt-1 tabular-nums">
                {stats.granted}
              </p>
            </div>
            <div className="w-10 h-10 rounded-lg bg-emerald-50 dark:bg-emerald-900/30 flex items-center justify-center text-emerald-600 dark:text-emerald-400">
              <CheckCircle2 className="w-5 h-5" />
            </div>
          </div>

          {/* Revocados */}
          <div className="bg-white dark:bg-slate-900 p-5 rounded-xl border border-slate-200 dark:border-slate-800 shadow-xs flex items-center justify-between">
            <div>
              <p className="text-xs font-semibold uppercase tracking-wider text-red-600 dark:text-red-400">
                Revocados
              </p>
              <p className="text-2xl font-bold text-slate-900 dark:text-white mt-1 tabular-nums">
                {stats.revoked}
              </p>
            </div>
            <div className="w-10 h-10 rounded-lg bg-red-50 dark:bg-red-900/30 flex items-center justify-center text-red-600 dark:text-red-400">
              <XCircle className="w-5 h-5" />
            </div>
          </div>

          {/* Expirados */}
          <div className="bg-white dark:bg-slate-900 p-5 rounded-xl border border-slate-200 dark:border-slate-800 shadow-xs flex items-center justify-between">
            <div>
              <p className="text-xs font-semibold uppercase tracking-wider text-amber-600 dark:text-amber-400">
                Expirados
              </p>
              <p className="text-2xl font-bold text-slate-900 dark:text-white mt-1 tabular-nums">
                {stats.expired}
              </p>
            </div>
            <div className="w-10 h-10 rounded-lg bg-amber-50 dark:bg-amber-900/30 flex items-center justify-center text-amber-600 dark:text-amber-400">
              <Clock className="w-5 h-5" />
            </div>
          </div>
        </div>

        {/* Filters and Actions Bar */}
        <div className="bg-white dark:bg-slate-900 p-4 rounded-xl border border-slate-200 dark:border-slate-800 shadow-xs flex flex-col md:flex-row items-stretch md:items-center justify-between gap-3">
          {/* Search Input */}
          <div className="relative flex-1">
            <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              placeholder="Buscar por titular, ID, correo o finalidad..."
              className="w-full pl-9 pr-4 py-2 bg-slate-50 dark:bg-slate-800/60 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-800 dark:text-slate-100 placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          {/* Controls Right */}
          <div className="flex flex-wrap items-center gap-2">
            {/* Status Dropdown */}
            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
              className="px-3 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm font-medium text-slate-700 dark:text-slate-200 focus:outline-none focus:ring-2 focus:ring-blue-500 cursor-pointer"
            >
              <option value="ALL">Todos los estados</option>
              <option value="A">Otorgado</option>
              <option value="R">Revocado</option>
              <option value="E">Expirado</option>
            </select>

            {/* Hidden file input */}
            <input
              type="file"
              id="excel-import-input"
              accept=".xlsx,.xls"
              className="hidden"
              onChange={handleFileChange}
            />

            {/* Import Excel */}
            <label
              htmlFor="excel-import-input"
              className="flex items-center gap-1.5 px-3 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm font-medium text-slate-700 dark:text-slate-200 hover:bg-slate-50 dark:hover:bg-slate-700 transition-colors shadow-xs cursor-pointer"
            >
              <Upload className="w-4 h-4 text-slate-500" />
              <span>Importar Excel</span>
            </label>

            {/* Plantilla Excel */}
            <button
              onClick={handleDownloadTemplate}
              className="flex items-center gap-1.5 px-3 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm font-medium text-slate-700 dark:text-slate-200 hover:bg-slate-50 dark:hover:bg-slate-700 transition-colors shadow-xs cursor-pointer"
            >
              <FileDown className="w-4 h-4 text-slate-500" />
              <span>Plantilla</span>
            </button>

            {/* Exportar Excel */}
            <button
              onClick={handleExportExcel}
              className="flex items-center gap-1.5 px-3 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm font-medium text-slate-700 dark:text-slate-200 hover:bg-slate-50 dark:hover:bg-slate-700 transition-colors shadow-xs cursor-pointer"
            >
              <Download className="w-4 h-4 text-slate-500" />
              <span>Exportar Excel</span>
            </button>
          </div>
        </div>

        {/* Consents Table */}
        <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl overflow-hidden shadow-xs">
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse text-sm">
              <thead>
                <tr className="bg-slate-50/80 dark:bg-slate-800/40 border-b border-slate-200 dark:border-slate-800 text-xs font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider">
                  <th className="px-6 py-3.5">Titular</th>
                  <th className="px-6 py-3.5">Finalidad</th>
                  <th className="px-6 py-3.5">Captura</th>
                  <th className="px-6 py-3.5">Aviso</th>
                  <th className="px-6 py-3.5">Otorgado</th>
                  <th className="px-6 py-3.5">Estado</th>
                  <th className="px-6 py-3.5 text-right">Acciones</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                {paginatedConsents.length === 0 ? (
                  <tr>
                    <td colSpan={7} className="px-6 py-12 text-center text-slate-500 dark:text-slate-400">
                      <AlertCircle className="w-8 h-8 text-slate-400 mx-auto mb-2" />
                      No se encontraron consentimientos que coincidan con los filtros.
                    </td>
                  </tr>
                ) : (
                  paginatedConsents.map((item) => (
                    <tr 
                      key={item.id} 
                      className="hover:bg-slate-50/60 dark:hover:bg-slate-800/30 transition-colors"
                    >
                      {/* Titular */}
                      <td className="px-6 py-4">
                        <div className="font-semibold text-slate-900 dark:text-white leading-tight">
                          {item.data_subject_name}
                        </div>
                        <div className="text-xs text-slate-500 dark:text-slate-400 font-mono mt-0.5">
                          {item.data_subject_id}
                        </div>
                        {item.email && (
                          <div className="text-xs text-slate-400 dark:text-slate-500 mt-0.5 truncate max-w-[200px]">
                            {item.email}
                          </div>
                        )}
                      </td>

                      {/* Finalidad */}
                      <td className="px-6 py-4 max-w-xs">
                        {item.purpose_category && (
                          <span className="inline-block px-2 py-0.5 rounded text-[10px] font-semibold bg-blue-50 dark:bg-blue-950/40 text-blue-700 dark:text-blue-400 border border-blue-200 dark:border-blue-900/50 mb-1">
                            {item.purpose_category}
                          </span>
                        )}
                        <p className="text-xs text-slate-600 dark:text-slate-300 line-clamp-2" title={item.purpose}>
                          {item.purpose}
                        </p>
                      </td>

                      {/* Captura */}
                      <td className="px-6 py-4">
                        <div className="text-xs font-medium text-slate-800 dark:text-slate-200">
                          {item.capture_method === '1' ? 'Formulario Digital' : 'Documento Físico'}
                        </div>
                        {item.evidence_hash && (
                          <div className="text-[11px] font-mono text-slate-400 truncate max-w-[130px]" title={item.evidence_hash}>
                            {item.evidence_hash.slice(0, 12)}...
                          </div>
                        )}
                        {item.ip_address && (
                          <div className="text-[10px] text-slate-400">
                            IP: {item.ip_address}
                          </div>
                        )}
                      </td>

                      {/* Aviso */}
                      <td className="px-6 py-4">
                        <span className="inline-block px-2 py-1 rounded-md text-xs font-mono bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300">
                          {item.privacy_notice_version || 'v1.0'}
                        </span>
                      </td>

                      {/* Otorgado */}
                      <td className="px-6 py-4 text-xs text-slate-600 dark:text-slate-400 tabular-nums">
                        {item.granted_at ? new Date(item.granted_at).toLocaleDateString('es-PE', {
                          year: 'numeric',
                          month: 'short',
                          day: 'numeric'
                        }) : '-'}
                      </td>

                      {/* Estado */}
                      <td className="px-6 py-4">
                        {item.status === 'A' && (
                          <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-semibold bg-emerald-50 dark:bg-emerald-950/40 text-emerald-700 dark:text-emerald-400 border border-emerald-200 dark:border-emerald-800/40">
                            <span className="w-1.5 h-1.5 rounded-full bg-emerald-500"></span>
                            Otorgado
                          </span>
                        )}
                        {item.status === 'R' && (
                          <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-semibold bg-red-50 dark:bg-red-950/40 text-red-700 dark:text-red-400 border border-red-200 dark:border-red-800/40">
                            <span className="w-1.5 h-1.5 rounded-full bg-red-500"></span>
                            Revocado
                          </span>
                        )}
                        {item.status === 'E' && (
                          <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-semibold bg-amber-50 dark:bg-amber-950/40 text-amber-700 dark:text-amber-400 border border-amber-200 dark:border-amber-800/40">
                            <span className="w-1.5 h-1.5 rounded-full bg-amber-500"></span>
                            Expirado
                          </span>
                        )}
                      </td>

                      {/* Acciones */}
                      <td className="px-6 py-4 text-right">
                        <div className="flex items-center justify-end gap-1.5">
                          {/* 1. Botón Copiloto IA */}
                          <a
                            href={`${window.location.protocol}//${window.location.hostname}:7000/?chat=${encodeURIComponent(`Auditoría Forense PIMS: Evalúa la validez del consentimiento ${item.consent_code} del titular ${item.data_subject_name} (DNI: ${item.data_subject_id}). Proceso: ${item.purpose_category || 'PROC-UNSA-01'} con instrumento ${item.privacy_notice_version || 'AVISO-MATRICULA-v1.0'}. Emite dictamen técnico integral de conformidad con Ley N.° 29733 (Art. 12, 13, 18) e ISO/IEC 27701:2025 Cláusula 7.2.2, indicando score de cumplimiento, infracciones activas y medidas de remediación.`)}&consent=${item.consent_code}`}
                            target="audicode_workbench_window"
                            rel="noopener noreferrer"
                            className="inline-flex items-center gap-1.5 text-xs font-semibold text-sky-600 dark:text-sky-400 bg-sky-50 dark:bg-sky-950/40 border border-sky-200 dark:border-sky-800/60 px-2.5 py-1 rounded-md hover:bg-sky-100 dark:hover:bg-sky-900/50 transition-all cursor-pointer"
                            title="Solicitar dictamen forense detallado al Copiloto PIMS en AudiCode"
                          >
                            <ShieldCheck className="w-3.5 h-3.5" />
                            <span>Copiloto IA</span>
                          </a>

                          {/* 2. Botón Workbench */}
                          <a
                            href={`${window.location.protocol}//${window.location.hostname}:7000/consents?id=${item.consent_code}&search=${item.consent_code}`}
                            target="audicode_workbench_window"
                            rel="noopener noreferrer"
                            className="inline-flex items-center gap-1 text-xs font-medium text-slate-600 dark:text-slate-300 bg-slate-100 dark:bg-slate-800/60 border border-slate-200 dark:border-slate-700/60 px-2 py-1 rounded-md hover:bg-slate-200 dark:hover:bg-slate-700 transition-all cursor-pointer"
                            title="Abrir expediente y matriz en AudiCode Workbench"
                          >
                            <ExternalLink className="w-3 h-3" />
                            <span>Workbench</span>
                          </a>
                          {item.status === 'A' && (
                            <button
                              onClick={() => onRevokeConsent && onRevokeConsent(item.id)}
                              className="text-xs text-red-600 hover:text-red-700 px-2 py-1 rounded hover:bg-red-50 dark:hover:bg-red-950/30 transition-colors cursor-pointer"
                              title="Revocar consentimiento"
                            >
                              Revocar
                            </button>
                          )}
                          <button
                            onClick={() => onOpenDetailModal && onOpenDetailModal(item)}
                            className="text-xs text-blue-600 hover:text-blue-700 px-2 py-1 rounded hover:bg-blue-50 dark:hover:bg-blue-950/30 transition-colors cursor-pointer"
                          >
                            Detalle
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))
                )}
              </tbody>
            </table>
          </div>

          {/* Table Footer */}
          <div className="p-4 border-t border-slate-200 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-900/50 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs text-slate-500 dark:text-slate-400">
            <div>
              Mostrando {filteredConsents.length === 0 ? 0 : (currentPage - 1) * pageSize + 1}–{Math.min(currentPage * pageSize, filteredConsents.length)} de {filteredConsents.length} consentimientos
              <span className="mx-2">·</span>
              <span className="text-slate-400 font-medium">Trazabilidad completa para auditoría</span>
            </div>

            <div className="flex items-center gap-4">
              <div className="flex items-center gap-2">
                <span>Por página</span>
                <select
                  value={pageSize}
                  onChange={(e) => {
                    setPageSize(Number(e.target.value));
                    setCurrentPage(1);
                  }}
                  className="px-2 py-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded text-xs"
                >
                  <option value={10}>10</option>
                  <option value={20}>20</option>
                  <option value={50}>50</option>
                  <option value={100}>100</option>
                </select>
              </div>

              <div className="flex items-center gap-1">
                <button
                  disabled={currentPage <= 1}
                  onClick={() => setCurrentPage(p => Math.max(1, p - 1))}
                  className="p-1.5 rounded border border-slate-200 dark:border-slate-700 hover:bg-white dark:hover:bg-slate-800 disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer"
                >
                  <ChevronLeft className="w-4 h-4" />
                </button>
                <span className="px-2 font-medium">
                  Página {currentPage} de {totalPages}
                </span>
                <button
                  disabled={currentPage >= totalPages}
                  onClick={() => setCurrentPage(p => Math.min(totalPages, p + 1))}
                  className="p-1.5 rounded border border-slate-200 dark:border-slate-700 hover:bg-white dark:hover:bg-slate-800 disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer"
                >
                  <ChevronRight className="w-4 h-4" />
                </button>
              </div>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
}
