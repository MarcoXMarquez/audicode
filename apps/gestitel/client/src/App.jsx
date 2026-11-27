import React, { useState } from 'react';
import Sidebar from './components/Sidebar';
import ConsentsModule from './features/consents/ConsentsModule';
import PimsTemplatesModule from './features/templates/PimsTemplatesModule';
import NewConsentModal from './components/NewConsentModal';
import AIAssistantDrawer from './components/AIAssistantDrawer';
import { initialConsents } from './mock/mockData';
import { Sparkles } from 'lucide-react';

export default function App() {
  const [activeModule, setActiveModule] = useState(() => {
    try {
      const params = new URLSearchParams(window.location.search);
      return params.get('tab') || 'consents';
    } catch (e) {
      return 'consents';
    }
  });
  const [consents, setConsents] = useState(initialConsents);
  const [isNewModalOpen, setIsNewModalOpen] = useState(false);
  const [isAssistantOpen, setIsAssistantOpen] = useState(false);

  // Handle new consent creation
  const handleSaveNewConsent = (newConsent) => {
    setConsents(prev => [newConsent, ...prev]);
  };

  // Handle revocation
  const handleRevokeConsent = (id) => {
    const reason = prompt("Ingrese el motivo de revocación del titular (ej. Solicitud ARCO-P de revocación):");
    if (!reason) return;

    setConsents(prev => prev.map(c => {
      if (c.id === id) {
        return {
          ...c,
          status: 'R',
          revoked_at: new Date().toISOString(),
          revoked_reason: reason
        };
      }
      return c;
    }));
  };

  // Handle Excel import
  const handleImportExcel = (newRecords) => {
    setConsents(prev => [...newRecords, ...prev]);
  };

  // Handle detail modal view
  const handleOpenDetailModal = (item) => {
    alert(
      `DETALLE DE CONSENTIMIENTO\n\n` +
      `Código: ${item.consent_code}\n` +
      `Titular: ${item.data_subject_name} (${item.data_subject_id})\n` +
      `Correo: ${item.email || 'N/A'}\n` +
      `Finalidad: ${item.purpose}\n` +
      `Base Legal: ${item.legal_basis}\n` +
      `Aviso de Privacidad: ${item.privacy_notice_version}\n` +
      `Evidencia Hash: ${item.evidence_hash || 'N/A'}\n` +
      `Estado: ${item.status === 'A' ? 'Otorgado' : (item.status === 'R' ? 'Revocado' : 'Expirado')}`
    );
  };

  return (
    <div className="flex h-screen bg-slate-50 dark:bg-slate-950 font-sans text-slate-800 dark:text-slate-100 antialiased overflow-hidden">
      {/* Sidebar Navigation */}
      <Sidebar 
        activeModule={activeModule} 
        onSelectModule={(mod) => setActiveModule(mod)} 
      />

      {/* Main View Area */}
      <main className="flex-1 flex flex-col min-w-0 overflow-hidden relative">
        {activeModule === 'pims-templates' ? (
          <PimsTemplatesModule />
        ) : (
          <ConsentsModule 
            consents={consents}
            onOpenNewModal={() => setIsNewModalOpen(true)}
            onRevokeConsent={handleRevokeConsent}
            onImportExcel={handleImportExcel}
            onOpenDetailModal={handleOpenDetailModal}
          />
        )}

        {/* Floating Button "Abrir asistente IA" */}
        <button
          onClick={() => setIsAssistantOpen(true)}
          className="fixed bottom-6 right-6 z-40 flex items-center gap-2 px-4 py-2.5 bg-blue-600 hover:bg-blue-700 text-white rounded-full font-semibold shadow-lg shadow-blue-500/25 transition-all hover:scale-105 cursor-pointer text-sm"
        >
          <Sparkles className="w-4 h-4" />
          <span>Abrir asistente IA</span>
        </button>

        {/* Modals & Drawers */}
        <NewConsentModal
          isOpen={isNewModalOpen}
          onClose={() => setIsNewModalOpen(false)}
          onSave={handleSaveNewConsent}
        />

        <AIAssistantDrawer
          isOpen={isAssistantOpen}
          onClose={() => setIsAssistantOpen(false)}
        />
      </main>
    </div>
  );
}
