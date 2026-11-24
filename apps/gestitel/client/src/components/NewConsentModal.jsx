import React, { useState } from 'react';
import { X, ShieldCheck, AlertCircle } from 'lucide-react';

export default function NewConsentModal({ isOpen, onClose, onSave }) {
  const [formData, setFormData] = useState({
    titularId: '',
    titularNombre: '',
    email: '',
    telefono: '',
    finalidad: '',
    categoriaFinalidad: 'Servicios Académicos',
    baseLegal: 'Consentimiento Explícito (ISO 27701 7.2.2)',
    versionAviso: 'POL-PRIV-UNSA-v2026',
    metodoCaptura: '1', // 1: Digital, 2: Físico
    observaciones: ''
  });

  if (!isOpen) return null;

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!formData.titularId.trim() || !formData.titularNombre.trim() || !formData.finalidad.trim()) {
      alert("Por favor complete los campos obligatorios (*)");
      return;
    }

    const newConsent = {
      id: `con-${Date.now()}`,
      consent_code: `CONS-2026-UNSA-${Math.floor(100 + Math.random() * 900)}`,
      data_subject_id: formData.titularId,
      data_subject_name: formData.titularNombre,
      email: formData.email || null,
      phone: formData.telefono || null,
      purpose: formData.finalidad,
      purpose_category: formData.categoriaFinalidad,
      legal_basis: formData.baseLegal,
      privacy_notice_version: formData.versionAviso,
      capture_method: formData.metodoCaptura,
      granted_at: new Date().toISOString(),
      expires_at: new Date(Date.now() + 365 * 24 * 60 * 60 * 1000).toISOString(),
      evidence_type: formData.metodoCaptura === '1' ? '1' : '2',
      evidence_hash: "sha256-" + Array.from(crypto.getRandomValues(new Uint8Array(20))).map(b => b.toString(16).padStart(2, '0')).join(''),
      ip_address: "190.119.82." + Math.floor(Math.random() * 250 + 1),
      observations: formData.observaciones || "Registrado mediante formulario web GESTITEL",
      status: "A"
    };

    onSave(newConsent);
    onClose();
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-xs">
      <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-2xl w-full max-w-xl shadow-2xl overflow-hidden flex flex-col max-h-[90vh]">
        {/* Header */}
        <div className="px-6 py-4 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between bg-slate-50/50 dark:bg-slate-800/30">
          <div className="flex items-center gap-2.5">
            <div className="w-8 h-8 rounded-lg bg-blue-50 dark:bg-blue-900/40 text-blue-600 dark:text-blue-400 flex items-center justify-center">
              <ShieldCheck className="w-4 h-4" />
            </div>
            <div>
              <h2 className="text-base font-bold text-slate-900 dark:text-white leading-tight">
                Registrar nuevo consentimiento
              </h2>
              <p className="text-xs text-slate-500 dark:text-slate-400">
                Alineado a ISO/IEC 27701:2025 Cláusula 7.2
              </p>
            </div>
          </div>
          <button
            onClick={onClose}
            className="text-slate-400 hover:text-slate-600 dark:hover:text-slate-200 p-1 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors cursor-pointer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Form Body */}
        <form onSubmit={handleSubmit} className="p-6 overflow-y-auto space-y-4 text-sm">
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Identificador del titular *
              </label>
              <input
                type="text"
                required
                value={formData.titularId}
                onChange={e => setFormData({ ...formData, titularId: e.target.value })}
                placeholder="Ej. DNI-72849102"
                className="w-full px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Nombre completo *
              </label>
              <input
                type="text"
                required
                value={formData.titularNombre}
                onChange={e => setFormData({ ...formData, titularNombre: e.target.value })}
                placeholder="Ej. Ana Lucía Mendoza"
                className="w-full px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Correo electrónico
              </label>
              <input
                type="email"
                value={formData.email}
                onChange={e => setFormData({ ...formData, email: e.target.value })}
                placeholder="correo@unsa.edu.pe"
                className="w-full px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Teléfono
              </label>
              <input
                type="text"
                value={formData.telefono}
                onChange={e => setFormData({ ...formData, telefono: e.target.value })}
                placeholder="+51 999 888 777"
                className="w-full px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
              Finalidad del tratamiento *
            </label>
            <textarea
              required
              rows={2}
              value={formData.finalidad}
              onChange={e => setFormData({ ...formData, finalidad: e.target.value })}
              placeholder="Describa la finalidad específica, explícita y legítima..."
              className="w-full px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Categoría de finalidad
              </label>
              <select
                value={formData.categoriaFinalidad}
                onChange={e => setFormData({ ...formData, categoriaFinalidad: e.target.value })}
                className="w-full px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500 cursor-pointer"
              >
                <option value="Servicios Académicos">Servicios Académicos</option>
                <option value="Bienestar Universitario">Bienestar Universitario</option>
                <option value="Bolsa de Trabajo y Empleabilidad">Bolsa de Trabajo y Empleabilidad</option>
                <option value="Investigación y Publicaciones">Investigación y Publicaciones</option>
                <option value="Salud y Seguridad">Salud y Seguridad</option>
              </select>
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Base legal de licitud
              </label>
              <input
                type="text"
                value={formData.baseLegal}
                onChange={e => setFormData({ ...formData, baseLegal: e.target.value })}
                className="w-full px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Versión del aviso de privacidad
              </label>
              <input
                type="text"
                value={formData.versionAviso}
                onChange={e => setFormData({ ...formData, versionAviso: e.target.value })}
                className="w-full px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Método de captura
              </label>
              <select
                value={formData.metodoCaptura}
                onChange={e => setFormData({ ...formData, metodoCaptura: e.target.value })}
                className="w-full px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500 cursor-pointer"
              >
                <option value="1">Formulario Web / Digital (1)</option>
                <option value="2">Documento Físico / Firma Manuscrita (2)</option>
              </select>
            </div>
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
              Observaciones
            </label>
            <input
              type="text"
              value={formData.observaciones}
              onChange={e => setFormData({ ...formData, observaciones: e.target.value })}
              placeholder="Comentarios adicionales o trazabilidad..."
              className="w-full px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-sm text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          {/* Footer Actions */}
          <div className="pt-3 border-t border-slate-200 dark:border-slate-800 flex items-center justify-end gap-3">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 border border-slate-200 dark:border-slate-700 rounded-lg text-sm font-medium text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors cursor-pointer"
            >
              Cancelar
            </button>
            <button
              type="submit"
              className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg text-sm font-semibold shadow-sm transition-colors cursor-pointer"
            >
              Registrar consentimiento
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
