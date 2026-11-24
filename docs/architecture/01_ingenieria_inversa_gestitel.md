# INFORME TÉCNICO DE INGENIERÍA INVERSA: ARQUITECTURA FRONTEND Y SISTEMAS DE GESTITEL (UNSA)

**Documento:** Entregable 1 - Fase 1: Auditoría de Sistemas y Arquitectura de Software  
**Sistema Auditado:** GESTITEL (Gestión de Seguridad de la Información, Riesgos y Protección de Datos)  
**Institución:** Universidad Nacional de San Agustín de Arequipa (UNSA)  
**URL Oficial de Producción / Staging:** `https://unsa.27k.pe/`  
**Artefacto Analizado:** Bundle JavaScript del Cliente (`/static/assets/index-CGN-Qghz.js`, 1.72 MB / 98,216 líneas desminificadas) y Hoja de Estilos (`/static/assets/index-B7ou5k7V.css`)  
**Fecha de Ejecución:** Octubre 2026  
**Clasificación:** Auditoría de Código y Arquitectura de Software  

---

## 1. Ficha Técnica y Metodología de Desofuscación

### 1.1. Metodología de Adquisición y Análisis Estático
La auditoría de frontend se realizó extrayendo directamente el asset principal generado por el pipeline de construcción (Vite/Rollup) desplegado en el servidor Nginx (`nginx/1.24.0 (Ubuntu)` en `https://unsa.27k.pe/`). El bundle original presentaba minificación estándar con mangling de identificadores, inlining de dependencias y empaquetado unificado de librerías vendor y código de negocio en un solo archivo de 1,775,183 bytes (1.72 MB).

```
+---------------------------------------------------------------------------------------------------+
| FLUJO DE INGENIERÍA INVERSA ESTÁTICA Y EXTRACCIÓN ARQUITECTURAL                                   |
|                                                                                                   |
|  [ Servidor Nginx unsa.27k.pe ]                                                                   |
|          |                                                                                        |
|          v  (Descarga HTTP/2 GET /static/assets/index-CGN-Qghz.js)                                |
|  [ index.min.js (1.72 MB) ]                                                                       |
|          |                                                                                        |
|          v  (Prettier AST Formatter / Pretty-Printing)                                            |
|  [ index.formatted.js (98,216 líneas, 3.34 MB) ]                                                  |
|          |                                                                                        |
|          +---> Identificación de Frameworks y Runtimes (React 18, React Router v6, Axios)        |
|          +---> Árbol de Enrutamiento y Módulos de Negocio ($m, USe, qSe)                          |
|          +---> Aislamiento Multi-Tenant y Seguridad de Sesión (oM, Oa, Vx, Pe)                    |
|          +---> Análisis Exhaustivo de Consentimientos (/consents, R2e, pu, Zk, D2e)              |
|          +---> Protocolo de Ingesta/Exportación Excel (Zs, An, Bs, POST /import/)                 |
|          +---> Componente "Asistente IA" (Sge, SP, GET/POST /business/ai-chat/)                   |
|          +---> Catálogo Completo de Endpoints REST (144 llamadas de red DRF)                      |
+---------------------------------------------------------------------------------------------------+
```

### 1.2. Pila Tecnológica del Frontend (Tech Stack Descubierto)
1. **Núcleo de Interfaz:** React 18.x (`zU.createRoot(document.getElementById("root"))`) en modo estricto (`gt.StrictMode`).
2. **Enrutamiento:** React Router DOM v6 con arquitectura desacoplada de rutas basada en objetos (`createBrowserRouter` / `Wq` y proveedor de contexto `lV` con `flushSync`).
3. **Manejo de Formularios y Validación:**
   - React Hook Form (`Hl` / `useForm`).
   - Hookform Resolvers (`Kl` / `zodResolver`).
   - Zod v3 (`xa` / `z.object`, `we` / `z.string`, `Qt` / `z.enum`).
4. **Capa HTTP y Transporte:** Axios v1.x (`Zr.create`) con interceptores para inyección de token JWT, renovación cíclica de tokens y redirección en pérdida de sesión.
5. **Estilizado e Iconografía:** Tailwind CSS con variables CSS dinámicas de modo oscuro (`dark:`), transiciones CSS (`animate-in fade-in`), y colección de iconos Lucide React v1.17.0 (`Je("icon-name", SVGPath)`).
6. **Backend Inferido:** Django 4.x/5.x con Django REST Framework (DRF), SimpleJWT para gestión de tokens (`/business/token/refresh/`), arquitectura multi-inquilino (`tenant` resuelto por subdominio) y persistencia relacional con validadores de serializador DRF.

---

## 2. Arquitectura Global de la SPA y Sistema de Enrutamiento

### 2.1. Configuración del Router (`qSe`) y Jerarquía de Vistas
El árbol de enrutamiento principal (`qSe`) se instancia mediante el helper de React Router DOM (`Wq`). Se divide en una capa pública, un portal de autoservicio ciudadano y una intranet administrativa protegida con guardas de autenticación.

