"""In-memory state store, JSON persistence fallback, and asset CID helpers."""

import json
import os
from typing import Any, Dict, List

from app.config import settings


def apply_asset_appraisal(
    asset: Dict[str, Any],
    *,
    default_level: float = 2.0,
    respect_method: bool = False,
) -> None:
    """Compute and attach ``cid_score`` and ``appraisal_band`` onto an asset dict."""
    c_val = float((asset.get("confidentiality") if respect_method else asset.get("confidentiality") or default_level) or default_level)
    i_val = float((asset.get("integrity") if respect_method else asset.get("integrity") or default_level) or default_level)
    d_val = float((asset.get("availability") if respect_method else asset.get("availability") or default_level) or default_level)
    if respect_method and asset.get("cid_method", "A") == "M":
        score = max(c_val, i_val, d_val)
    elif respect_method:
        score = round((c_val + i_val + d_val) / 3.0, 1) if (c_val or i_val or d_val) else 0.0
    else:
        score = round((c_val + i_val + d_val) / 3.0, 1)
    asset["cid_score"] = score
    if score >= 3.51:
        asset["appraisal_band"] = "EXTREMO"
    elif score >= 2.76:
        asset["appraisal_band"] = "ALTO"
    elif score >= 2.01:
        asset["appraisal_band"] = "MEDIO"
    elif (not respect_method) or score > 0:
        asset["appraisal_band"] = "BAJO"


