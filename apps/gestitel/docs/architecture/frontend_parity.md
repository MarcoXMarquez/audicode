# Análisis de Paridad Frontend — `GESTITEL` (`server/public/` vs `client/src/`)

> Documentación objetiva de la brecha entre la SPA compilada servida en producción y el prototipo React/Vite (`DECISIONES.md#D2`).

---

## 1. Inventario Comparativo Real

| Aspecto | Frontend Productivo (`server/public/`) | Prototipo Fuente (`client/src/`) |
| :--- | :--- | :--- |
| **Artefactos** | `index.html`, `assets/index-CGN-Qghz.js` (`1.7 MB`), `assets/index-B7ou5k7V.css` (`94 KB`), `assets/marked.min.js` (`39 KB`) | `App.jsx`, `main.jsx`, `components/{Sidebar,NewConsentModal,AIAssistantDrawer}.jsx`, `features/consents/ConsentsModule.jsx`, `mock/mockData.js`, `theme/index.css` |
| **Fuente de datos** | Consume en vivo las APIs FastAPI `/api/*` y `/business/*` del backend GESTITEL | Datos estáticos locales (`initialConsents` en `client/src/mock/mockData.js`); **0 llamadas HTTP a `/api/*`** |
| **Módulos funcionales** | Suite completa SGSI/PIMS (Consentimientos, Procesos, Documentos, Activos, ARCO-P, Auditorías, Incidentes, Riesgos, Metodología, Anexo A, Brechas, Capacitaciones, Catálogos, Dashboard, IA Chat) | Únicamente **Consentimientos** (`ConsentsModule.jsx`, `NewConsentModal.jsx`, `AIAssistantDrawer.jsx`); el resto de elementos del sidebar carece de vistas interactivas conectadas |
| **Exportación / Importación Excel** | Integrado contra endpoints `/api/*/template/`, `/export/` e `/import/` de `server/app/` | Manipulación en navegador vía `xlsx` sobre estado local React |
| **Servido en Docker Compose** | Servido directamente por `server/app/main.py` en `/` y `/static/assets/*` | Compilable con `npm run build` en `client/dist/` (ignorado por Git), **no** reemplaza a `server/public/` |

---

## 2. Criterios para Convergencia Futura

1. No sustituir `server/public/` por `client/dist/` hasta implementar y verificar con tests E2E los 15 dominios REST en `client/src/features/`.
2. Conectar las operaciones CRUD, exportación/importación Excel y chat IA a clientes HTTP reales sobre `/api/*` y `/business/*`.
3. Añadir tests de regresión Playwright contra `client/` equivalente a la matriz de endpoints cubierta en `server/test/test_api_contract.py`.