```mermaid
graph TD
    Root["/ (bK: Shell Base)"] --> PublicLogin["/login (gK: Inicio de Sesión)"]
    Root --> PublicArcop["/derechos-arcop (BSe: Portal Público Ciudadano ARCO-P)"]
    Root --> AuthGuard["Layout Protegido (vK: Guarda de Sesión)"]
    
    AuthGuard --> MainShell["Shell de Intranet (_ge: Barra Lateral + Topbar + Asistente IA)"]
    
    MainShell --> DashIndex["/ (Index: mge - Cuadro de Mando Integral SGSI)"]
    MainShell --> ModDocs["/documents (ake: Gestión Documental)"]
    MainShell --> ModProc["/processes (Bge: Procesos de Negocio)"]
    MainShell --> ModGap["/gap-requirements (Mke: Análisis de Brecha ISO 27001/27701)"]
    MainShell --> ModMeth["/methodology (Jke: Metodología y Criterios SGSI)"]
    MainShell --> ModAssets["/assets (w1e: Inventario de Activos de Información)"]
    MainShell --> ModRisks["/risks (_2e: Evaluación de Riesgos y DPIIA)"]
    MainShell --> ModConsents["/consents (R2e: Consentimientos de Titulares - Ley 29733)"]
    MainShell --> ModArcop["/arcop-requests (iSe: Gestión Interna ARCO-P)"]
    MainShell --> ModAudits["/audits (H2e: Auditorías Internas y Externas)"]
    MainShell --> ModIncidents["/incidents (tSe: Registro y Notificación de Incidentes)"]
    MainShell --> ModTrainings["/trainings (uSe: Capacitaciones y Exámenes)"]
    MainShell --> ModSecLog["/security-log (kSe: Trazabilidad y Logs de Seguridad)"]
    MainShell --> ModUsers["/users-roles (t1e: Gestión de Usuarios y Matriz RBAC)"]
    MainShell --> ModConfig["/system-configuration (zSe: Catálogos del Sistema)"]
    
    Root --> Fallback["* (Redirección Automática a /)"]
```

### 2.2. Registro Estructurado de Módulos (`$m` y `USe`)
La aplicación define de manera declarativa su matriz de navegación en el array `$m` (líneas 22680 a 22800 de `index.formatted.js`). Cada módulo define su identificador, ruta de acceso, etiqueta para interfaz, clave de permisos RBAC, icono asociado y bandera de implementación:

```javascript
// Definición canónica del menú de navegación y RBAC en GESTITEL
const $m = [
  { id: "documents",            path: "/documents",            label: "Gestión Documental",       permissionKey: "Documentos",               icon: ug, implemented: true },
  { id: "processes",            path: "/processes",            label: "Procesos",                 permissionKey: "Procesos",                 icon: TZ, implemented: true },
  { id: "gap-requirements",     path: "/gap-requirements",     label: "Análisis de brecha",       permissionKey: "Matriz de brecha",         icon: CG, implemented: true },
  { id: "methodology",          path: "/methodology",          label: "Metodología",              permissionKey: "Metodología",              icon: nZ, implemented: true },
  { id: "assets",               path: "/assets",               label: "Inventario de activos",    permissionKey: "Inventario de activos",    icon: UK, implemented: true },
  { id: "risks",                path: "/risks",                label: "Riesgos",                  permissionKey: "Riesgos (DPIIA)",          icon: br, implemented: true },
  { id: "consents",             path: "/consents",             label: "Consentimientos",          permissionKey: "Consentimientos",          icon: w1, implemented: true },
  { id: "arcop-requests",       path: "/arcop-requests",       label: "Solicitudes ARCO-P",       permissionKey: "Solicitudes ARCO-P",       icon: Tu, implemented: true },
  { id: "audits",               path: "/audits",               label: "Auditorías",               permissionKey: "Auditorías",               icon: LM, implemented: true },
  { id: "incidents",            path: "/incidents",            label: "Incidentes",               permissionKey: "Incidentes",               icon: GM, implemented: true },
  { id: "trainings",            path: "/trainings",            label: "Capacitaciones",           permissionKey: "Capacitaciones",           icon: TG, implemented: true },
  { id: "security-log",         path: "/security-log",         label: "Seguridad",                permissionKey: "Seguridad",                icon: mZ, implemented: true },
  { id: "users-roles",          path: "/users-roles",          label: "Usuarios y roles",         permissionKey: "Usuarios y Roles",         icon: fg, implemented: true },
  { id: "system-configuration", path: "/system-configuration", label: "Configuración del Sistema", permissionKey: "Configuración del Sistema", icon: KM, implemented: true }
];

// Mapeo a componentes de vista reactiva
const USe = {
  processes: Bge,
  documents: ake,
  "gap-requirements": Mke,
  methodology: Jke,
  assets: w1e,
  risks: _2e,
  consents: R2e,
  audits: H2e,
  incidents: tSe,
  "arcop-requests": iSe,
  trainings: uSe,
  "security-log": kSe,
  "users-roles": t1e,
  "system-configuration": zSe,
};
```

---

## 3. Arquitectura Multi-Tenant y Capa de Transporte de Red

### 3.1. Detección y Resolución de Inquilinos (`oM`, `Oa`, `Vx`)
GESTITEL implementa un esquema **Multi-Tenant basado en subdominios** en el cliente. El tenant se deduce dinámicamente inspeccionando el `window.location.hostname`:

```javascript
// Resolución de inquilino (Tenant) a partir del subdominio FQDN
function oM() {
  if (typeof window > "u") return "default";
  const hostname = window.location.hostname;
  const parts = hostname.split(".");
  
  if (hostname === "localhost" || hostname === "127.0.0.1" || hostname === "0.0.0.0") {
    return "default";
  }
  // En 'unsa.27k.pe', parts = ['unsa', '27k', 'pe'], parts.length = 3 -> tenant = 'unsa'
  return hostname.endsWith(".localhost") || parts.length > 2 ? parts[0] : "default";
}

// Prefijado estricto de claves de almacenamiento local para evitar colisiones
function Oa(key) {
  return `${oM()}_${key}`;
}

// Constructor de URL base dinámica
function Vx(path) {
  if (typeof window > "u") return `http://default.localhost:8000${path}`;
  let hostname = window.location.hostname;
  const protocol = window.location.protocol;
  
  if (hostname === "localhost" || hostname === "127.0.0.1" || hostname === "0.0.0.0") {
    hostname = "default.localhost";
  }
  if (hostname.includes("localhost") || hostname === "127.0.0.1") {
    return `http://${hostname}:8000${path}`;
  }
  const cleanPath = path.startsWith("/") ? path : `/${path}`;
  return `${protocol}//${hostname}${cleanPath}`;
}
```

**Consecuencias de seguridad y almacenamiento:**
- Al acceder a `https://unsa.27k.pe/`, `oM()` retorna `"unsa"`.
- Los tokens y datos de sesión en `localStorage` quedan prefijados como:
  - `unsa_gestitel_access_token`
  - `unsa_gestitel_refresh_token`
  - `unsa_gestitel_user`
  - `unsa_gestitel_auth`