def _load_prod_data() -> Dict[str, Any]:
    if not os.path.exists(settings.DUMP_FILE):
        return {}
    try:
        with open(settings.DUMP_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print("Warning: could not load production_dump.json:", e)
        return {}


def _default_processes() -> List[Dict[str, Any]]:
    return [
        {
            "id": 1,
            "code": "PROC-UNSA-01",
            "name": "Matrícula y Registro Académico de Pregrado",
            "type": "O",
            "area": "Dirección Universitaria de Asuntos Académicos",
            "responsible": "Mg. Carmen Rosa Huamán",
            "objective": "Garantizar la matrícula legal de los estudiantes según la Ley Universitaria 30220.",
            "legal_basis": "Obligación Legal (Ley N° 30220)",
            "requires_consent": False,
            "status": "A",
        },
        {
            "id": 2,
            "code": "PROC-UNSA-02",
            "name": "Acceso al Comedor Universitario y Bienestar",
            "type": "O",
            "area": "Oficina de Bienestar Universitario",
            "responsible": "Lic. Roberto Carlos Vizcarra",
            "objective": "Control nutricional y asignación de raciones alimentarias mediante biometría dactilar.",
            "legal_basis": "Consentimiento Explícito (ISO 27701 7.2.2)",
            "requires_consent": True,
            "status": "A",
        },
        {
            "id": 3,
            "code": "PROC-UNSA-03",
            "name": "Bolsa de Trabajo y Empleabilidad",
            "type": "O",
            "area": "Dirección de Relaciones con el Medio Social",
            "responsible": "Dra. Patricia Morales del Carpio",
            "objective": "Vincular egresados y estudiantes con oportunidades de empleo en el sector privado.",
            "legal_basis": "Consentimiento Libre (ISO 27701 7.2.2)",
            "requires_consent": True,
            "status": "A",
        },
        {
            "id": 4,
            "code": "PROC-UNSA-04",
            "name": "Biblioteca Digital y Repositorio Institucional",
            "type": "S",
            "area": "Dirección de Bibliotecas",
            "responsible": "Lic. Mario Vargas Delgado",
            "objective": "Gestión de préstamos bibliográficos físicos y acceso a bases de datos científicas internacionales.",
            "legal_basis": "Consentimiento Informado / Interés Legítimo",
            "requires_consent": True,
            "status": "A",
        },
        {
            "id": 5,
            "code": "PROC-UNSA-05",
            "name": "Gestión y Gobierno de la Seguridad y Privacidad (SGSI / PIMS)",
            "type": "E",
            "area": "Rectorado / Comité de Privacidad",
            "responsible": "DPO / Equipo Auditor B7",
            "objective": "Gobernanza institucional del SGSI bajo ISO 27001 e ISO 27701.",
            "legal_basis": "Obligación Legal e Interés Legítimo",
            "requires_consent": False,
            "status": "A",
        },
    ]


def _default_documents() -> List[Dict[str, Any]]:
    return [
        {
            "id": 1,
            "code": "POL-SGSI-UNSA-001",
            "name": "Política General de Seguridad de la Información (SGSI)",
            "category": "Política",
            "current_version": "2.0",
            "status": "V",
            "responsible": "DPO / Comité de Seguridad UNSA",
            "scope": "Toda la Universidad Nacional de San Agustín",
            "file": "/media/documents/POL-SGSI-UNSA-001.docx",
            "filename": "POL-SGSI-UNSA-001.docx",
            "size_kb": 37.5,
            "created_at": "2026-01-15T10:00:00Z",
            "updated_at": "2026-03-20T14:30:00Z",
            "related_documents": [],
        },
        {
            "id": 2,
            "code": "POL-PIMS-UNSA-002",
            "name": "Política de Privacidad y Protección de Datos Personales (PIMS)",
            "category": "Política",
            "current_version": "1.2",
            "status": "V",
            "responsible": "Oficial de Protección de Datos (DPO)",
            "scope": "Estudiantes, Docentes, Administrativos y Egresados",
            "file": "/media/documents/POL-PIMS-UNSA-002.docx",
            "filename": "POL-PIMS-UNSA-002.docx",
            "size_kb": 37.5,
            "created_at": "2026-02-01T09:00:00Z",
            "updated_at": "2026-03-15T11:00:00Z",
            "related_documents": [1],
        },
        {
            "id": 3,
            "code": "MAN-CONSENT-UNSA-003",
            "name": "Manual y Guía de Gestión de Consentimientos y Derechos ARCO",
            "category": "Manual",
            "current_version": "1.0",
            "status": "V",
            "responsible": "Mesa de Partes / Equipo Auditor B7",
            "scope": "Direcciones académicas y administrativas",
            "file": "/media/documents/MAN-CONSENT-UNSA-003.docx",
            "filename": "MAN-CONSENT-UNSA-003.docx",
            "size_kb": 37.6,
            "created_at": "2026-02-10T08:30:00Z",
            "updated_at": "2026-02-10T08:30:00Z",
            "related_documents": [2],
        },
        {
            "id": 4,
            "code": "SOA-UNSA-001",
            "name": "Declaración de Aplicabilidad Integrada (SOA ISO 27001 + ISO 27701)",
            "category": "Registro",
            "current_version": "3.0",
            "status": "V",
            "responsible": "Comité de Seguridad y Privacidad",
            "scope": "Alcance institucional Arequipa (Campus Central e Ingenierías)",
            "file": "/media/documents/SOA-UNSA-001.docx",
            "filename": "SOA-UNSA-001.docx",
            "size_kb": 37.5,
            "created_at": "2026-01-05T12:00:00Z",
            "updated_at": "2026-03-25T16:00:00Z",
            "related_documents": [1, 2],
        },
        {
            "id": 5,
            "code": "PRO-ARCO-UNSA-001",
            "name": "Procedimiento de Atención de Solicitudes ARCO-P y Portabilidad",
            "category": "Procedimiento",
            "current_version": "1.1",
            "status": "V",
            "responsible": "Secretaría General / DPO",
            "scope": "Titulares de datos personales de la UNSA",
            "file": "/media/documents/PRO-ARCO-UNSA-001.docx",
            "filename": "PRO-ARCO-UNSA-001.docx",
            "size_kb": 37.6,
            "created_at": "2026-02-18T10:00:00Z",
            "updated_at": "2026-03-12T15:00:00Z",
            "related_documents": [2, 3],
        },
    ]


def _default_assets() -> List[Dict[str, Any]]:
    return [
        {
            "id": 1,
            "code": "ACT-UNSA-001",
            "legacy_code": "SGA-PRE-01",
            "name": "Sistema de Gestión Académica y Matrícula (SGA-UNSA)",
            "category": "Software",
            "classification": "Confidencial",
            "process": 1,
            "process_name": "Matrícula y Registro Académico de Pregrado",
            "owner": "Dirección Universitaria de Asuntos Académicos",
            "custodians": "DUIT - Área de Desarrollo de Software",
            "location": "Centro de Cómputo Principal - Pabellón Central",
            "is_data_asset": True,
            "usage_frequency": "Diario",
            "confidentiality": 3,
            "integrity": 3,
            "availability": 1,
            "cid_method": "A",
            "cid_score": 2.3,
            "appraisal_band": "MEDIO",
            "weight_confidentiality": 1.0,
            "weight_integrity": 1.0,
            "weight_availability": 1.0,
            "created_at": "2026-01-10T08:00:00Z",
        },
        {
            "id": 2,
            "code": "ACT-UNSA-002",
            "legacy_code": "BIO-COM-01",
            "name": "Base de Datos Biométrica del Comedor Universitario",
            "category": "Datos Personales Sensibles",
            "classification": "Secreto / Altamente Confidencial",
            "process": 2,
            "process_name": "Acceso al Comedor Universitario y Bienestar",
            "owner": "Oficina de Bienestar Universitario",
            "custodians": "Servicio de Nutrición y DUIT",
            "location": "Servidor Local Comedor Área de Ingenierías",
            "is_data_asset": True,
            "usage_frequency": "Diario",
            "confidentiality": 4,
            "integrity": 3,
            "availability": 2,
            "cid_method": "A",
            "cid_score": 3.0,
            "appraisal_band": "ALTO",
            "weight_confidentiality": 1.0,
            "weight_integrity": 1.0,
            "weight_availability": 1.0,
            "created_at": "2026-02-15T09:30:00Z",
        },
        {
            "id": 3,
            "code": "ACT-UNSA-003",
            "legacy_code": "SRV-DC-01",
            "name": "Cluster de Servidores Centrales y Virtualización (Data Center)",
            "category": "Hardware / Infraestructura",
            "classification": "Restringido",
            "process": 1,
            "process_name": "Infraestructura TI y Telecomunicaciones",
            "owner": "Dirección Universitaria de Informática y Telecomunicaciones",
            "custodians": "Administradores de Servidores DUIT",
            "location": "Data Center Principal - Campus Área Sociales",
            "is_data_asset": False,
            "usage_frequency": "Continuo 24/7",
            "confidentiality": 3,
            "integrity": 4,
            "availability": 4,
            "cid_method": "A",
            "cid_score": 3.7,
            "appraisal_band": "EXTREMO",
            "weight_confidentiality": 1.0,
            "weight_integrity": 1.0,
            "weight_availability": 1.0,
            "created_at": "2025-11-20T10:00:00Z",
        },
        {
            "id": 4,
            "code": "ACT-UNSA-004",
            "legacy_code": "CLOUD-MOODLE",
            "name": "Plataforma Virtual Institucional Aula Virtual UNSA (Moodle)",
            "category": "Cloud / SaaS",
            "classification": "Uso Interno",
            "process": 1,
            "process_name": "Gestión de la Enseñanza y Aprendizaje Virtual",
            "owner": "Unidad de Virtualización Académica",
            "custodians": "Soporte Cloud AWS / DUIT",
            "location": "Cloud AWS Región us-east-1",
            "is_data_asset": True,
            "usage_frequency": "Diario",
            "confidentiality": 2,
            "integrity": 3,
            "availability": 3,
            "cid_method": "A",
            "cid_score": 2.7,
            "appraisal_band": "MEDIO",
            "weight_confidentiality": 1.0,
            "weight_integrity": 1.0,
            "weight_availability": 1.0,
            "created_at": "2026-01-05T07:00:00Z",
        },
        {
            "id": 5,
            "code": "ACT-UNSA-005",
            "legacy_code": "PIMS-LEDGER",
            "name": "Registro Central de Consentimientos y Solicitudes ARCO-P (GESTITEL Ledger)",
            "category": "Base de Datos PIMS",
            "classification": "Confidencial",
            "process": 2,
            "process_name": "Gestión de Privacidad y Consentimientos",
            "owner": "Oficial de Protección de Datos (DPO)",
            "custodians": "Equipo Auditor B7 / DUIT",
            "location": "PostgreSQL Servidor Seguro PIMS",
            "is_data_asset": True,
            "usage_frequency": "Diario",
            "confidentiality": 3,
            "integrity": 3,
            "availability": 3,
            "cid_method": "A",
            "cid_score": 3.0,
            "appraisal_band": "ALTO",
            "weight_confidentiality": 1.0,
            "weight_integrity": 1.0,
            "weight_availability": 1.0,
            "created_at": "2026-03-10T11:00:00Z",
        },
    ]


def _default_user_profile() -> Dict[str, Any]:
    return {
        "id": 1,
        "username": "grupob7",
        "name": "grupob7",
        "first_name": "Grupo",
        "last_name": "B7",
        "email": "grupob7@unsa.edu.com",
        "tenant": "unsa",
        "role": "admin",
        "role_name": "Oficial de Seguridad SGSI / PIMS",
        "is_platform_admin": True,
        "platform_role": "admin",
        "must_change_password": False,
        "permissions": [
            {"modulo": "Consentimientos", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Documentos", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Gestión Documental", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Procesos", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Inventario de activos", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Matriz de brecha", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Metodología", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Riesgos (DPIIA)", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Solicitudes ARCO-P", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Auditorías", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Incidentes", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Capacitaciones", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Seguridad", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Usuarios y Roles", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Configuración del Sistema", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "Capacitaciones (Ponente)", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
            {"modulo": "EIPD (Datos Personales)", "ver": True, "crear": True, "editar": True, "eliminar": True, "aprobar": True},
        ],
    }


class AppState:
    """Shared mutable application state when operating in memory or DB-synced mode."""

    def __init__(self) -> None:
        self.prod_data: Dict[str, Any] = _load_prod_data()
        self.consents_db: List[Dict[str, Any]] = []
        self.load_consents()
        self.processes_db: List[Dict[str, Any]] = _default_processes()
        self.documents_db: List[Dict[str, Any]] = _default_documents()
        self.assets_db: List[Dict[str, Any]] = _default_assets()

        self.evaluation_matrices_db: List[Dict[str, Any]] = self.prod_data.get("evaluation_matrices", {}).get("data", {}).get("results", []) or [
            {"id": 3, "name": "Matriz 3x3", "usage": "A", "dimension": 3, "description": "Matriz simplificada", "status": "I"},
            {"id": 2, "name": "Matriz 4x4", "usage": "A", "dimension": 4, "description": "Matriz balanceada", "status": "A"},
            {"id": 1, "name": "Matriz 5x5", "usage": "A", "dimension": 5, "description": "Matriz granular", "status": "I"},
        ]
        self.appraisal_ranges_db: List[Dict[str, Any]] = self.prod_data.get("appraisal_ranges", {}).get("data", {}).get("results", []) or [
            {"id": 1, "name": "EXTREMO", "min_value": "3.51", "max_value": "4.00", "color_code": "#FF0000", "color": "#FF0000"},
            {"id": 2, "name": "ALTO", "min_value": "2.76", "max_value": "3.50", "color_code": "#FFC000", "color": "#FFC000"},
            {"id": 3, "name": "MEDIO", "min_value": "2.01", "max_value": "2.75", "color_code": "#FFFF00", "color": "#FFFF00"},
            {"id": 4, "name": "BAJO", "min_value": "1.00", "max_value": "2.00", "color_code": "#00B050", "color": "#00B050"},
        ]
        self.gap_requirements_db: List[Dict[str, Any]] = self.prod_data.get("gap_requirements", {}).get("data", {}).get("results", [])
        self.annex_a_assessments_db: List[Dict[str, Any]] = self.prod_data.get("annex_a_assessments", {}).get("data", {}).get("results", [])
        self.annex_a_controls_db: List[Dict[str, Any]] = self.prod_data.get("annex_a_controls", {}).get("data", {}).get("results", [])
        self.audits_db: List[Dict[str, Any]] = self.prod_data.get("audits", {}).get("data", {}).get("results", [])
        self.incidents_db: List[Dict[str, Any]] = self.prod_data.get("incidents", {}).get("data", {}).get("results", [])
        self.arcop_db: List[Dict[str, Any]] = self.prod_data.get("arcop", {}).get("data", {}).get("results", [])
        self.current_user_profile: Dict[str, Any] = _default_user_profile()
        self.dashboard_targets_db: List[Dict[str, Any]] = [
            {"id": 1, "key": "cobertura_riesgos", "target": 100, "warning": 90, "domain": "Riesgo"},
            {"id": 2, "key": "cumplimiento_global", "target": 80, "warning": 60, "domain": "Cumplimiento"},
            {"id": 3, "key": "plazo_arcop", "target": 100, "warning": 95, "domain": "Privacidad"},
        ]
        self.catalogs_db: List[Dict[str, Any]] = [
            {"id": 1, "code": "CAT-CID", "name": "Criterios CID", "items_count": 4},
            {"id": 2, "code": "CAT-VULN", "name": "Vulnerabilidades", "items_count": 8},
            {"id": 3, "code": "CAT-AMEN", "name": "Amenazas", "items_count": 10},
        ]
        self.catalog_items_db: List[Dict[str, Any]] = [
            {"id": 1, "catalog": 1, "code": "CID-C", "name": "Confidencialidad", "status": "A"},
            {"id": 2, "catalog": 1, "code": "CID-I", "name": "Integridad", "status": "A"},
            {"id": 3, "catalog": 1, "code": "CID-D", "name": "Disponibilidad", "status": "A"},
        ]
        self.risk_periods_db: List[Dict[str, Any]] = [
            {"id": 1, "name": "Periodo inicial", "status": "O", "is_active": True, "is_locked": False, "start_date": "2026-01-01", "end_date": "2026-12-31"},
        ]
        self.risk_evaluations_db: List[Dict[str, Any]] = [
            {
                "id": 1,
                "period": 1,
                "asset": 1,
                "threat": "Acceso no autorizado",
                "vulnerability": "Contraseñas débiles",
                "probability": 2,
                "impact": 3,
                "inherent_risk": 6,
                "inherent_level": "Alto",
                "treatment_type": "Mitigar",
                "status": "P",
            },
        ]
        self.trainings_db: List[Dict[str, Any]] = [
            {
                "id": 1,
                "title": "Capacitación en Seguridad de la Información y PIMS (ISO 27001 / ISO 27701)",
                "description": "Inducción obligatoria para el personal docente y administrativo de la UNSA.",
                "instructor": "DPO / Equipo Auditor B7",
                "duration_hours": 4,
                "status": "Completada",
                "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
                "created_at": "2026-03-01T09:00:00Z",
            },
        ]

    def load_consents(self) -> None:
        if os.path.exists(settings.CONSENTS_FILE):
            try:
                with open(settings.CONSENTS_FILE, "r", encoding="utf-8") as f:
                    self.consents_db = json.load(f)
            except Exception as e:
                print("Error loading consents:", e)

    def save_consents(self) -> None:
        try:
            with open(settings.CONSENTS_FILE, "w", encoding="utf-8") as f:
                json.dump(self.consents_db, f, indent=2, ensure_ascii=False, default=str)
        except Exception as e:
            print("Error saving consents:", e)


state = AppState()
