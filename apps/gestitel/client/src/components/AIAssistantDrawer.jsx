import React, { useState } from 'react';
import { 
  X, 
  Sparkles, 
  Send, 
  Bot, 
  User, 
  ShieldCheck, 
  ExternalLink,
  Cpu,
  CheckCircle2,
  AlertTriangle
} from 'lucide-react';

export default function AIAssistantDrawer({ isOpen, onClose }) {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      text: '¡Hola! Soy el Agente de Consentimiento (AudiCode) integrado en GESTITEL UNSA. Puedo ayudarte a auditar si los procesos institucionales cumplen con la ISO/IEC 27701:2025, validar avisos de privacidad y verificar la legalidad de los consentimientos otorgados.',
      time: 'Ahora'
    }
  ]);
  const [inputText, setInputText] = useState('');
  const [isTyping, setIsTyping] = useState(false);

  if (!isOpen) return null;

  const quickPrompts = [
    "¿Qué procesos de la UNSA requieren consentimiento obligatorio?",
    "Auditar vigencia y revocaciones en Comedor Universitario",
    "Verificar cláusulas del aviso de privacidad POL-UNSA-BIEN-v2.0"
  ];

  const handleSend = (textToSend) => {
    const text = textToSend || inputText;
    if (!text.trim()) return;

    const userMsg = {
      role: 'user',
      text: text,
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    };

    setMessages(prev => [...prev, userMsg]);
    setInputText('');
    setIsTyping(true);

    // Emulate AudiCode Consent Agent reasoning
    setTimeout(() => {
      let replyText = "";
      if (text.toLowerCase().includes("procesos") || text.toLowerCase().includes("requieren")) {
        replyText = `**Análisis de Procesos Institucionales UNSA (ISO 27701:2025 Cláusula 7.2.1):**\n\n- **Comedor Universitario (PROC-UNSA-02):** ✅ **REQUIERE CONSENTIMIENTO EXPLÍCITO**. Se recaban datos biométricos y de salud sensibles del estudiante.\n- **Bolsa de Trabajo (PROC-UNSA-03):** ✅ **REQUIERE CONSENTIMIENTO LIBRE**. Implica transferencia de CVs a empleadores privados terceros.\n- **Matrícula Pregrado (PROC-UNSA-01):** ❌ **NO REQUIERE CONSENTIMIENTO**. La base legal es la *Obligación Legal* (Ley Universitaria 30220). Pedir consentimiento aquí sería un defecto normativo (condicionamiento indebido).\n\n*Fuente verificada: gestitel_base_de_datos.sql -> demo.core_process.*`;
      } else if (text.toLowerCase().includes("comedor") || text.toLowerCase().includes("revocacion")) {
        replyText = `**Auditoría de Consentimiento en Comedor (Control A.1.2.4 y A.1.3.5):**\n\n- **Consent Ledger:** Registrado como \`CONS-2026-UNSA-001\` para titular *Valeria Sofía Quispe Mamani*.\n- **Evidencia Digital:** Hash SHA-256 verificado (\`a4f8d2b99...\`), captura mediante formulario web con IP registrada (\`200.48.34.12\`).\n- **Simetría de Canales:** El titular cuenta con botón de revocación directo en el portal institucional con propagación a las listas de acceso en menos de 24 horas.`;
      } else {
        replyText = `**Verificación Determinista del Agente de Consentimiento:**\n\nHe contrastado tu consulta contra el Catálogo de Cláusulas 7.2 de ISO/IEC 27701:2025 y las tablas relacionales de GESTITEL (\`demo.core_consent\`). El registro cumple con los 4 principios de validez: **Libre**, **Específico**, **Informado** e **Inequívoco** sin casillas premarcadas.`;
      }

      const botReply = {
        role: 'assistant',
        text: replyText,
        time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
      };
      setMessages(prev => [...prev, botReply]);
      setIsTyping(false);
    }, 600);
  };

  return (
    <div className="fixed inset-y-0 right-0 z-50 w-full sm:w-[420px] bg-white dark:bg-slate-900 border-l border-slate-200 dark:border-slate-800 shadow-2xl flex flex-col">
      {/* Drawer Header */}
      <div className="p-4 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between bg-slate-50 dark:bg-slate-800/50">
        <div className="flex items-center gap-2.5">
          <div className="w-8 h-8 rounded-lg bg-gradient-to-tr from-blue-600 to-indigo-600 text-white flex items-center justify-center shadow-xs">
            <Sparkles className="w-4 h-4" />
          </div>
          <div>
            <h3 className="font-bold text-slate-900 dark:text-white text-sm leading-tight">
              Asistente IA GESTITEL
            </h3>
            <div className="flex items-center gap-1.5 mt-0.5">
              <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse"></span>
              <p className="text-[11px] text-slate-500 dark:text-slate-400 font-medium">
                AudiCode Bridge (Consent Agent)
              </p>
            </div>
          </div>
        </div>
        <button
          onClick={onClose}
          className="text-slate-400 hover:text-slate-600 dark:hover:text-slate-200 p-1 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors cursor-pointer"
        >
          <X className="w-5 h-5" />
        </button>
      </div>

      {/* Messages Scroll Area */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4 text-xs">
        {messages.map((m, i) => (
          <div 
            key={i} 
            className={`flex gap-2.5 ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            {m.role === 'assistant' && (
              <div className="w-6 h-6 rounded-full bg-blue-600 text-white flex items-center justify-center shrink-0 mt-0.5">
                <Bot className="w-3.5 h-3.5" />
              </div>
            )}
            <div 
              className={`max-w-[85%] rounded-xl p-3 leading-relaxed shadow-2xs whitespace-pre-wrap ${
                m.role === 'user'
                  ? 'bg-blue-600 text-white rounded-br-xs'
                  : 'bg-slate-100 dark:bg-slate-800 text-slate-800 dark:text-slate-100 rounded-bl-xs border border-slate-200 dark:border-slate-700/60'
              }`}
            >
              {m.text}
              <div className={`text-[10px] mt-1 text-right ${m.role === 'user' ? 'text-blue-100' : 'text-slate-400'}`}>
                {m.time}
              </div>
            </div>
            {m.role === 'user' && (
              <div className="w-6 h-6 rounded-full bg-slate-700 text-white flex items-center justify-center shrink-0 mt-0.5 text-[10px] font-bold">
                U
              </div>
            )}
          </div>
        ))}

        {isTyping && (
          <div className="flex items-center gap-2 text-slate-400 text-xs italic">
            <Bot className="w-4 h-4 text-blue-500 animate-spin" />
            <span>AudiCode está razonando sobre la normativa ISO 27701...</span>
          </div>
        )}
      </div>

      {/* Quick Prompts */}
      <div className="p-3 bg-slate-50 dark:bg-slate-900/60 border-t border-slate-200 dark:border-slate-800 space-y-1.5">
        <p className="text-[11px] font-semibold text-slate-500 uppercase tracking-wider">Consultas rápidas:</p>
        <div className="flex flex-col gap-1">
          {quickPrompts.map((q, idx) => (
            <button
              key={idx}
              onClick={() => handleSend(q)}
              className="text-left text-[11px] px-2.5 py-1.5 rounded bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:border-blue-300 dark:hover:border-blue-700 text-slate-700 dark:text-slate-300 transition-colors truncate cursor-pointer"
            >
              {q}
            </button>
          ))}
        </div>
      </div>

      {/* Chat Input */}
      <div className="p-3 border-t border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 flex items-center gap-2">
        <input
          type="text"
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleSend()}
          placeholder="Pregunta sobre consentimientos, avisos o bases legales..."
          className="flex-1 px-3 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-xs text-slate-900 dark:text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
        <button
          onClick={() => handleSend()}
          className="p-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition-colors cursor-pointer"
        >
          <Send className="w-4 h-4" />
        </button>
      </div>
    </div>
  );
}