### 3.2. Configuración de Axios (`Pe`) e Interceptores JWT
Todas las llamadas de la aplicación transitan a través de una instancia única de Axios configurada en `Pe`:

```javascript
const Pe = Zr.create({ baseURL: Vx("") });

// Interceptor de Petición: Inyección de Bearer Token
Pe.interceptors.request.use((config) => {
  const token = localStorage.getItem(Oa("gestitel_access_token"));
  if (token) {
    config.headers = config.headers ?? {};
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Interceptor de Respuesta: Auto-Refresh y Control de Licenciamiento
Pe.interceptors.response.use(
  (response) => response,
  async (error) => {
    const status = error.response?.status;
    const data = error.response?.data;
    const config = error.config;

    // Manejo de expiración de token (401 Unauthorized) con reintento atómico
    if (status === 401 && config && !config._retried && !isAuthEndpoint(config.url)) {
      config._retried = true;
      const newToken = await refreshTokenMutex();
      if (newToken) {
        config.headers = config.headers ?? {};
        config.headers.Authorization = `Bearer ${newToken}`;
        return Pe(config);
      } else {
        clearAuthData();
        redirectToLogin();
        return Promise.reject(error);
      }
    }

    // Control de Licenciamiento del Software (403 Forbidden específico)
    if (status === 403 && data && (data.code === "LICENSE_EXPIRED" || data.code === "SERVICE_SUSPENDED")) {
      handleLicenseIssue(data.code, data.detail || "");
    } else if (status === 403) {
      showPermissionError("No tiene permiso para esta acción.");
    }

    return Promise.reject(error);
  }
);
```

### 3.3. Fábrica de Clientes REST Genérica (`An`)
GESTITEL utiliza un patrón de fábrica (`An(slug, mapper)`) para estandarizar las operaciones CRUD, generación de reportes y plantillas en todos los módulos:

```javascript
function An(slug, mapper) {
  const baseEndpoint = `/api/${slug}/`;
  return {
    slug,
    async list(params = {}) {
      const resp = (await Pe.get(baseEndpoint, { params: serializeParams(params) })).data;
      return Array.isArray(resp)
        ? { count: resp.length, next: null, previous: null, results: resp.map(mapper) }
        : { count: resp.count, next: resp.next, previous: resp.previous, results: (resp.results || []).map(mapper) };
    },
    async stats(params = {}) {
      return (await Pe.get(`${baseEndpoint}stats/`, { params: serializeParams(params) })).data;
    },
    async exportExcel(params = {}) {
      await downloadBlob(`${baseEndpoint}export/`, `${slug}.xlsx`, serializeParams(params));
    },
    async downloadTemplate() {
      await downloadBlob(`${baseEndpoint}template/`, `${slug}_template.xlsx`);
    },
    async importExcel(file) {
      const formData = new FormData();
      formData.append("file", file);
      return (await Pe.post(`${baseEndpoint}import/`, formData)).data;
    },
  };
}
```

---

## 4. Ingeniería Inversa Profunda del Módulo `/consents`

El módulo `/consents` implementa los requisitos normativos del Título III de la **Ley N° 29733 (Ley de Protección de Datos Personales del Perú)** y los controles de PIMS de la norma **ISO/IEC 27701:2019 (Cláusula 7.2.2 sobre obtención del consentimiento previo, expreso, inequívoco e informado)**.

### 4.1. Mapeo Bidireccional de Datos (React State <--> DRF Serializer)
El componente `R2e` mantiene su estado en nombres camelCase orientados al frontend, mientras que la capa REST utiliza snake_case con serializadores estándar de Django. La traducción está estrictamente aislada en dos funciones: `pu(drfPayload)` (inbound) y `Zk(reactState)` (outbound).

| Propiedad Frontend (React) | Campo Backend DRF (Django) | Tipo de Dato | Requerido | Descripción y Validación Normativa |
| :--- | :--- | :--- | :---: | :--- |
| `id` | `id` | `string` / `number` | Sí (lectura) | Identificador primario en base de datos. |
| `codigo` | `consent_code` | `string` | No (auto) | Código correlativo autogenerado para auditoría. |
| `titularId` | `data_subject_id` | `string` | **Sí** | DNI, CE, Pasaporte o ID institucional del titular. |
| `titularNombre` | `data_subject_name` | `string` | **Sí** | Nombre y apellidos del titular del dato personal. |
| `email` | `email` | `string \| null` | No | Correo electrónico con formato válido RFC 5322. |
| `telefono` | `phone` | `string \| null` | No | Número de teléfono / celular de contacto. |
| `finalidad` | `purpose` | `string` | **Sí** | Finalidad explícita, previa y determinada del tratamiento. |
| `categoriaFinalidad` | `purpose_category` | `string \| null` | No | Clasificación (ej. "Marketing", "Operativo", "Salud"). |
| `baseLegal` | `legal_basis` | `string \| null` | No | Base de legitimación (por defecto: "Consentimiento"). |
| `versionAviso` | `privacy_notice_version` | `string \| null` | No | Versión del Aviso/Política de Privacidad aplicada. |
| `metodoCaptura` | `capture_method` | `enum ('W','D','P')` | **Sí** | Método de recolección: `web` (W), `digital` (D), `fisico` (P). |
| `otorgadoEn` | `granted_at` | `ISO 8601 string` | **Sí** | Marca temporal del otorgamiento del consentimiento. |
| `venceEn` | `expires_at` | `ISO 8601 \| null` | No | Fecha de caducidad. Debe ser posterior a `otorgadoEn`. |
| `tipoEvidencia` | `evidence_type` | `enum ('A','U','O')` | No | Tipo: `archivo` (A), `url` (U), `otro` (O). |
| `evidenceFileUrl` | `evidence_file` | `string (URL)` | No (lectura) | Ruta al archivo PDF almacenado en `/media/consents/...`. |
| `evidenceFileName` | `evidence_file_name`| `string` | No (lectura) | Nombre original del documento PDF subido. |
| `evidenceHash` | `evidence_hash` | `string (Hex 64)`| No (lectura) | **Hash SHA-256 criptográfico** de no repudio de la evidencia. |
| `ipAddress` | `ip_address` | `string \| null` | No | Dirección IP de origen donde se otorgó el consentimiento. |
| `urlEvidencia` | `evidence_url` | `string \| null` | No | Enlace web externo donde se registró la acción. |
| `observaciones` | `observations` | `string \| null` | No | Comentarios adicionales o condiciones especiales. |
| `estado` | `status` | `string ('O'/'R')` | Sistema | Estado base: `otorgado` ('O') o `revocado` ('R'). |
| `estadoEfectivo` | `effective_status` | `enum ('O','R','E')`| Calculado | Estado computado: `otorgado` ('O'), `revocado` ('R'), `expirado` ('E'). |
| `estadoEfectivoLabel`| `effective_status_label`| `string` | Lectura | Etiqueta en lenguaje natural ("Otorgado", "Revocado", "Expirado"). |
| `revocadoEn` | `revoked_at` | `ISO 8601 \| null` | No | Fecha y hora en que se ejecutó la revocación. |
| `motivoRevocacion` | `revoked_reason` | `string \| null` | Condicional | Motivo obligatorio si el consentimiento fue revocado. |
| `revocadoPorNombre`| `revoked_by_name` | `string \| null` | Lectura | Usuario que tramitó la revocación. |
| `historial` | `history` | `Array<h9>` | Lectura | Traza de auditoría de modificaciones y eventos. |

