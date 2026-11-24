"""
Generador de Dataset Sintético UNSA para Auditoría PIMS ISO/IEC 27701:2025.
Genera las 4 plantillas oficiales .xlsx en audicode/data/synthetic/unsa/xlsx/:
- unsa_documents.xlsx (7 columnas, hoja 'Plantilla')
- unsa_processes.xlsx (7 columnas, hoja 'Plantilla')
- unsa_assets.xlsx (22 columnas, hoja 'Plantilla')
- unsa_consents.xlsx (19 columnas, 60 registros, hoja 'Plantilla')
Y genera las políticas/avisos Markdown en audicode/data/synthetic/unsa/docs/.
Puebla automáticamente la base SQLite audicode/data/app.db.
"""
import os
import sys
import hashlib
from datetime import date, datetime, timedelta

# Asegurar path para importar audicode.features.consent_engine
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC_DIR = os.path.join(BASE_DIR, "src")
for _p in (SRC_DIR, BASE_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from audicode.features.consent_engine.gestitel_templates import export_template_xlsx
from audicode.features.consent_engine.backends import LocalSQLiteBackend

DATA_SYNTHETIC_DIR = os.getenv("AUDICODE_SYNTHETIC_OUT_DIR") or os.path.join(BASE_DIR, "resource", "seeders", "unsa")
XLSX_DIR = os.path.join(DATA_SYNTHETIC_DIR, "xlsx")
DOCS_DIR = os.path.join(DATA_SYNTHETIC_DIR, "docs")

os.makedirs(XLSX_DIR, exist_ok=True)
os.makedirs(DOCS_DIR, exist_ok=True)

def generate_sha256(seed_str: str) -> str:
    return hashlib.sha256(seed_str.encode("utf-8")).hexdigest()

# -----------------------------------------------------------------------------
# 1. DOCUMENTOS (7 cols)
# -----------------------------------------------------------------------------
DOCUMENTS_DATA = [
    {
        "code": "POL-UNSA-BIEN-v2.0",
        "current_version": "v2.0",
        "name": "Política de Privacidad y Tratamiento de Datos del Comedor y Servicios de Bienestar Universitario 2026-B",
        "category": "POLITICA",
        "status": "A",
        "responsible": "Dirección Universitaria de Desarrollo Estudiantil y Bienestar",
        "approved_at": "2026-02-15",
        "content_md": """# POL-UNSA-BIEN-v2.0
## Política de Privacidad y Tratamiento de Datos del Comedor y Servicios de Bienestar Universitario
### Universidad Nacional de San Agustín de Arequipa (UNSA)

1. Identidad del Responsable: Universidad Nacional de San Agustín de Arequipa (RUC 20163646499), con domicilio en Calle Santa Catalina N.° 117, Arequipa.
2. Finalidad del Tratamiento: Los datos personales de identificación (nombres, DNI, correo) y datos biométricos (patrón dactilar/facial) se recopilan estrictamente para el control de asistencia, verificación de identidad en el acceso al Comedor Universitario y seguimiento del programa de apoyo nutricional estudiantil para el semestre 2026-B.
3. Carácter Facultativo y Consentimiento: La entrega de datos biométricos es facultativa. En caso de no autorizar el tratamiento biométrico, el estudiante podrá solicitar un método alternativo de verificación presencial mediante carnet universitario y DNI físico.
4. Consecuencias de la Negativa: La no entrega de datos no impedirá el acceso al beneficio alimentario previa comprobación manual por el personal de bienestar.
5. Destinatarios y Encargados: Los datos serán tratados internamente por el personal de Bienestar Universitario y el proveedor de soporte del sistema biométrico bajo estricto contrato de confidencialidad y encargo (DPA-BIOM-2026).
6. Banco de Datos Personales: Los datos formarán parte del banco de datos denominado "Usuarios Comedor Universitario", debidamente inscrito ante la Autoridad Nacional de Protección de Datos Personales.
7. Ejercicio de Derechos ARCO: El titular podrá ejercer sus derechos de acceso, rectificación, cancelación y oposición (ARCO) de forma gratuita mediante correo electrónico a privacidad@unsa.edu.pe o en Mesa de Partes Virtual.
"""
    },
    {
        "code": "AVISO-EMPLEO-v1.3",
        "current_version": "v1.3",
        "name": "Aviso de Privacidad de la Bolsa de Trabajo e Inserción Laboral Universitaria",
        "category": "AVISO",
        "status": "A",
        "responsible": "Oficina Universitaria de Responsabilidad Social y Empleabilidad",
        "approved_at": "2026-01-20",
        "content_md": """# AVISO-EMPLEO-v1.3
## Aviso de Privacidad - Bolsa de Trabajo Universitaria UNSA

1. Identidad: Universidad Nacional de San Agustín de Arequipa, a través de la Bolsa de Trabajo Universitaria.
2. Finalidad: Intermediación laboral, registro en convocatorias de empleo, remisión de perfiles curriculares a empresas empleadoras acreditadas y generación de estadísticas de inserción profesional.
3. Destinatarios: Empresas e instituciones públicas y privadas debidamente suscritas al convenio de empleabilidad UNSA.
4. Consentimiento Libre y Previo: El estudiante o egresado consiente expresamente compartir su currículum vitae y datos de contacto con las empresas a cuyas vacantes postule.
5. Derechos ARCO: Ejercitables ante la Unidad de Empleabilidad o en privacidad@unsa.edu.pe.
6. Banco de Datos: "Bolsa de Empleo UNSA" registrado en la ANP傢.
"""
    },
    {
        "code": "POL-BIBLIO-UNSA-v3.1",
        "current_version": "v3.1",
        "name": "Política de Tratamiento y Transferencia de Datos de la Biblioteca Central e Internacional",
        "category": "POLITICA",
        "status": "A",
        "responsible": "Dirección de Bibliotecas Universitarias",
        "approved_at": "2025-11-10",
        "content_md": """# POL-BIBLIO-UNSA-v3.1
## Política de Tratamiento de Datos - Red de Bibliotecas UNSA

1. Responsable: Biblioteca Central de la Universidad Nacional de San Agustín de Arequipa.
2. Finalidad: Préstamo de material bibliográfico, acceso a bases de datos científicas internacionales (Scopus, IEEE Xplore, ScienceDirect) y gestión de convenios interbibliotecarios transfronterizos.
3. Transferencia Internacional: Se requiere consentimiento expreso para la transferencia de identificador de usuario institucional a servidores de consorcios académicos internacionales ubicados en EE.UU. y la Unión Europea.
4. Derechos ARCO: Canalizados a través de bibliotecas@unsa.edu.pe y privacidad@unsa.edu.pe.
"""
    },
    {
        "code": "POL-INVESTIGACION-v1.0",
        "current_version": "v1.0",
        "name": "Política de Protección de Datos en Proyectos de Investigación Científica y Ensayos Clínicos",
        "category": "POLITICA",
        "status": "A",
        "responsible": "Vicerrectorado de Investigación",
        "approved_at": "2025-12-01",
        "content_md": """# POL-INVESTIGACION-v1.0
## Política de Tratamiento de Datos en Investigación UNSA

1. Principios: Disociación de datos (pseudonimización o anonimización), consentimiento informado de participantes en ensayos y estudios clínicos.
2. Aprobación Ética: Todo tratamiento con seres humanos debe contar con dictamen favorable del Comité Institucional de Ética en Investigación.
3. Ejercicio de Derechos: Acceso y supresión de muestras conforme al protocolo del ensayo y normativa nacional en salud.
"""
    },
    {
        "code": "AVISO-MATRICULA-v1.0",
        "current_version": "v1.0",
        "name": "Aviso Informativo sobre el Tratamiento de Datos Personales para la Gestión de Matrícula Regular",
        "category": "AVISO",
        "status": "A",
        "responsible": "Dirección General de Administración Académica",
        "approved_at": "2026-02-01",
        "content_md": """# AVISO-MATRICULA-v1.0
## Aviso Informativo de Matrícula Regular UNSA

1. Base Legal: El tratamiento de datos para la matrícula universitaria de pregrado y posgrado se realiza en cumplimiento de la Ley Universitaria N.° 30220 y el Estatuto Universitario.
2. Finalidad: Gestión académica, registro de cursos, emisión de actas de notas, constancias y carnets universitarios ante SUNEDU.
3. No requiere consentimiento: Por tratarse de una obligación legal y ejecución de relación contractual educativa esencial (art. 14 num. 1 y 5 de la Ley N.° 29733).
"""
    },
    {
        "code": "POL-BORRADOR-CEPRUNSA-v0.9",
        "current_version": "v0.9",
        "name": "Política de Admisión y Protección de Datos de Menores CEPRUNSA (Borrador)",
        "category": "POLITICA",
        "status": "B",  # Estado Borrador para disparar R-018
        "responsible": "Dirección del CEPRUNSA",
        "approved_at": None,
        "content_md": """# POL-BORRADOR-CEPRUNSA-v0.9 (BORRADOR NO APROBADO)
Documento preliminar en revisión por la asesoría jurídica. No autorizado para producción.
"""
    },
    {
        "code": "DPA-BIOM-2026",
        "current_version": "v1.0",
        "name": "Contrato de Encargo de Tratamiento Tecnologías Biométricas del Sur S.A.C.",
        "category": "CONTRATO_DPA",
        "status": "A",
        "responsible": "Oficina de Tecnologías de la Información",
        "approved_at": "2026-01-15",
        "content_md": """# DPA-BIOM-2026
## Contrato de Encargado de Tratamiento de Datos Personales Biométricos
Entre la Universidad Nacional de San Agustín de Arequipa (Responsable) y Tecnologías Biométricas del Sur S.A.C. (Encargado).

Cláusulas Obligatorias:
1. Instrucciones documentadas del responsable.
2. Deber de confidencialidad y secreto profesional.
3. Adopción de medidas de seguridad técnicas y organizativas nivel estricto.
4. Régimen de subencargo condicionado a autorización previa y por escrito.
5. Asistencia al responsable en el ejercicio de derechos ARCO.
6. Devolución o supresión de datos al término de la prestación del servicio.
7. Disponibilidad para someterse a auditorías e inspecciones periódicas.
8. Notificación inmediata de brechas de seguridad en un plazo máximo de 24 horas.
"""
    },
    {
        "code": "DPA-EMPLEO-2026",
        "current_version": "v1.0",
        "name": "Acuerdo de Encargado de Tratamiento Portal Empleabilidad UNSA",
        "category": "CONTRATO_DPA",
        "status": "A",
        "responsible": "Unidad de Empleabilidad",
        "approved_at": "2026-01-10",
        "content_md": """# DPA-EMPLEO-2026
Acuerdo de procesamiento de datos para intermediación laboral entre UNSA y Empleos Globales Perú S.A.
Contiene instrucciones, confidencialidad, medidas técnicas y notificación de incidentes.
"""
    },
    {
        "code": "DPA-CLOUD-2026",
        "current_version": "v1.0",
        "name": "Contrato de Servicios de Nube Educativa y Repositorio Digital",
        "category": "CONTRATO_DPA",
        "status": "A",
        "responsible": "Dirección de Tecnologías de la Información",
        "approved_at": "2026-01-05",
        "content_md": """# DPA-CLOUD-2026
Términos de protección de datos para hosting y repositorio digital institucional UNSA.
"""
    }
]

# -----------------------------------------------------------------------------
# 2. PROCESOS (7 cols)
# -----------------------------------------------------------------------------
PROCESSES_DATA = [
    {
        "code": "PROC-UNSA-01",
        "name": "Matrícula Regular de Pregrado y Posgrado",
        "type": "Misional",
        "area": "Dirección General de Asuntos Académicos",
        "responsible": "Director de Asuntos Académicos",
        "objective": "Gestión de inscripción de asignaturas, validación curricular y emisión de actas bajo Ley Universitaria 30220.",
        "status": "A",
        "requires_consent": False,
        "legal_basis": "Obligación legal (Ley 30220) / Ejecución de relación contractual educativa"
    },
    {
        "code": "PROC-UNSA-02",
        "name": "Comedor Universitario y Control Nutricional Biométrico",
        "type": "Apoyo",
        "area": "Dirección de Bienestar Universitario",
        "responsible": "Director de Bienestar Universitario",
        "objective": "Asignación de raciones de desayuno y almuerzo, control biométrico de asistencia y monitoreo nutricional de beneficiarios 2026-B.",
        "status": "A",
        "requires_consent": True,
        "legal_basis": "Consentimiento libre, previo, expreso e informado (art. 12-13 Ley 29733)"
    },
    {
        "code": "PROC-UNSA-03",
        "name": "Bolsa de Trabajo e Inserción Laboral Universitaria",
        "type": "Estratégico",
        "area": "Oficina de Responsabilidad Social y Empleabilidad",
        "responsible": "Jefe de Bolsa de Trabajo",
        "objective": "Intermediación laboral entre estudiantes/egresados y empresas empleadoras autorizadas.",
        "status": "A",
        "requires_consent": True,
        "legal_basis": "Consentimiento libre, previo e informado para cesión de datos curriculares"
    },
    {
        "code": "PROC-UNSA-04",
        "name": "Biblioteca Central y Préstamo Internacional",
        "type": "Apoyo",
        "area": "Dirección de Bibliotecas Universitarias",
        "responsible": "Jefe de Biblioteca Central",
        "objective": "Préstamo interbibliotecario y transferencias transfronterizas de identificadores de usuario para acceso a repositorios.",
        "status": "A",
        "requires_consent": True,
        "legal_basis": "Consentimiento expreso para transferencia internacional (art. 15 Ley 29733)"
    },
    {
        "code": "PROC-UNSA-05",
        "name": "Concurso Público y Selección Docente",
        "type": "Apoyo",
        "area": "Dirección General de Recursos Humanos",
        "responsible": "Director de Recursos Humanos",
        "objective": "Evaluación de expedientes de postulantes a plazas docentes universitarias.",
        "status": "A",
        "requires_consent": False,
        "legal_basis": "Relación precontractual / Cumplimiento de bases de concurso público"
    },
    {
        "code": "PROC-UNSA-06",
        "name": "Admisión CEPRUNSA Ciclo Escolar y Menores de Edad",
        "type": "Misional",
        "area": "Dirección de Admisión",
        "responsible": "Director de CEPRUNSA",
        "objective": "Inscripción, evaluación y selección de postulantes escolares y menores de 18 años.",
        "status": "A",
        "requires_consent": True,
        "legal_basis": "Consentimiento previo otorgado por el padre, madre o representante legal"
    }
]

# -----------------------------------------------------------------------------
# 3. ACTIVOS (22 cols)
# -----------------------------------------------------------------------------
ASSETS_DATA = [
    {
        "process": "PROC-UNSA-02",
        "name": "Base de Datos de Usuarios del Comedor (PostgreSQL)",
        "description": "Base de datos relacional con perfiles de comensales, historial de raciones y citas nutricionales.",
        "owner": "Director de Bienestar Universitario",
        "custodians": "Administrador de BD - OTIC",
        "location": "Centro de Datos Principal UNSA - Racks Servidores",
        "category": "SOFTWARE",
        "classification": "CONFIDENCIAL",
        "usage_frequency": "DIARIO",
        "is_data_asset": "SI",
        "confidentiality": "ALTA",
        "integrity": "ALTA",
        "availability": "MEDIA",
        "cid_method": "MATRIZ_RIESGO",
        "weight_confidentiality": 4.0,
        "weight_integrity": 4.0,
        "weight_availability": 3.0,
        "asset_value": 11.0,
        "times_compromised": 0,
        "processes_affected": "PROC-UNSA-02",
        "loss_range": "MEDIO",
        "relevance": "CRITICO"
    },
    {
        "process": "PROC-UNSA-02",
        "name": "Terminales Biométricos de Entrada al Comedor (ZKTeco)",
        "description": "Dispositivos físicos de lectura dactilar y reconocimiento facial en torniquetes del Comedor.",
        "owner": "Coordinador del Comedor Universitario",
        "custodians": "Soporte Técnico Bienestar",
        "location": "Pabellón Comedor Universitario - Ingreso Principal",
        "category": "HARDWARE",
        "classification": "RESTRINGIDO",
        "usage_frequency": "DIARIO",
        "is_data_asset": "SI",
        "confidentiality": "ALTA",
        "integrity": "ALTA",
        "availability": "ALTA",
        "cid_method": "MATRIZ_RIESGO",
        "weight_confidentiality": 5.0,
        "weight_integrity": 4.0,
        "weight_availability": 4.0,
        "asset_value": 13.0,
        "times_compromised": 0,
        "processes_affected": "PROC-UNSA-02",
        "loss_range": "ALTO",
        "relevance": "CRITICO"
    },
    {
        "process": "PROC-UNSA-03",
        "name": "Portal Web de Bolsa de Trabajo UNSA",
        "description": "Aplicación web donde estudiantes suben CVs y empresas publican ofertas laborales.",
        "owner": "Jefe de Bolsa de Trabajo",
        "custodians": "Equipo Web OTIC",
        "location": "Nube Institucional Privada",
        "category": "SOFTWARE",
        "classification": "USO_INTERNO",
        "usage_frequency": "DIARIO",
        "is_data_asset": "SI",
        "confidentiality": "MEDIA",
        "integrity": "ALTA",
        "availability": "ALTA",
        "cid_method": "MATRIZ_RIESGO",
        "weight_confidentiality": 3.0,
        "weight_integrity": 4.0,
        "weight_availability": 4.0,
        "asset_value": 11.0,
        "times_compromised": 0,
        "processes_affected": "PROC-UNSA-03",
        "loss_range": "MEDIO",
        "relevance": "IMPORTANTE"
    },
    {
        "process": "PROC-UNSA-01",
        "name": "Sistema Integrado de Matrícula y Registros Académicos (SIRA)",
        "description": "Base central de alumnos, matrículas, notas y planes curriculares.",
        "owner": "Director de Asuntos Académicos",
        "custodians": "OTIC",
        "location": "Data Center Principal",
        "category": "SOFTWARE",
        "classification": "CONFIDENCIAL",
        "usage_frequency": "DIARIO",
        "is_data_asset": "SI",
        "confidentiality": "ALTA",
        "integrity": "CRITICA",
        "availability": "CRITICA",
        "cid_method": "MATRIZ_RIESGO",
        "weight_confidentiality": 4.0,
        "weight_integrity": 5.0,
        "weight_availability": 5.0,
        "asset_value": 14.0,
        "times_compromised": 0,
        "processes_affected": "PROC-UNSA-01",
        "loss_range": "MUY_ALTO",
        "relevance": "CRITICO"
    },
    {
        "process": "PROC-UNSA-04",
        "name": "Servidor de Repositorio Digital y Biblioteca DSpace",
        "description": "Servidor que gestiona tesis, papers científicos y préstamos bibliotecarios.",
        "owner": "Jefe de Biblioteca Central",
        "custodians": "Administrador de Sistemas Bibliotecas",
        "location": "Biblioteca Central - Sala de Servidores",
        "category": "SOFTWARE",
        "classification": "PUBLICO",
        "usage_frequency": "DIARIO",
        "is_data_asset": "SI",
        "confidentiality": "BAJA",
        "integrity": "ALTA",
        "availability": "ALTA",
        "cid_method": "MATRIZ_RIESGO",
        "weight_confidentiality": 2.0,
        "weight_integrity": 4.0,
        "weight_availability": 4.0,
        "asset_value": 10.0,
        "times_compromised": 0,
        "processes_affected": "PROC-UNSA-04",
        "loss_range": "BAJO",
        "relevance": "OPERATIVO"
    }
]

# -----------------------------------------------------------------------------
# 4. CONSENTIMIENTOS (60 filas, 19 cols)
# -----------------------------------------------------------------------------
NOMBRES_APELLIDOS = [
    ("Valeria Sofía Quispe Mamani", "72849102", "vquispe@unsa.edu.pe", "958123456"),
    ("Carlos Eduardo Mendoza Cornejo", "45192834", "cmendozac@unsa.edu.pe", "959789012"),
    ("Mariana Lucía Zúñiga Paredes", "60194827", "mzunigap@unsa.edu.pe", "954112233"),
    ("Dr. Jorge Alberto Talavera Salas", "41092831", "jtalavera@unsa.edu.pe", "956334455"),
    ("Gabriel Alonso Apaza Huamán", "73918274", "gapazah@unsa.edu.pe", "952445566"),
    ("Claudia Fernanda Condori Ramos", "71829384", "ccondorir@unsa.edu.pe", "951556677"),
    ("Mateo Alejandro Ticona Begazo", "74839201", "mticonab@unsa.edu.pe", "950667788"),
    ("Luciana Beatriz Huanca Ccallo", "72918475", "lhuancac@unsa.edu.pe", "957778899"),
    ("Diego Fernando Cáceres Linares", "46182947", "dcaceresl@unsa.edu.pe", "958889900"),
    ("Andrea Jimena Delgado Pinto", "70928374", "adelgadop@unsa.edu.pe", "959990011"),
    ("Sebastián Rodrigo Flores Medina", "75839281", "sfloresm@unsa.edu.pe", "951112244"),
    ("Camila Patricia Bellido Carpio", "72839485", "cbellidoc@unsa.edu.pe", "952223355"),
    ("Joaquín Emmanuel Vilca Puma", "74928374", "jvilcap@unsa.edu.pe", "953334466"),
    ("Adriana Nicole Valdivia Guillén", "71938475", "avaldiviag@unsa.edu.pe", "954445577"),
    ("Rodrigo Daniel Miranda Chávez", "70839482", "rmirandac@unsa.edu.pe", "955556688"),
    ("Valeria Alejandra Rosas Paz", "73849582", "vrosasp@unsa.edu.pe", "956667799"),
    ("Nicolás Ignacio Tejada Vera", "72948573", "ntejadav@unsa.edu.pe", "957778811"),
    ("Daniela Stephanie Pinto Arispe", "74859683", "dpintoa@unsa.edu.pe", "958889922"),
    ("Álvaro Renato Guillén Llerena", "71948572", "aguillenl@unsa.edu.pe", "959990033"),
    ("María Gracia Vizcarra Zegarra", "75948573", "mvizcarraz@unsa.edu.pe", "951234501"),
]

def build_consents() -> list[dict]:
    consents = []
    base_date = date(2026, 3, 1)

    for i in range(1, 61):
        idx = (i - 1) % len(NOMBRES_APELLIDOS)
        name, dni, email, phone = NOMBRES_APELLIDOS[idx]
        code = f"CONS-2026-UNSA-{i:03d}"

        # Asignar proceso y aviso
        if i % 3 == 1:
            proc = "PROC-UNSA-02"
            notice = "POL-UNSA-BIEN-v2.0"
            purpose = "Tratamiento de datos personales y biométricos para el acceso al Comedor Universitario y control nutricional 2026-B."
            legal_basis = "Consentimiento libre, previo, expreso e informado (art. 12-13 Ley 29733)"
            method = "D"
            status = "O"
        elif i % 3 == 2:
            proc = "PROC-UNSA-03"
            notice = "AVISO-EMPLEO-v1.3"
            purpose = "Intermediación laboral, remisión de postulaciones y cesión de perfil curricular a empresas empleadoras en Bolsa de Trabajo UNSA."
            legal_basis = "Consentimiento libre, previo e informado"
            method = "W"
            status = "O"
        else:
            proc = "PROC-UNSA-04"
            notice = "POL-BIBLIO-UNSA-v3.1"
            purpose = "Préstamo bibliográfico y transferencia internacional de usuario para repositorios de investigación científica."
            legal_basis = "Consentimiento expreso para transferencia internacional"
            method = "D"
            status = "O"

        granted_dt = datetime.combine(base_date + timedelta(days=i % 15), datetime.min.time().replace(hour=8 + (i % 10), minute=15))
        expires_dt = granted_dt + timedelta(days=300)
        revoked_dt = None
        ev_hash = generate_sha256(f"{code}:{dni}:{granted_dt.isoformat()}")
        obs = f"Registro regular semestre 2026-B comensal #{i}."

        # -------------------------------------------------------------
        # SEMBRAR ANOMALÍAS ESPECÍFICAS PARA EVALUAR LAS REGLAS:
        # -------------------------------------------------------------
        if i == 1:
            # FILA 1 OBLIGATORIA: Valeria Sofía Quispe Mamani · DNI-72849102 · POL-UNSA-BIEN-v2.0
            name = "Valeria Sofía Quispe Mamani"
            dni = "72849102"
            email = "vquispe@unsa.edu.pe"
            proc = "PROC-UNSA-02"
            notice = "POL-UNSA-BIEN-v2.0"
            status = "O"
            obs = "Titular estudiante regular. Captura de huella y consentimiento en app móvil institucional."
        elif i == 2:
            # FILA 2 OBLIGATORIA: Carlos Eduardo Mendoza Cornejo · DNI-45192834 · AVISO-EMPLEO-v1.3
            name = "Carlos Eduardo Mendoza Cornejo"
            dni = "45192834"
            email = "cmendozac@unsa.edu.pe"
            proc = "PROC-UNSA-03"
            notice = "AVISO-EMPLEO-v1.3"
            status = "O"
            obs = "Registro web confirmado vía correo institucional."
        elif i == 3:
            # Fila 3: Mariana Lucía Zúñiga Paredes · DNI-60194827 · POL-BIBLIO-UNSA-v3.1 · R
            name = "Mariana Lucía Zúñiga Paredes"
            dni = "60194827"
            status = "R"
            revoked_dt = granted_dt + timedelta(days=30)
            obs = "Titular solicitó revocación de cesión internacional por egreso."
        elif i == 4:
            # Fila 4: Dr. Jorge Alberto Talavera Salas · DNI-41092831 · POL-INVESTIGACION-v1.0 · E
            name = "Dr. Jorge Alberto Talavera Salas"
            dni = "41092831"
            notice = "POL-INVESTIGACION-v1.0"
            proc = "PROC-UNSA-04"
            status = "E"
            expires_dt = granted_dt - timedelta(days=5)  # ya expiró
            obs = "Consentimiento de protocolo de investigación concluido."
        elif i == 5:
            # ANOMALÍA R-001: Finalidad genérica
            purpose = "Fines varios y tratamiento general institucional."
            obs = "Finalidad no especificada adecuadamente."
        elif i == 6:
            # ANOMALÍA R-002: Expirado pero figura Otorgado ('O')
            status = "O"
            expires_dt = granted_dt - timedelta(days=10)
            obs = "Fecha de vencimiento superada sin actualización de estado."
        elif i == 7:
            # ANOMALÍA R-003: Revocado sin fecha ni justificación
            status = "R"
            revoked_dt = None
            obs = ""
        elif i == 8:
            # ANOMALÍA R-004: Hash inválido (no 64 hex)
            status = "O"
            ev_hash = "hash_invalido_corrupto_123"
        elif i == 9:
            # ANOMALÍA R-005: Fechas incoherentes (expires_at < granted_at)
            expires_dt = granted_dt - timedelta(days=20)
        elif i == 10:
            # ANOMALÍA R-006: Aviso de privacidad inexistente
            notice = "AVISO-FANTASMA-v9.9"
        elif i == 11:
            # ANOMALÍA R-007: Menor sin representante acreditado
            obs = "Titular menor de edad de CEPRUNSA escolar."
            name = "Lucas Menor de Edad Sánchez"
            dni = "78912345"
            # No se añade tutor
        elif i == 12:
            # ANOMALÍA R-008: Duplicado contradictorio con Fila 1 (mismo titular, mismo proceso, estado 'N')
            name = "Valeria Sofía Quispe Mamani"
            dni = "72849102"
            proc = "PROC-UNSA-02"
            status = "N"
            obs = "Registro en contradicción con CONS-2026-UNSA-001."
        elif i == 13:
            # ANOMALÍA R-009: Captura web sin IP ni URL
            method = "W"
            obs = "Captura web sin telemetría de red."
        elif i == 14:
            # ANOMALÍA R-010: Biométrico en proceso pero estado N (no otorgado)
            proc = "PROC-UNSA-02"
            purpose = "Tratamiento de datos personales y biométricos dactilares para Comedor."
            status = "N"
        elif i == 15:
            # ANOMALÍA R-011: Casilla premarcada
            obs = "Aceptación registrada mediante casilla premarcada (default_checked=true)."
        elif i == 16:
            # ANOMALÍA R-012: Consentimiento agrupado con términos generales
            obs = "Consentimiento agrupado con términos y condiciones del servicio educativo."
        elif i == 17:
            # ANOMALÍA R-013: Revocación asimétrica
            obs = "Otorgado web, pero revocacion presencial obligatoria con carta notarial."
        elif i == 18:
            # ANOMALÍA R-016: Sobre-consentimiento en Matrícula
            proc = "PROC-UNSA-01"
            notice = "AVISO-MATRICULA-v1.0"
            purpose = "Consentimiento para el registro de asignaturas en matrícula regular."
        elif i == 19:
            # ANOMALÍA R-018: Aviso en estado Borrador
            notice = "POL-BORRADOR-CEPRUNSA-v0.9"

        row = {
            "consent_code": code,
            "data_subject_id": dni,
            "data_subject_name": name,
            "email": email,
            "phone": phone,
            "purpose": purpose,
            "purpose_category": proc,
            "legal_basis": legal_basis,
            "privacy_notice_version": notice,
            "capture_method": method,
            "granted_at": granted_dt.isoformat() if granted_dt else "",
            "expires_at": expires_dt.isoformat() if expires_dt else "",
            "evidence_type": "DIGITAL",
            "ip_address": "190.119.180." + str(10 + (i % 200)) if (i != 13 and method == "W") else ("190.119.180.12" if method == "D" else ""),
            "evidence_url": f"https://bienestar.unsa.edu.pe/evidencia/{code}" if (i != 13 and method == "W") else "",
            "observations": obs,
            "status": status,
            "evidence_file_name": f"{code}_evidencia.pdf",
            "evidence_hash": ev_hash,
        }
        consents.append(row)

    return consents

def run_generation():
    print("=== GENERANDO DATASET SINTÉTICO UNSA ===")
    # 1. Guardar documentos Markdown
    for doc in DOCUMENTS_DATA:
        code = doc["code"]
        md_path = os.path.join(DOCS_DIR, f"{code}.md")
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(doc["content_md"])
        print(f"✓ Guardado documento MD: {md_path}")

    # 2. Exportar plantillas XLSX
    docs_clean = [{k: v for k, v in d.items() if k != "content_md"} for d in DOCUMENTS_DATA]
    doc_xlsx_path = os.path.join(XLSX_DIR, "unsa_documents.xlsx")
    export_template_xlsx("document", docs_clean, doc_xlsx_path)
    print(f"✓ Generado XLSX: {doc_xlsx_path} ({len(docs_clean)} registros)")

    proc_clean = [{k: v for k, v in p.items() if k not in ("requires_consent",)} for p in PROCESSES_DATA]
    proc_xlsx_path = os.path.join(XLSX_DIR, "unsa_processes.xlsx")
    export_template_xlsx("process", proc_clean, proc_xlsx_path)
    print(f"✓ Generado XLSX: {proc_xlsx_path} ({len(proc_clean)} registros)")

    asset_xlsx_path = os.path.join(XLSX_DIR, "unsa_assets.xlsx")
    export_template_xlsx("asset", ASSETS_DATA, asset_xlsx_path)
    print(f"✓ Generado XLSX: {asset_xlsx_path} ({len(ASSETS_DATA)} registros)")

    consents_data = build_consents()
    consent_xlsx_path = os.path.join(XLSX_DIR, "unsa_consents.xlsx")
    export_template_xlsx("consent", consents_data, consent_xlsx_path)
    print(f"✓ Generado XLSX: {consent_xlsx_path} ({len(consents_data)} registros)")

    # 3. Poblar SQLite en audicode/data/app.db
    print("\n=== POBLANDO BASE SQLITE LOCAL (app.db) ===")
    backend = LocalSQLiteBackend()

    for d in DOCUMENTS_DATA:
        backend.upsert_document(d)
        # Partir en fragmentos para FTS5
        fragments = []
        for line in d["content_md"].split("\n## "):
            sec_title = line.split("\n")[0].strip("# ")
            fragments.append({"section_title": sec_title, "fragment_text": line})
        backend.index_doc_fragments(d["code"], fragments)

    for p in PROCESSES_DATA:
        backend.upsert_process(p)

    for a in ASSETS_DATA:
        backend.upsert_asset(a)

    for c in consents_data:
        backend.upsert_consent(c)
        backend.add_history_entry(
            consent_code=c["consent_code"],
            action="seed:initial_load",
            actor="sistema",
            details="Carga de semilla sintética UNSA 2026-B."
        )

    print(f"✓ Poblada base SQLite en: {backend.db_path}")
    print("✓ Dataset UNSA generado y persistido con éxito.")

if __name__ == "__main__":
    run_generation()
