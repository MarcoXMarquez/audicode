"""
Consent Engine Schemas
Pydantic data models for the 4 consent sections, processes, assets, documents,
findings, determinations, and audit verdicts.
"""
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field

class TitularData(BaseModel):
    data_subject_id: str = Field(..., description="DNI, Carnet de Extranjería o Identificador del Titular")
    data_subject_name: str = Field(..., description="Nombre completo del Titular")
    email: Optional[str] = None
    phone: Optional[str] = None
    is_minor: bool = False
    representative_name: Optional[str] = None
    representative_dni: Optional[str] = None

class TratamientoData(BaseModel):
    process_code: Optional[str] = None
    purpose: str = Field(..., description="Finalidad explícita del tratamiento")
    purpose_category: Optional[str] = None
    legal_basis: Optional[str] = Field(None, description="Base legal (ej. Consentimiento expreso, Obligación legal, Contrato)")
    privacy_notice_version: str = Field(..., description="Código o versión del Aviso/Política de Privacidad aplicable")

class EvidenciaData(BaseModel):
    capture_method: str = Field("D", description="D=Digital, W=Web, P=Presencial/Papel")
    evidence_type: str = Field("DIGITAL", description="Tipo de evidencia")
    evidence_hash: Optional[str] = Field(None, description="Hash SHA-256 de 64 caracteres de la evidencia")
    evidence_file_name: Optional[str] = None
    evidence_url: Optional[str] = None
    ip_address: Optional[str] = None
    granted_at: Optional[str] = None
    expires_at: Optional[str] = None
    revoked_at: Optional[str] = None
    status: str = Field("O", description="O=Otorgado, N=No otorgado, R=Revocado, E=Expirado")

class HistorialEntry(BaseModel):
    id: Optional[int] = None
    consent_code: str
    action: str
    actor: str = "sistema"
    details: Optional[str] = None
    timestamp: str

class ConsentRecord(BaseModel):
    consent_code: str
    titular: TitularData
    tratamiento: TratamientoData
    evidencia: EvidenciaData
    observations: Optional[str] = None
    history: List[HistorialEntry] = []

    def to_template_row(self) -> Dict[str, Any]:
        """Converts to official 19-column GESTITEL consent template row."""
        return {
            "consent_code": self.consent_code,
            "data_subject_id": self.titular.data_subject_id,
            "data_subject_name": self.titular.data_subject_name,
            "email": self.titular.email or "",
            "phone": self.titular.phone or "",
            "purpose": self.tratamiento.purpose,
            "purpose_category": self.tratamiento.purpose_category or "",
            "legal_basis": self.tratamiento.legal_basis or "",
            "privacy_notice_version": self.tratamiento.privacy_notice_version,
            "capture_method": self.evidencia.capture_method,
            "granted_at": self.evidencia.granted_at or "",
            "expires_at": self.evidencia.expires_at or "",
            "evidence_type": self.evidencia.evidence_type,
            "ip_address": self.evidencia.ip_address or "",
            "evidence_url": self.evidencia.evidence_url or "",
            "observations": self.observations or "",
            "status": self.evidencia.status,
            "evidence_file_name": self.evidencia.evidence_file_name or "",
            "evidence_hash": self.evidencia.evidence_hash or "",
        }

class ProcessRecord(BaseModel):
    code: str
    name: str
    type: str
    area: str
    responsible: str
    objective: str
    status: str = "A"
    requires_consent: Optional[bool] = None
    legal_basis: Optional[str] = None

class AssetRecord(BaseModel):
    process: str
    name: str
    description: Optional[str] = None
    owner: Optional[str] = None
    custodians: Optional[str] = None
    location: Optional[str] = None
    category: Optional[str] = None
    classification: Optional[str] = None
    usage_frequency: Optional[str] = None
    is_data_asset: bool = True
    confidentiality: Optional[str] = None
    integrity: Optional[str] = None
    availability: Optional[str] = None
    cid_method: Optional[str] = None
    weight_confidentiality: Optional[float] = None
    weight_integrity: Optional[float] = None
    weight_availability: Optional[float] = None
    asset_value: Optional[float] = None
    times_compromised: Optional[int] = 0
    processes_affected: Optional[str] = None
    loss_range: Optional[str] = None
    relevance: Optional[str] = None

class DocumentRecord(BaseModel):
    code: str
    current_version: str
    name: str
    category: str
    status: str = "A"
    responsible: str
    approved_at: Optional[str] = None
    content_md: Optional[str] = None
    clauses: Optional[Dict[str, Any]] = None

class Finding(BaseModel):
    rule_id: str
    severity: str = "WARNING"  # ERROR, WARNING, INFO
    message: str
    target_code: Optional[str] = None
    details: Optional[Dict[str, Any]] = None

class AuditVerdict(BaseModel):
    status: str  # CONFORME, OBSERVADO, BLOQUEADO
    findings: List[Finding] = []
    score: float = 100.0
    summary: str = ""
    elapsed_ms: float = 0.0

class ProcessDetermination(BaseModel):
    process_code: str
    process_name: str
    requires_consent: bool
    legal_basis: str
    law_article: str
    citation: str
    classification: str
    rationale: str