### 4.2. Tablas de Conversión de Enumeraciones
```javascript
// Métodos de captura
const A2e = { W: "web",     D: "digital", P: "fisico" };
const E2e = { web: "W",     digital: "D", fisico: "P" };

// Tipos de evidencia documental
const C2e = { A: "archivo", U: "url",     O: "otro" };
const O2e = { archivo: "A", url: "U",     otro: "O" };

// Estados efectivos computados por el backend
const T2e = { O: "otorgado", R: "revocado", E: "expirado" };
```

### 4.3. Esquema de Validación Zod (`D2e`)
La validación del formulario de registro y edición se ejecuta con Zod (`xa`) mediante el hook de React Hook Form:

```javascript
const D2e = z.object({
  titularId:          z.string().min(1, "El identificador del titular es obligatorio"),
  titularNombre:      z.string().min(1, "El nombre del titular es obligatorio"),
  email:              z.string().email("Correo electrónico inválido").optional().or(z.literal("")),
  telefono:           z.string().optional().or(z.literal("")),
  finalidad:          z.string().min(1, "La finalidad es obligatoria"),
  categoriaFinalidad: z.string().optional().or(z.literal("")),
  baseLegal:          z.string().optional().or(z.literal("")),
  versionAviso:       z.string().optional().or(z.literal("")),
  metodoCaptura:      z.enum(["web", "digital", "fisico"]),
  otorgadoEn:         z.string().min(1, "La fecha de otorgamiento es obligatoria"),
  venceEn:            z.string().optional().or(z.literal("")),
  tipoEvidencia:      z.enum(["archivo", "url", "otro"]).optional(),
  ipAddress:          z.string().optional().or(z.literal("")),
  urlEvidencia:       z.string().optional().or(z.literal("")),
  observaciones:      z.string().optional().or(z.literal("")),
}).refine(
  (data) => !data.venceEn || !data.otorgadoEn || new Date(data.venceEn) > new Date(data.otorgadoEn),
  {
    message: "El vencimiento debe ser posterior al otorgamiento",
    path: ["venceEn"],
  }
);
```

### 4.4. Cadena de Custodia Criptográfica y Evidencia en PDF
El sistema implementa salvaguardas técnicas estrictas sobre la evidencia documental asociada a cada consentimiento:
1. **Filtro de Extensión y Tipo:** Únicamente se aceptan archivos con extensión `.pdf`.
2. **Límite de Tamaño:** 5 MB máximo (`const sw = 5`).
3. **Inmutabilidad de Evidencia:** El componente indica expresamente: *"La evidencia PDF no se reemplaza (es única por consentimiento)"*. Una vez registrado el consentimiento, el archivo PDF queda bloqueado contra sobrescritura.
4. **Digest Criptográfico (SHA-256):** El backend computa el hash SHA-256 del archivo PDF subido y lo expone en el atributo `evidence_hash`. La interfaz lo visualiza en la pestaña "Evidencia": `SHA-256: <hash_hexadecimal_64_chars>`, garantizando la integridad probatoria ante fiscalizaciones de la Autoridad Nacional de Protección de Datos Personales (ANPD / MINJUSDH).
5. **Serialización Multipart (`P2e`):**
   ```javascript
   const P2e = (consentData, file) => {
     const jsonValues = Zk(consentData);
     const formData = new FormData();
     for (const [key, val] of Object.entries(jsonValues)) {
       if (val != null) formData.append(key, String(val));
     }
     formData.append("upload_file", file);
     return formData;
   };
   ```

### 4.5. Pestañas del Formulario Modal (`N && ...`)
El modal de registro/edición de consentimientos organiza la información en 4 pestañas:
1. **Titular:** Identificador del titular (`titularId`), Nombre completo (`titularNombre`), Correo electrónico (`email`), Teléfono (`telefono`).
2. **Tratamiento:** Finalidad específica (`finalidad`), Categoría de finalidad (`categoriaFinalidad`), Base legal (`baseLegal`, valor por defecto "Consentimiento"), Versión del aviso de privacidad (`versionAviso`), Método de captura (`metodoCaptura`), Fecha de otorgamiento (`otorgadoEn`), Fecha de vencimiento (`venceEn`), Observaciones (`observaciones`).
3. **Evidencia:** Tipo de evidencia (`tipoEvidencia`), Dirección IP (`ipAddress`), URL de evidencia (`urlEvidencia`), Zona Drag & Drop para archivo PDF, Visualización del nombre del archivo y hash SHA-256 (si ya existe), Botón de descarga de evidencia (`_i.downloadEvidence`).
4. **Historial:** Línea de tiempo (`ol`) con los eventos de auditoría registrados: cambio de estado, fecha/hora (`changed_at`), actor/usuario (`actor` / `changed_by_name`), motivo (`reason`).

### 4.6. Flujo de Revocación de Consentimiento
La revocación de consentimiento (derecho garantizado por el Art. 13.7 de la Ley 29733) se maneja a través de un diálogo modal dedicado (`Q && J && ...`):
- **Endpoint invocado:** `POST /api/consents/${id}/revoke/`
- **Cuerpo de la petición:** `{ reason: string }`
- **Validación:** El campo "Motivo de revocación" es mandatorio (`M.trim().length > 0`).
- **Comportamiento:** Si la revocación se procesa con éxito, el estado efectivo pasa inmediatamente a `"revocado"` (`'R'`), se registra la estampa temporal en `revoked_at` y el usuario actor en `revoked_by_name`.

---

## 5. Análisis del Motor de Intercambio Excel

Una de las áreas críticas analizadas en la auditoría es el mecanismo de **importación masiva**, **descarga de plantillas** y **exportación** presente en la barra superior del módulo `/consents` a través del componente `Zs`.

### 5.1. Patrón Arquitectural: Thin Client & Heavy Server
El análisis estático desmintió la hipótesis inicial de procesamiento en navegador con librerías tipo SheetJS (`xlsx`) o ExcelJS:
- **Ausencia total de SheetJS:** El bundle JS de GESTITEL **NO** contiene `xlsx.js`, `cpexcel` ni motores de parsing en cliente.
- **Delegación al Backend:** La generación de la plantilla XLSX, la lectura del archivo binario subido, la validación fila por fila y la serialización de exportación son ejecutadas **100% en el servidor Django** (probablemente mediante `openpyxl` o `pandas`).

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Usuario / Auditor
    participant UI as GESTITEL Frontend (Zs.tsx)
    participant API as Django REST Backend (/api/consents/)
    participant DB as PostgreSQL DB
    
    Auditor->>UI: Clic en "Plantilla"
    UI->>API: GET /api/consents/template/ (Accept: application/vnd.openxmlformats-officedocument...)
    API-->>UI: 200 OK (Blob binario XLSX con encabezados estándar)
    UI->>Auditor: Descarga automática: consents_template.xlsx
    
    Note over Auditor,UI: Auditor completa datos masivos en Excel
    
    Auditor->>UI: Clic en "Importar Excel" y selecciona archivo .xlsx
    UI->>UI: Valida que archivo no esté vacío y crea FormData
    UI->>API: POST /api/consents/import/ (multipart/form-data: file)
    
    alt Errores de Validación en Filas (Transacción Atómica Rechazada)
        API-->>UI: 400 Bad Request / 200 con payload { errors: [{ row: 3, errors: { data_subject_id: ["Obligatorio"] } }] }
        UI->>Auditor: Abre Modal "Errores de importación" detallando fila exacta y campos inválidos
    else Ingesta Exitosa
        API->>DB: INSERT masivo con auditoría de inserción
        API-->>UI: 200 OK { created: 45 }
        UI->>Auditor: Toast verde: "45 registro(s) importado(s) correctamente."
        UI->>API: Recarga de tabla (GET /api/consents/?page=1)
    end
```

### 5.2. Código de la Función de Descarga de Plantilla
```javascript
// Activación desde componente Zs -> llamada a _i.downloadTemplate
async function downloadTemplate() {
  await downloadBlob('/api/consents/template/', 'consents_template.xlsx');
}

// Implementación de downloadBlob (Bs)
async function downloadBlob(url, defaultFilename, queryParams) {
  const response = await Pe.get(url, { params: queryParams, responseType: "blob" });
  const contentDisposition = response.headers?.["content-disposition"];
  const filename = extractFilenameFromHeader(contentDisposition, defaultFilename);
  triggerBrowserDownload(response.data, filename);
}

// Disparador DOM nativo (zZ)
function triggerBrowserDownload(blobData, filename) {
  const objectUrl = URL.createObjectURL(blobData);
  try {
    const link = document.createElement("a");
    link.href = objectUrl;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    link.remove();
  } finally {
    URL.revokeObjectURL(objectUrl);
  }
}
```

### 5.3. Código del Mecanismo de Importación Masiva
```javascript
// Manejador del input file en el componente Zs
const handleFileChange = async (event) => {
  const file = event.target.files?.[0];
  if (fileInputRef.current) fileInputRef.current.value = "";
  if (!file) return;

  setIsImporting(true);
  setGlobalError(null);
  setValidationErrors(null);
  setSuccessMessage(null);

  try {
    // _i.importExcel crea FormData con campo 'file' y hace POST a /api/consents/import/
    const result = await onImport(file);
    
    if (result.errors && result.errors.length > 0) {
      setValidationErrors(result.errors);
      setGlobalError("No se importó ningún registro. Corrija los errores y vuelva a intentarlo.");
    } else {
      onImportedSuccess?.();
      setSuccessMessage(`${result.created} registro(s) importado(s) correctamente.`);
    }
  } catch (error) {
    const errorData = error.response?.data;
    if (errorData?.errors && errorData.errors.length > 0) {
      setValidationErrors(errorData.errors);
      setGlobalError("No se importó ningún registro. Corrija los errores y vuelva a intentarlo.");
    } else {
      setGlobalError("No se pudo importar el archivo.");
    }
  } finally {
    setIsImporting(false);
  }
};
```

### 5.4. Formato de Notificación de Errores por Fila (`Ige`)
Cuando el servidor detecta inconsistencias en el Excel importado, retorna una lista de errores estructurados que el frontend formatea con la función `Ige`:

```javascript
function Ige(fieldErrors) {
  if (!fieldErrors || typeof fieldErrors !== "object") {
    return String(fieldErrors ?? "");
  }
  return Object.entries(fieldErrors)
    .map(([field, msgs]) => {
      const msgText = Array.isArray(msgs) ? msgs.map(String).join(" ") : String(msgs);
      return field === "non_field_errors" ? msgText : `${field}: ${msgText}`;
    })
    .join(" · ");
}
```

**Estructura del Payload de Error DRF recibido por el Cliente:**
```json
{
  "errors": [
    {
      "row": 2,
      "errors": {
        "data_subject_id": ["El identificador del titular es obligatorio."],
        "email": ["Introduzca una dirección de correo electrónico válida."]
      }
    },
    {
      "row": 5,
      "errors": {
        "granted_at": ["Formato de fecha inválido. Utilice AAAA-MM-DD."],
        "capture_method": ["'X' no es una opción válida. Use 'web', 'digital' o 'fisico'."]
      }
    }
  ]
}
```
*Interpretación para el usuario en modal:*
- **Fila 2:** `data_subject_id: El identificador del titular es obligatorio. · email: Introduzca una dirección de correo electrónico válida.`
- **Fila 5:** `granted_at: Formato de fecha inválido. Utilice AAAA-MM-DD. · capture_method: 'X' no es una opción válida. Use 'web', 'digital' o 'fisico'.`

---

## 6. Arquitectura y Funcionamiento del Asistente IA

El componente del Asistente IA (`Sge`, líneas 54500 a 54720) proporciona asistencia interactiva sobre el Sistema de Gestión de Seguridad de la Información (SGSI) y Protección de Datos.

```mermaid
graph LR
    subgraph Frontend ["Cliente React (SPA)"]
        Button["Botón Flotante (Ow: Sparkles / Bot)"]
        Panel["Panel de Chat (w-[92vw] max-w-sm h-[70vh])"]
        Hook["Ciclo de Vida Sge (SP.getConfig)"]
    end
    
    subgraph BackendGateway ["API Gateway (/business/ai-chat/)"]
        CheckConfig["GET /business/ai-chat/"]
        ProxyChat["POST /business/ai-chat/"]
    end
    
    subgraph LLMEngine ["Motor de Inteligencia Artificial (Servidor / Externo)"]
        Model["Modelo LLM (ISO 27001 / 27701 Prompts)"]
    end
    
    Hook -->|1. Verifica estado 'enabled'| CheckConfig
    CheckConfig -->|Retorna { enabled: true/false }| Hook
    Button -->|2. Clic abre panel| Panel
    Panel -->|3. Mensaje + Historial (últimos 6 msgs)| ProxyChat
    ProxyChat -->|4. Invocación con System Prompt SGSI| Model
    Model -->|5. Respuesta generada| ProxyChat
    ProxyChat -->|6. Retorna { reply: string }| Panel
```

### 6.1. Servicio de Comunicación con el Asistente (`SP`)
```javascript
const SP = {
  // Verificación previa de disponibilidad
  async getConfig() {
    try {
      const { data } = await Pe.get("/business/ai-chat/");
      return { enabled: !!(data != null && data.enabled) };
    } catch {
      return { enabled: false };
    }
  },
  // Envío del prompt del usuario y ventana de contexto
  async sendMessage(messageText, historyArray) {
    const { data } = await Pe.post("/business/ai-chat/", {
      message: messageText,
      history: historyArray,
    });
    return { reply: data.reply };
  },
};
```

### 6.2. Parámetros Técnicos y Restricciones Operativas
1. **Límite de Longitud de Consulta (`Nge = 1000`):** El cuadro de texto recorta estrictamente la entrada a un máximo de 1,000 caracteres (`onChange: (e) => setInput(e.target.value.slice(0, 1000))`).
2. **Ventana de Contexto Deslizante (`jge = 6`):** Para no saturar tokens en el backend ni filtrar contexto excesivo, el cliente envía únicamente los últimos 6 mensajes del historial:
   ```javascript
   const contextPayload = messages
     .filter((m) => m.role === "user" || m.role === "assistant")
     .slice(-1 - 6, -1)
     .map((m) => ({ role: m.role, content: m.content }));
   ```
3. **Mensaje de Bienvenida del Sistema (`wge`):**  
   *"Hola, soy tu asistente teórico de SGSI. Pregúntame sobre conceptos de ISO/IEC 27001 y 27701, gestión de riesgos, privacidad o GRC."*
4. **Mensaje de Contingencia / Fallo (`kge`):**  
   *"El asistente está ocupado o no disponible. Intenta de nuevo en unos momentos."*
5. **Advertencia de Privacidad y Cumplimiento:**
   La interfaz incluye dos advertencias visuales explícitas:
   - Texto de advertencia en ámbar: `"No ingrese datos personales o confidenciales."`
   - Descargo de responsabilidad en pie de chat: `"Las respuestas pueden contener errores. Verifica información crítica."`

### 6.3. Ubicación y Montaje Global
El componente `Sge` se monta al final de la plantilla de intranet autenticada `_ge` (línea 54798). Esto asegura que el botón flotante azul (`bg-blue-600 hover:bg-blue-700 h-14 w-14 rounded-full fixed bottom-6 right-6 z-50 shadow-2xl`) esté presente de forma transversal en todos los módulos de la aplicación, siempre y cuando la consulta inicial a `GET /business/ai-chat/` devuelva `enabled: true`.

---

## 7. Catálogo Completo de Endpoints REST de GESTITEL

El análisis del bundle permitió mapear 144 llamadas HTTP directas a través de Axios (`Pe` / `Zr`), revelando la estructura completa de la API REST del backend de GESTITEL:

### 7.1. Módulo de Autenticación, Perfil y Configuración Multi-Tenant
| Método HTTP | Endpoint de Red | Payload / Parámetros | Propósito y Función |
| :---: | :--- | :--- | :--- |
| `POST` | `/business/login/` | `{ username, password }` | Autenticación de usuario. Retorna `{ access, refresh, user }`. |
| `POST` | `/business/logout/` | `{}` | Invalida la sesión activa en el servidor. |
| `POST` | `/business/token/refresh/` | `{ refresh }` | Emisión de nuevo token de acceso JWT sin credenciales. |
| `POST` | `/business/change-password/`| `{ current_password, new_password }` | Cambio mandatorio o voluntario de credenciales. |
| `GET` | `/business/profile/` | N/A | Consulta datos del perfil del usuario autenticado. |
| `PATCH`| `/business/profile/` | `{ first_name, last_name, email }` | Modificación de datos del perfil personal. |
| `GET` | `/business/info/` | N/A | Metadatos institucionales de la instancia (logo, tenant, versión). |
| `GET` | `/business/system-settings/`| N/A | Parámetros globales del SGSI configurados para la organización. |
| `PATCH`| `/business/system-settings/`| Objeto de configuración | Actualización de parámetros globales de la instancia. |
| `GET` | `/business/methodology/change-impact/` | N/A | Análisis de impacto de cambio de metodología de riesgos. |
| `GET` | `/business/ai-chat/` | N/A | Consulta estado activo (`{ enabled: bool }`) del Asistente IA. |
| `POST` | `/business/ai-chat/` | `{ message, history }` | Envío de prompt al motor LLM. Retorna `{ reply }`. |

### 7.2. Portal Público de Derechos ARCO-P (Ciudadanos)
| Método HTTP | Endpoint de Red | Payload / Parámetros | Propósito y Función |
| :---: | :--- | :--- | :--- |
| `GET` | `/business/arcop/info/` | N/A | Tipos de derechos ARCO-P vigentes, plazos y requisitos legales. |
| `POST` | `/business/arcop/submit/` | `FormData` (datos solicitante, derecho, archivos) | Presentación pública de solicitud ARCO-P por el titular. |

### 7.3. Módulo de Consentimientos (`/consents`)
| Método HTTP | Endpoint de Red | Payload / Parámetros | Propósito y Función |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/consents/` | `?page=&page_size=&search=&effective_status=&ordering=` | Listado paginado de consentimientos con filtros. |
| `GET` | `/api/consents/stats/` | Parámetros de filtro | Métricas agregadas: total, otorgados, revocados, expirados. |
| `GET` | `/api/consents/${id}/` | N/A | Detalle completo de un consentimiento específico. |
| `POST` | `/api/consents/` | JSON (`Zk`) o `FormData` (`P2e` con archivo PDF) | Creación de nuevo registro de consentimiento con evidencia. |
| `PATCH`| `/api/consents/${id}/` | JSON con campos modificados | Actualización de metadatos del consentimiento. |
| `DELETE`| `/api/consents/${id}/` | N/A | Eliminación física o lógica del registro. |
| `POST` | `/api/consents/${id}/revoke/` | `{ reason: string }` | Revocación explícita con registro en el log de auditoría. |
| `GET` | `/api/consents/${id}/history/`| N/A | Historial cronológico de cambios de estado del consentimiento. |
| `GET` | `/api/consents/export/` | Parámetros de filtro activos | Exportación masiva de registros a archivo Excel `.xlsx`. |
| `GET` | `/api/consents/template/` | N/A | Descarga de la plantilla Excel estándar para importación masiva. |
| `POST` | `/api/consents/import/` | `FormData` con archivo `.xlsx` (`file`) | Ingesta masiva transaccional de consentimientos. |

### 7.4. Módulos de Procesos, Documentación y Análisis de Brechas
| Módulo | Métodos | Endpoints Principales | Funciones Adicionales |
| :--- | :---: | :--- | :--- |
| **Procesos** | `GET, POST, PATCH, DELETE` | `/api/processes/`, `/api/processes/${id}/` | Exportación/Plantilla/Importación Excel (`stats`, `export`, `template`, `import`). |
| **Gestión Documental** | `GET, POST, PATCH, DELETE` | `/api/documents/`, `/api/documents/${id}/` | `/versions/` (historial de versiones), `/${id}/approve/` (aprobación formal). |
| **Análisis de Brecha** | `GET, POST, PATCH, DELETE` | `/api/gap-requirements/`, `/api/gap-requirements/${id}/` | `/api/gap-matrix/dashboard/`, `/api/annex-a-controls/`, `/api/annex-a-assessments/${id}/`. |
| **Inventario Activos** | `GET, POST, PATCH, DELETE` | `/api/assets/`, `/api/assets/${id}/` | Valoración cualitativa y cuantitativa de confidencialidad, integridad y disponibilidad. |
| **Evaluación Riesgos** | `GET, POST, PATCH, DELETE` | `/api/risk-evaluations/`, `/api/risk-periods/` | `/catalogs/`, `/eligible-assets/`, `/risk-options/`, `/carry-over/`, `/asset-board/`. |
| **Auditorías** | `GET, POST, PATCH, DELETE` | `/api/audits/`, `/api/audits/${id}/` | `/stats/`, `/export/`, `/import/`. |
| **Incidentes** | `GET, POST, PATCH, DELETE` | `/api/incidents/`, `/api/incidents/${id}/` | `/attachments/`, `/history/`, `/${id}/notify/` (notificación formal a interesados/autoridad). |
| **Capacitaciones** | `GET, POST, PATCH, DELETE` | `/api/trainings/`, `/api/trainings/${id}/` | `/my/` (mis cursos), `/${id}/mark_watched/`, `/${id}/submit_exam/`, `/participants/`. |
| **Seguridad y Logs** | `GET` | `/api/security-logs/`, `/api/security-logs/stats/` | Trazabilidad de accesos, inicios fallidos, cambios de permisos y exportación Excel. |
| **Usuarios y Roles** | `GET, POST, PATCH, PUT, DELETE`| `/api/users/`, `/api/roles/` | `/api/users/stats/`, `/api/roles/${id}/`. |
| **Catálogos Sistema** | `GET, POST, PATCH, DELETE` | `/api/system-catalogs/`, `/api/system-catalog-items/` | `/facets/`, `/template/`, `/export/`, `/import/`. |

---

## 8. Matriz de Control de Acceso Basado en Roles (RBAC)

El frontend de GESTITEL controla la habilitación de botones y vistas mediante el hook personalizado `ca()` (línea 22825):

```javascript
function ca() {
  const { user } = useAuth();
  const permissionsList = user?.permissions || [];
  
  const getModPerm = (modName) =>
    modName ? permissionsList.find((p) => p.modulo === modName) || { modulo: modName } : { modulo: "" };
    
  return {
    permissions: permissionsList,
    canView:    (mod) => !!getModPerm(mod).ver,
    canCreate:  (mod) => !!getModPerm(mod).crear,
    canEdit:    (mod) => !!getModPerm(mod).editar,
    canDelete:  (mod) => !!getModPerm(mod).eliminar,
    canApprove: (mod) => !!getModPerm(mod).aprobar,
  };
}
```

### 8.1. Matriz de Permisos Específica para `/consents`
En el componente `R2e`:
- **`canView("Consentimientos")`:** Si es falso, bloquea la renderización completa de la pantalla y muestra: `"No tiene permiso para ver este módulo."`
- **`canCreate("Consentimientos")`:** Habilita el botón principal `"+ Nuevo consentimiento"`, la opción de descargar la plantilla Excel y la importación de archivos.
- **`canEdit("Consentimientos")`:** Habilita el icono de lápiz para modificar registros existentes.
- **`canDelete("Consentimientos")`:** Habilita el icono de papelera y la acción de revocación.

---

## 9. Hallazgos de Seguridad, Riesgos y Recomendaciones de Auditoría

### 9.1. Hallazgo 1: Manejo y Advertencia de Datos Personales en Exportaciones Excel
**Severidad:** Media (Riesgo Operativo / Fuga de Datos)  
**Evidencia en Código:** En módulos sensibles como Incidentes (`tSe`, línea 88853) y Solicitudes ARCO-P (`iSe`, línea 91173), el desarrollador implementó una alerta interactiva antes de exportar a Excel:
```javascript
window.confirm(
  "El archivo Excel contiene DATOS PERSONALES (representante y titulares afectados). Manéjelo conforme a la normativa de protección de datos. ¿Desea continuar?"
) && (await Ya.exportExcel(params));
```
*Observación de Auditoría:* Sin embargo, en el módulo `/consents` (`R2e`, línea 85245), esta confirmación previa **no fue implementada**: la exportación a Excel se dispara directamente sin recordar al operador sus obligaciones de confidencialidad bajo la Ley N° 29733.

### 9.2. Hallazgo 2: Trazas de Serializadores DRF Expuestas al Usuario
**Severidad:** Baja / Informativa (Divulgación de Estructura Interna)  
**Evidencia en Código:** La función `Ige` (`index.formatted.js`, línea 55497) toma las claves del diccionario de error retornado por Django y las concatena directamente en el modal:
```javascript
return t === "non_field_errors" ? a : `${t}: ${a}`;
```
Esto revela los nombres exactos de los campos de la base de datos relacional interna (`data_subject_id`, `capture_method`, `legal_basis`), lo cual simplifica la ingeniería inversa sobre el esquema de base de datos.

### 9.3. Hallazgo 3: Robustez Criptográfica en la Custodia de Evidencias
**Severidad:** Fortaleza Técnica (Conformidad Normativa)  
**Evaluación:** La exigencia exclusiva de archivos `.pdf`, el límite estricto de 5 MB, la prohibición de sobrescritura y el cómputo del hash `SHA-256` satisfacen el principio de **seguridad y no repudio** exigido por la ANPD del Perú para la validez de consentimientos digitales.

### 9.4. Hallazgo 4: Aislamiento del Asistente IA Respecto a Datos Sensibles
**Severidad:** Fortaleza Técnica / Mitigación de Fuga de Información  
**Evaluación:** El Asistente IA implementado en `Sge` y `SP` opera de forma **completamente desacoplada** de la base de datos de consentimientos y titulares. No tiene acceso en memoria al estado de la tabla, ni inyecta registros de titulares en los prompts enviados al endpoint `/business/ai-chat/`. El tráfico contiene exclusivamente la consulta teórica del usuario y los últimos 6 turnos de conversación.

---

## 10. Conclusiones Técnicas y Handoff para Fases Posteriores

1. **Arquitectura Limpia y Modular:** GESTITEL presenta una arquitectura de Single Page Application moderna, desacoplada y bien estructurada, con segregación estricta entre la capa de presentación (React 18), la validación de esquemas (Zod) y la capa de transporte (Axios con JWT).
2. **Cumplimiento Normativo del Módulo `/consents`:** Los modelos de datos y flujos de trabajo implementan satisfactoriamente los requerimientos de la Ley N° 29733 (finalidad informada, fecha de consentimiento, revocabilidad formal, inmutabilidad de evidencia con SHA-256 e historial de eventos para auditoría).
3. **Mecanismo Excel Server-Driven:** Queda confirmado de manera concluyente que la generación de plantillas, la lectura de hojas de cálculo y la importación de datos se ejecutan en su totalidad en el backend Django, requiriendo que cualquier prueba de automatización o carga masiva interactúe directamente con los endpoints `/api/consents/template/` e `/api/consents/import/`.
4. **Handoff a Fase 2 (Auditoría de Backend y Ejecución Dinámica):** Los endpoints documentados en la Sección 7 y las estructuras de payload detalladas en la Sección 4 constituyen la base técnica para los scripts de verificación, pruebas de inyección y auditoría de controles del SGSI de la UNSA.

---
*Fin del Informe Técnico de Ingeniería Inversa - Entregable 1 (Fase 1)*
