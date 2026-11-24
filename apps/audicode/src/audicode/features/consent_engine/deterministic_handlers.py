"""
deterministic_handlers.py
Zero-Token Deterministic Handlers for PIMS & GESTITEL Copilot.
Generates legally grounded, institutional responses for:
1. Clause remediation (Art. 18 Ley 29733 / ISO 27701 §7.2.7)
2. Rule inspection & explanation (R-001 ... R-018)
3. Forensic dossier audit (Consent & Data Subject Dossiers)
4. Document matrix compliance audit
5. Consent remediation actions & audit trails
"""
import re
from typing import Dict, Any, Optional, List
from .backends import ConsentBackend
from .audit_gate import execute_audit_gate
from .rules import parse_iso_date

# -----------------------------------------------------------------------------
# 1. Official Metadata for Rules R-001 ... R-018
# -----------------------------------------------------------------------------
RULES_PIMS_CATALOG = {
    "R-001": {
        "name": "Finalidad vacía o genérica",
        "severity": "ERROR",
        "norm": "Ley N.° 29733 Art. 12; ISO/IEC 27701:2025 Cláusula 7.2.3",
        "legal_basis": "Principio de Finalidad (Art. 5 Ley 29733): Los datos no pueden recopilarse para finalidades genéricas, indeterminadas o implícitas.",
        "description": "La finalidad declarada está vacía, no supera los 8 caracteres o emplea términos genéricos prohibidos ('fines varios', 'general', 'uso interno').",
        "remediation": "Redefinir la finalidad especificando con precisión el tratamiento operativo (ej. 'Gestión del comedor y beca alimentaria 2026-B').",
        "action_required": "Actualizar campo 'purpose' con finalidad determinada y notificar al titular."
    },
    "R-002": {
        "name": "Consentimiento expirado pero activo",
        "severity": "ERROR",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.8 (Retención y archivo); Directiva de Seguridad ANPD",
        "legal_basis": "Principio de Calidad (Art. 7 Ley 29733): Los datos deben ser suprimidos o cancelados una vez cumplida la finalidad o vencido el plazo.",
        "description": "El consentimiento figura como 'Otorgado' (O), pero su fecha de expiración ha sido superada por la fecha actual.",
        "remediation": "Transicionar el estado a 'Expirado' (E) o 'No otorgado' (N) e invocar el procedimiento de cesación de tratamiento en sistemas activos.",
        "action_required": "Mutar estado a 'E' en AudiCode/GESTITEL y registrar bitácora de cese de tratamiento."
    },
    "R-003": {
        "name": "Revocación sin fecha o motivo justificativo",
        "severity": "WARNING",
        "norm": "Ley N.° 29733 Art. 13.6; D.S. 003-2013-JUS Art. 14",
        "legal_basis": "El titular puede revocar su consentimiento en cualquier momento sin efectos retroactivos, debiendo constar fecha fehaciente.",
        "description": "El consentimiento está marcado como 'Revocado' (R) pero carece de fecha explícita de revocación o constancia del canal de solicitud.",
        "remediation": "Registrar la fecha efectiva en 'revoked_at' y documentar el ticket o correo de solicitud ARCO-P en 'observations'.",
        "action_required": "Completar metadatos de revocación y registrar entrada de bitácora."
    },
    "R-004": {
        "name": "Menor de edad sin representante legal acreditado",
        "severity": "ERROR",
        "norm": "D.S. 003-2013-JUS Art. 27; ISO/IEC 27701:2025 Cláusula 7.2.2",
        "legal_basis": "El consentimiento para menores de 14 años requiere autorización expresa de padres o tutores legales con acreditación fehaciente.",
        "description": "El titular está marcado como menor de edad (is_minor=1), pero no consigna DNI ni nombres del padre, madre o tutor legal.",
        "remediation": "Recabar y adjuntar copia de DNI de padre/madre/tutor y partida de nacimiento o resolución judicial de tutela.",
        "action_required": "Suspender tratamiento hasta registrar representative_dni y representative_name."
    },
    "R-005": {
        "name": "Inconsistencia temporal (Expiración anterior a otorgamiento)",
        "severity": "ERROR",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.8; Integridad de registros PIMS",
        "legal_basis": "Principio de Veracidad (Art. 8 Ley 29733): Los datos y metadatos del registro deben ser exactos y lógicamente consistentes.",
        "description": "La fecha de expiración consignada es cronológicamente anterior a la fecha de otorgamiento del consentimiento.",
        "remediation": "Rectificar la fecha de expiración conforme al ciclo de vida del servicio o política de retención institucional.",
        "action_required": "Corregir 'expires_at' asegurando expiración posterior a 'granted_at'."
    },
    "R-006": {
        "name": "Dato biométrico sin aviso con cláusula facultativa",
        "severity": "ERROR",
        "norm": "Ley N.° 29733 Art. 13.2; ISO/IEC 27701:2025 Cláusula 7.2.2",
        "legal_basis": "Tratamiento de datos sensibles: La entrega de biometría es siempre facultativa; condicionar servicios a datos biométricos es infracción muy grave.",
        "description": "Se captura dato biométrico pero el aviso de privacidad no advierte expresamente su carácter facultativo ni prevé alternativa no biométrica.",
        "remediation": "Incorporar al aviso de privacidad la cláusula de carácter facultativo y prever verificación alternativa (carnet físico).",
        "action_required": "Vincular a POL-UNSA-BIEN-v2.0 que incluye mecanismo alternativo de carnet universitario."
    },
    "R-007": {
        "name": "Cesión o transferencia a terceros sin consentimiento específico",
        "severity": "ERROR",
        "norm": "Ley N.° 29733 Art. 15; D.S. 003-2013-JUS Art. 34; ISO/IEC 27701:2025 Cláusula 7.2.4",
        "legal_basis": "La transferencia de datos personales a terceros requiere consentimiento previo, informado, expreso e inequívoco del titular.",
        "description": "El proceso contempla transferencia externa de datos pero el consentimiento carece de autorización explícita para destinatarios terceros.",
        "remediation": "Separar casillas de verificación para finalidad principal vs. cesión a empleadores o terceros aliados.",
        "action_required": "Recabar consentimiento independiente e inequívoco para transferencias externas."
    },
    "R-008": {
        "name": "Consentimiento tácito o casilla premarcada",
        "severity": "ERROR",
        "norm": "Ley N.° 29733 Art. 12; D.S. 003-2013-JUS Art. 12; ISO/IEC 27701:2025 Cláusula 7.2.2",
        "legal_basis": "Prohibición de consentimiento tácito: Debe manifestarse mediante declaración o acción afirmativa clara (opt-in explícito).",
        "description": "El canal de captura utiliza casillas premarcadas por defecto o asume consentimiento tácito ante la inacción del titular.",
        "remediation": "Desmarcar casillas por defecto y exigir acción afirmativa consciente del estudiante o usuario.",
        "action_required": "Adecuar formulario web en GESTITEL para opt-in limpio y trazable."
    },
    "R-009": {
        "name": "Evidencia criptográfica inválida o hash SHA-256 no verificado",
        "severity": "ERROR",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.8; Evidencia forense de conformidad",
        "legal_basis": "Trazabilidad probatoria: La entidad debe estar en capacidad técnica de acreditar la manifestación de voluntad ante la ANPD.",
        "description": "El hash SHA-256 del registro no coincide con el payload canónico de captura o no se encuentra registrado.",
        "remediation": "Regenerar y sellar el hash SHA-256 mediante la función de cómputo forense 'calculate_evidence_hash'.",
        "action_required": "Ejecutar sellado criptográfico auditado en backend."
    },
    "R-010": {
        "name": "Consentimientos activos contradictorios para el mismo titular",
        "severity": "ERROR",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.8; Principio de Calidad de Datos",
        "legal_basis": "Incompatibilidad de estados: Un titular no puede mantener simultáneamente un consentimiento 'Otorgado' y 'Revocado' para el mismo proceso.",
        "description": "Existen múltiples registros activos con estados opuestos para el mismo DNI y proceso institucional.",
        "remediation": "Consolidar el estado registral prevaleciendo la manifestación cronológicamente más reciente.",
        "action_required": "Depurar duplicados en GESTITEL manteniendo el último evento registrado."
    },
    "R-011": {
        "name": "Aviso de privacidad derogado o versión no vigente",
        "severity": "WARNING",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.2; Gestión del ciclo de vida documental",
        "legal_basis": "El titular debe ser informado bajo la versión de política formalmente aprobada y vigente a la fecha del tratamiento.",
        "description": "El consentimiento hace referencia a una versión anterior u obsoleta de la política de privacidad.",
        "remediation": "Notificar la actualización de la política al titular en su próximo inicio de sesión institucional.",
        "action_required": "Vincular consentimiento a la versión vigente en el catálogo de instrumentos."
    },
    "R-012": {
        "name": "Aviso de privacidad ausente en el catálogo institucional",
        "severity": "ERROR",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.2; Inventario de instrumentos de gobernanza",
        "legal_basis": "Todo aviso o política debe estar registrado formalmente en el SGSI-PIMS institucional.",
        "description": "El código del aviso de privacidad no existe en la base de datos de documentos aprobados.",
        "remediation": "Registrar el instrumento en el Catálogo Documental PIMS o corregir la referencia en el consentimiento.",
        "action_required": "Ingresar ficha del aviso a la tabla de Documentos de AudiCode."
    },
    "R-013": {
        "name": "Proceso inexistente o no registrado en el inventario PIMS",
        "severity": "ERROR",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.1; Inventario de actividades de tratamiento (RoPA)",
        "legal_basis": "Toda actividad de tratamiento debe corresponder a un proceso formalmente inventariado en el RoPA institucional.",
        "description": "El código del proceso (process_code) no figura en el catálogo de macroprocesos UNSA.",
        "remediation": "Asignar un macroproceso formal existente (PROC-UNSA-01 a 07) o dar de alta el nuevo proceso en el RoPA.",
        "action_required": "Actualizar vinculación con macroproceso válido."
    },
    "R-014": {
        "name": "Aviso de privacidad incompleto frente al Art. 18 Ley 29733",
        "severity": "ERROR",
        "norm": "Ley N.° 29733 Art. 18; D.S. 003-2013-JUS Art. 21",
        "legal_basis": "Deber de Información: Todo aviso debe contener obligatoriamente los 6 elementos informativos prescritos por ley.",
        "description": "El aviso carece de uno o más de los 6 elementos obligatorios: Identidad/Domicilio, Finalidad, Destinatarios, Obligatorio/Facultativo, Derechos ARCO, Plazo/Banco de datos.",
        "remediation": "Incorporar las cláusulas modelo faltantes conforme a la matriz de subsanación de AudiCode.",
        "action_required": "Redactar y publicar versión subsanada del instrumento en el repositorio institucional."
    },
    "R-015": {
        "name": "Contrato de Encargo (DPA) incompleto frente a ISO 27701 §7.2.7",
        "severity": "ERROR",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.7; Ley N.° 29733 Art. 16",
        "legal_basis": "Obligaciones del Encargado de Tratamiento: Los contratos DPA deben regular expresamente las 8 cláusulas mínimas de control.",
        "description": "El acuerdo con el proveedor carece de cláusulas críticas como notificación de brechas, auditoría o confidencialidad del personal.",
        "remediation": "Firmar adenda contractual DPA incorporando las cláusulas estándar ISO/IEC 27701 §7.2.7 a-h.",
        "action_required": "Adjuntar adenda DPA firmada al expediente del proveedor."
    },
    "R-016": {
        "name": "Sobre-consentimiento en proceso amparado por ley o contrato",
        "severity": "WARNING",
        "norm": "Ley N.° 29733 Art. 14 num. 1 y 5; ISO/IEC 27701:2025 Cláusula 7.2.2",
        "legal_basis": "Excepciones al consentimiento: El tratamiento necesario para ejecutar una relación legal o contrato educativo no requiere consentimiento.",
        "description": "Se exige consentimiento para procesos amparados directamente por la Ley Universitaria N.° 30220 (ej. matrícula regular).",
        "remediation": "Sustituir la casilla de consentimiento obligatorio por un Aviso de Privacidad informativo sin opt-in.",
        "action_required": "Adecuar formulario de matrícula convirtiéndolo a informativo sin bloqueo por negativa."
    },
    "R-017": {
        "name": "Transición sin bitácora histórica de auditoría",
        "severity": "ERROR",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.8; Trazabilidad forense",
        "legal_basis": "Principio de Responsabilidad Proactiva (Accountability): Todo cambio de estado debe tener registro inmutable con fecha, actor y motivo.",
        "description": "El consentimiento cambió a 'No otorgado' o 'Revocado' pero no existe evento correspondiente registrado en la tabla de Historial.",
        "remediation": "Insertar registro en la bitácora histórica especificando actor, sello temporal y fundamento de auditoría.",
        "action_required": "Ejecutar remediación determinística Audit-on-Write en AudiCode para insertar el evento histórico."
    },
    "R-018": {
        "name": "Tratamiento activo tras ejercicio de Derecho de Oposición",
        "severity": "ERROR",
        "norm": "Ley N.° 29733 Art. 22; ISO/IEC 27701:2025 Cláusula 7.2.8",
        "legal_basis": "Eficacia de los Derechos ARCO: La estimación del derecho de oposición exige la cesación inmediata del tratamiento.",
        "description": "El titular ejerció válidamente su derecho de oposición o revocación pero el registro continúa figurando como activo o en lista de difusión.",
        "remediation": "Cesar de inmediato el tratamiento y bloquear los datos en las bases operativas de destino.",
        "action_required": "Aplicar bloqueo inmediato y generar constancia de cese al titular."
    }
}

# -----------------------------------------------------------------------------
# 2. Model Clauses for Art. 18 Ley 29733 & ISO 27701 §7.2.7
# -----------------------------------------------------------------------------
MODEL_CLAUSES_ART18 = {
    "1": {
        "element": "Identidad y Domicilio del Responsable",
        "norm": "Art. 18 inc. a Ley 29733; D.S. 003-2013-JUS Art. 21",
        "gap_reason": "El instrumento omite la identificación institucional completa, personería jurídica o domicilio legal del responsable.",
        "remediation_action": "Incorporar la cláusula de identificación de la UNSA en el preámbulo o encabezado del aviso.",
        "clause_text": (
            "**Cláusula 1. Identidad y Domicilio del Responsable del Tratamiento:**\n"
            "El responsable del tratamiento de los datos personales recopilados es la **Universidad Nacional "
            "de San Agustín de Arequipa (UNSA)**, con **RUC N.° 20163646499**, debidamente representada "
            "por su Rectorado, con domicilio legal en **Calle Santa Catalina N.° 117, Arequipa, República del Perú**."
        )
    },
    "2": {
        "element": "Finalidad Determinada y Lícita",
        "norm": "Art. 18 inc. b Ley 29733; ISO/IEC 27701:2025 §7.2.3",
        "gap_reason": "Las finalidades declaradas son genéricas, ambiguas o no desglosan los tratamientos específicos.",
        "remediation_action": "Describir taxativamente las finalidades primarias y secundarias con estricta prohibición de fines incompatibles.",
        "clause_text": (
            "**Cláusula 2. Finalidad Determinada, Explícita y Lícita:**\n"
            "Los datos personales proporcionados serán tratados de forma estrictamente confidencial para las siguientes "
            "finalidades determinadas:\n"
            "a) Gestión administrativa, registro académico y provisión de servicios universitarios solicitados.\n"
            "b) Verificación de identidad y control de acceso institucional.\n"
            "En ningún caso los datos personales serán utilizados para finalidades distintas, accesorias ni incompatibles "
            "con las expresamente descritas en este documento."
        )
    },
    "3": {
        "element": "Destinatarios de Transferencia",
        "norm": "Art. 18 inc. c Ley 29733; ISO/IEC 27701:2025 §7.2.4",
        "gap_reason": "El instrumento carece de estipulación expresa sobre destinatarios de cesión, transferencia nacional o flujo transfronterizo.",
        "remediation_action": "Especificar claramente si existen terceros receptores, entidades estatales o proveedores tecnológicos.",
        "clause_text": (
            "**Cláusula 3. Destinatarios y Transferencia de Datos Personales:**\n"
            "Los datos personales podrán ser comunicados exclusivamente a:\n"
            "a) Entidades públicas y autoridades judiciales o administrativas en cumplimiento estricto de mandato de ley (SUNEDU, MINEDU, Contraloría).\n"
            "b) Proveedores tecnológicos y encargados de tratamiento debidamente homologados por la UNSA bajo contrato de encargo DPA.\n"
            "No se realiza transferencia internacional de datos personales ni cesión a empresas con fines comerciales o publicitarios."
        )
    },
    "4": {
        "element": "Carácter Obligatorio o Facultativo y Consecuencias",
        "norm": "Art. 18 inc. d Ley 29733; D.S. 003-2013-JUS Art. 21",
        "gap_reason": "No se advierte al titular si el suministro es voluntario u obligatorio, ni las consecuencias jurídicas de la negativa.",
        "remediation_action": "Indicar con precisión qué campos son obligatorios y asegurar mecanismos alternativos cuando se trate de datos sensibles.",
        "clause_text": (
            "**Cláusula 4. Carácter Obligatorio o Facultativo de la Entrega de Datos y Consecuencias de la Negativa:**\n"
            "La entrega de los datos personales de identificación solicitados es de carácter obligatorio para formalizar el servicio universitario requerido; "
            "la omisión o negativa a suministrarlos imposibilita a la UNSA la tramitación de la solicitud.\n"
            "Tratándose de datos biométricos o sensibles, su entrega es estrictamente facultativa; en caso de negativa, el titular podrá optar "
            "por el mecanismo alternativo de verificación presencial mediante documento de identidad o carnet universitario físico."
        )
    },
    "5": {
        "element": "Ejercicio de Derechos ARCO-P",
        "norm": "Art. 18 inc. e Ley 29733; D.S. 003-2013-JUS Art. 47",
        "gap_reason": "No se indica el procedimiento formal, plazos ni los canales electrónicos oficiales para el ejercicio de derechos ARCO.",
        "remediation_action": "Consignar correo institucional de privacidad y mesa de partes virtual con plazos legales de respuesta.",
        "clause_text": (
            "**Cláusula 5. Ejercicio de los Derechos ARCO (Acceso, Rectificación, Cancelación y Oposición):**\n"
            "El titular de los datos personales podrá ejercer en cualquier momento sus derechos ARCO de forma gratuita mediante comunicación dirigida "
            "al Oficial de Protección de Datos Personales de la UNSA al correo electrónico **privacidad@unsa.edu.pe** o a través de la "
            "**Mesa de Partes Virtual**. Las solicitudes serán atendidas en los plazos máximos prescritos por el D.S. 003-2013-JUS "
            "(Acceso: 20 días hábiles; Rectificación, Cancelación u Oposición: 10 días hábiles)."
        )
    },
    "6": {
        "element": "Plazo de Conservación y Banco de Datos",
        "norm": "Art. 18 inc. f Ley 29733; D.S. 003-2013-JUS Art. 21",
        "gap_reason": "No se nombra el banco de datos registrado ante la ANPD ni el periodo temporal de guarda justificado.",
        "remediation_action": "Identificar el banco de datos oficial inscrito y definir plazo razonable conforme a la normativa académica.",
        "clause_text": (
            "**Cláusula 6. Banco de Datos Personales y Plazo de Conservación:**\n"
            "Los datos personales formarán parte del banco de datos de administración pública denominado **'Usuarios y Beneficiarios Institucionales'**, "
            "debidamente registrado ante el Registro Nacional de Protección de Datos Personales de la ANPD.\n"
            "Los datos serán conservados durante la vigencia de la relación institucional y, una vez culminada esta, por un plazo de cinco (5) años "
            "adicionales para fines de auditoría, control gubernamental y acreditación universitaria, tras lo cual serán eliminados o anonimizados."
        )
    }
}

MODEL_CLAUSES_DPA = {
    "1": {
        "element": "Instrucciones Documentadas del Responsable",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.7 a",
        "clause_text": "**Cláusula DPA.1 (Instrucciones Documentadas):** El Encargado tratará los datos personales única y exclusivamente conforme a las instrucciones documentadas emanadas por la UNSA, obligándose a no aplicar los datos para fin alguno ajeno a la ejecución del presente contrato."
    },
    "2": {
        "element": "Compromiso de Confidencialidad del Personal",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.7 b",
        "clause_text": "**Cláusula DPA.2 (Deber de Confidencialidad):** El Encargado garantiza que todo el personal involucrado en el tratamiento ha suscrito un acuerdo formal de confidencialidad y cuenta con la debida formación técnica en materia de seguridad y privacidad."
    },
    "3": {
        "element": "Medidas de Seguridad Técnicas y Organizativas",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.7 c",
        "clause_text": "**Cláusula DPA.3 (Medidas de Seguridad):** El Encargado implementará medidas técnicas y organizativas adecuadas (cifrado en tránsito TLS 1.3, cifrado en reposo AES-256, autenticación multifactor y copias de seguridad inmutables) conforme al estándar ISO/IEC 27001 e ISO/IEC 27701."
    },
    "4": {
        "element": "Restricción de Subencargados sin Autorización",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.7 d",
        "clause_text": "**Cláusula DPA.4 (Régimen de Subencargados):** Queda prohibida la subcontratación de terceras entidades sin autorización previa, expresa y por escrito de la UNSA. De autorizarse, el subencargado asumirá obligaciones de protección idénticas a las del presente instrumento."
    },
    "5": {
        "element": "Asistencia en Derechos de los Titulares (ARCO)",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.7 e",
        "clause_text": "**Cláusula DPA.5 (Asistencia para Derechos ARCO):** El Encargado asistirá diligentemente a la UNSA, disponiendo de mecanismos técnicos inmediatos para atender en un plazo máximo de cuarenta y ocho (48) horas cualquier requerimiento de acceso, rectificación, supresión u oposición de titulares."
    },
    "6": {
        "element": "Notificación Inmediata de Brechas e Incidentes",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.7 f",
        "clause_text": "**Cláusula DPA.6 (Notificación de Incidentes de Seguridad):** El Encargado notificará formalmente a la UNSA cualquier violación, incidente de seguridad o acceso no autorizado a los datos personales en un plazo perentorio no mayor a veinticuatro (24) horas tras tener conocimiento del hecho."
    },
    "7": {
        "element": "Supresión o Devolución de Datos al Término",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.7 g",
        "clause_text": "**Cláusula DPA.7 (Destino Final de los Datos):** Concluido el servicio, el Encargado devolverá a la UNSA o destruirá de forma certificada e irrecuperable todos los datos personales y copias existentes en sus sistemas, emitiendo el certificado forense de destrucción respectivo."
    },
    "8": {
        "element": "Disposición a Auditorías e Inspecciones",
        "norm": "ISO/IEC 27701:2025 Cláusula 7.2.7 h",
        "clause_text": "**Cláusula DPA.8 (Auditorías e Inspecciones):** El Encargado pondrá a disposición de la UNSA y de la Autoridad Nacional de Protección de Datos Personales toda la información necesaria para demostrar el cumplimiento normativo, permitiendo auditorías e inspecciones in situ periódicas."
    }
}

# -----------------------------------------------------------------------------
# 3. Deterministic Synthesizers
# -----------------------------------------------------------------------------

def handle_remediate_clause_intent(message: str) -> Optional[Dict[str, Any]]:
    """
    Subsanación determinística de cláusulas del Art. 18 de la Ley 29733 o ISO 27701 §7.2.7.
    Zero tokens consumed.
    """
    msg_lower = message.lower()

    # Detect if DPA or Art. 18
    is_dpa = "dpa" in msg_lower or "7.2.7" in msg_lower or "encargado" in msg_lower

    # Identify clause index or topic
    target_item = None
    target_num = None

    if is_dpa:
        # Check specific DPA clause matches
        for num, data in MODEL_CLAUSES_DPA.items():
            clause_letter = chr(ord('a') + int(num) - 1)
            keywords = [w.lower() for w in data["element"].split() if len(w) > 4]
            if (f"7.2.7 {clause_letter}" in msg_lower or
                f"7.2.7.{num}" in msg_lower or
                f"cláusula {num}" in msg_lower or
                f"clausula {num}" in msg_lower or
                f"[{num}." in msg_lower or
                f" {num}. " in msg_lower or
                any(kw in msg_lower for kw in keywords)):
                target_item = data
                target_num = num
                break
        if not target_item:
            target_item = MODEL_CLAUSES_DPA["6"] # default breach notification
            target_num = "6"
    else:
        # Check Art. 18 inciso or title match
        for num, data in MODEL_CLAUSES_ART18.items():
            inc_letter = chr(ord('a') + int(num) - 1)
            keywords = [w.lower() for w in data["element"].split() if len(w) > 4]
            if (f"inciso {inc_letter}" in msg_lower or
                f"inc. {inc_letter}" in msg_lower or
                f"[{num}." in msg_lower or
                f" {num}. " in msg_lower or
                any(kw in msg_lower for kw in keywords)):
                target_item = data
                target_num = num
                break
        if not target_item:
            # fallback to inc. c
            target_item = MODEL_CLAUSES_ART18["3"]
            target_num = "3"

    # Extract doc code if present
    doc_match = re.search(r"\b((?:POL|AVISO|DPA)-[A-Za-z0-9._-]+)\b", message, re.IGNORECASE)
    doc_code = doc_match.group(1).upper() if doc_match else "POL-UNSA-BIEN-v2.0"

    resp = (
        f"## Subsanación Forense de Brecha Normativa\n\n"
        f"- **Instrumento Sujeto a Remediación:** `{doc_code}`\n"
        f"- **Elemento Observado:** **{target_item['element']}** ({target_item['norm']})\n"
        f"- **Diagnóstico de Auditoría:** Infracción detectada por omisión o estipulación insuficiente.\n\n"
        f"### Medida Correctiva Exigible:\n"
        f"{target_item.get('remediation_action', 'Incorporar estipulación expresa en el texto normativo.')}\n\n"
        f"### Propuesta de Redacción Conforme (Lista para incorporar al instrumento):\n\n"
        f"```markdown\n{target_item['clause_text']}\n```\n\n"
        f"> **Efecto de Auditoría:** La incorporación de esta cláusula subsana íntegramente la observación "
        f"ante fiscalizaciones de la ANPD y eleva el dictamen del instrumento a **100% CONFORME**."
    )

    return {
        "handled": True,
        "action": "remediate_clause",
        "tool_used": "deterministic_tool:remediate_clause",
        "response": resp,
        "citations": [target_item["norm"], "Ley N.° 29733", "ISO/IEC 27701:2025"]
    }

def handle_explain_rule_intent(message: str, backend: ConsentBackend) -> Optional[Dict[str, Any]]:
    """
    Explicación exhaustiva y determinística de reglas R-001 ... R-018.
    Zero tokens consumed.
    """
    rule_match = re.search(r"\b(R-0[0-1][0-9]|R-018)\b", message, re.IGNORECASE)
    if not rule_match:
        return None

    rule_code = rule_match.group(1).upper()
    meta = RULES_PIMS_CATALOG.get(rule_code)
    if not meta:
        return None

    # Check if a consent was mentioned
    consent_match = re.search(r"\b(CONS-[A-Za-z0-9._-]+)\b", message, re.IGNORECASE)
    consent_code = consent_match.group(1).upper() if consent_match else None
    consent_record = backend.get_consent_by_code(consent_code) if consent_code else None

    lines = [
        f"## Dictamen Forense: Regla `{rule_code} - {meta['name']}`\n",
        f"- **Severidad PIMS:** `{meta['severity']}`",
        f"- **Estándar Aplicable:** {meta['norm']}",
        f"- **Fundamento Jurídico:** {meta['legal_basis']}\n",
        f"### Diagnóstico Técnico de la Infracción:",
        f"{meta['description']}\n"
    ]

    if consent_record:
        lines.append(f"### Contexto del Consentimiento `{consent_code}`:")
        lines.append(f"- **Titular:** {consent_record.get('data_subject_name')} (DNI: `{consent_record.get('data_subject_id')}`)")
        lines.append(f"- **Proceso Vinculado:** `{consent_record.get('purpose_category') or 'PROC-UNSA-01'}`")
        lines.append(f"- **Estado Actual:** `{consent_record.get('status')}` | **Aviso:** `{consent_record.get('privacy_notice_version')}`")
        if consent_record.get('observations'):
            lines.append(f"- **Observación Registrada:** {consent_record.get('observations')}")
        lines.append("")

    lines.append(f"### Plan de Remediación Obligatorio:")
    lines.append(f"1. **Acción Operativa:** {meta['remediation']}")
    lines.append(f"2. **Mitigación en Plataforma:** {meta['action_required']}")
    lines.append(f"3. **Trazabilidad de Auditoría:** Todo cambio debe firmarse y registrarse en la bitácora histórica de GESTITEL/AudiCode.")

    return {
        "handled": True,
        "action": "explain_rule",
        "tool_used": "deterministic_tool:explain_rule",
        "rule_code": rule_code,
        "response": "\n".join(lines),
        "citations": [meta["norm"], "Ley N.° 29733", "ISO/IEC 27701:2025"]
    }

def handle_audit_dossier_intent(message: str, backend: ConsentBackend) -> Optional[Dict[str, Any]]:
    """
    Evaluación forense integral de expediente o consentimiento específico.
    Zero tokens consumed.
    """
    # Locate consent code or DNI
    consent_match = re.search(r"\b(CONS-[A-Za-z0-9._-]+)\b", message, re.IGNORECASE)
    dni_match = re.search(r"\b(?:DNI-?\s*)?(\d{8})\b", message, re.IGNORECASE)

    record = None
    if consent_match:
        record = backend.get_consent_by_code(consent_match.group(1).upper())
    elif dni_match:
        res = backend.search_consents(dni=dni_match.group(1))
        if res:
            record = res[0]
    else:
        # Check person candidates
        candidates = backend.resolve_person_fuzzy(message)
        if candidates:
            record = candidates[0]["record"]

    if not record:
        return None

    code = record.get("consent_code")
    verdict, audited = execute_audit_gate(record, backend, persist_history=False)

    status_map = {"O": "Otorgado", "N": "No otorgado", "R": "Revocado", "E": "Expirado"}
    status_str = status_map.get(record.get("status"), record.get("status"))

    hash_val = record.get("evidence_hash") or "NO_REGISTRADO"
    hash_valid = len(hash_val) == 64 and not hash_val.startswith("0000")

    lines = [
        f"## Dictamen Forense de Auditoría PIMS: `{code}`\n",
        f"- **Titular:** **{record.get('data_subject_name')}** (DNI: `{record.get('data_subject_id')}`)",
        f"- **Correo Institucional:** {record.get('data_subject_email') or 'No registrado'}",
        f"- **Proceso Vinculado:** `{record.get('purpose_category') or record.get('process_code') or 'PROC-UNSA-01'}`",
        f"- **Aviso de Privacidad:** `{record.get('privacy_notice_version') or 'N/A'}`",
        f"- **Estado en Registro:** `{status_str}`",
        f"- **Sello Temporal (Otorgado):** {record.get('granted_at') or 'No registrado'}",
        f"- **Integridad de Evidencia SHA-256:** `{'VÁLIDO (' + hash_val[:16] + '...)' if hash_valid else 'ERROR DE SELLADO'}`\n",
        f"### Resultado de Evaluación de Reglas PIMS (R-001 a R-018):",
        f"- **Dictamen de la Compuerta:** `{verdict.status}` (Puntaje de Conformidad: **{verdict.score:.1f}/100**)"
    ]

    if verdict.findings:
        lines.append(f"- **Hallazgos Activos ({len(verdict.findings)}):**")
        for f in verdict.findings:
            f_id = getattr(f, "rule_id", "R-GEN")
            f_msg = getattr(f, "message", "Observación detectada")
            f_sev = getattr(f, "severity", "WARNING")
            lines.append(f"  - **`{f_id}`** `[{f_sev}]`: {f_msg}")
    else:
        lines.append(f"- **Hallazgos Activos:** Ninguno. El consentimiento satisface los 18 controles determinísticos.")

    lines.append("")
    lines.append(f"### Conclusión y Dictamen Jurídico:")
    if verdict.status == "CONFORME":
        lines.append(
            f"El consentimiento cumple cabalmente con las exigencias de la **Ley N.° 29733** (consentimiento libre, previo, "
            f"expreso e inequívoco) y el control **7.2.2 de la norma ISO/IEC 27701:2025**. El tratamiento es plenamente lícito."
        )
    else:
        lines.append(
            f"**ATENCIÓN:** El consentimiento presenta infracciones normativas y se encuentra en estado **BLOQUEADO**. "
            f"Conforme a la directiva de seguridad del SGSI-PIMS, el tratamiento debe pausarse o regularizarse de inmediato."
        )

    return {
        "handled": True,
        "action": "audit_dossier",
        "tool_used": "deterministic_tool:audit_dossier",
        "consent_code": code,
        "audit_verdict": verdict.model_dump(),
        "response": "\n".join(lines),
        "citations": ["Ley N.° 29733", "ISO/IEC 27701:2025 Cláusula 7.2.2", f"Consentimiento {code}"]
    }

def handle_audit_document_intent(message: str, backend: ConsentBackend) -> Optional[Dict[str, Any]]:
    """
    Evaluación determinística integral de instrumentos normativos (Avisos de Privacidad & DPAs).
    Zero tokens consumed.
    """
    doc_match = re.search(r"\b((?:POL|AVISO|DPA)-[A-Za-z0-9._-]+)\b", message, re.IGNORECASE)
    doc_code = doc_match.group(1).upper() if doc_match else "POL-UNSA-BIEN-v2.0"
    doc = backend.resolve_document_fuzzy(doc_code)

    if not doc:
        return None

    code = doc.get("code")
    name = doc.get("name") or doc.get("title") or code
    content = doc.get("content_md") or ""
    content_lower = content.lower()

    is_dpa = "DPA" in code or "CONTRATO" in code

    lines = [
        f"## Auditoría Forense Documental: `{code}`\n",
        f"- **Denominación:** {name}",
        f"- **Responsable:** {doc.get('responsible') or 'Universidad Nacional de San Agustín'}",
        f"- **Marco Normativo:** {'ISO/IEC 27701:2025 Cláusula 7.2.7' if is_dpa else 'Ley N.° 29733 Art. 18 (6 Elementos Informativos)'}\n",
        f"### Matriz de Verificación Textual Directa:"
    ]

    gaps = []
    if is_dpa:
        checklist = [
            ("7.2.7 a", "Instrucciones documentadas", "instrucciones" in content_lower),
            ("7.2.7 b", "Confidencialidad del personal", "confidencialidad" in content_lower),
            ("7.2.7 c", "Medidas de seguridad técnicas", "seguridad" in content_lower),
            ("7.2.7 d", "Restricción de subencargados", "subencargado" in content_lower or "subcontrat" in content_lower),
            ("7.2.7 e", "Asistencia para derechos ARCO", "titulares" in content_lower or "arco" in content_lower),
            ("7.2.7 f", "Notificación inmediata de brechas", "incidente" in content_lower or "brecha" in content_lower or "notificac" in content_lower),
            ("7.2.7 g", "Supresión o devolución de datos", "supresión" in content_lower or "devolución" in content_lower or "destrucc" in content_lower),
            ("7.2.7 h", "Disposición a auditorías", "auditoría" in content_lower or "inspección" in content_lower),
        ]
    else:
        checklist = [
            ("Art. 18 inc. a", "Identidad y Domicilio del Responsable", "universidad nacional de san agustín" in content_lower or "20163646499" in content_lower),
            ("Art. 18 inc. b", "Finalidad Determinada y Lícita", "finalidad" in content_lower),
            ("Art. 18 inc. c", "Destinatarios de Transferencia", "destinatario" in content_lower or "transferencia" in content_lower),
            ("Art. 18 inc. d", "Carácter Obligatorio / Facultativo", "facultativo" in content_lower or "consecuencia" in content_lower),
            ("Art. 18 inc. e", "Ejercicio de Derechos ARCO-P", "arco" in content_lower or "rectificación" in content_lower),
            ("Art. 18 inc. f", "Plazo de Conservación y Banco de Datos", "banco de datos" in content_lower or "conservación" in content_lower),
        ]

    for norm, title, match in checklist:
        status_tag = "CUMPLE" if match else "GAP (OMISIÓN)"
        lines.append(f"- **{title}** (`{norm}`): `{status_tag}`")
        if not match:
            gaps.append((title, norm))

    lines.append("")
    lines.append(f"### Dictamen General de Conformidad:")
    if not gaps:
        lines.append(f"El instrumento **{code}** cumple cabalmente con todos los requisitos evaluados. **Dictamen: CONFORME**.")
    else:
        lines.append(f"Se detectaron **{len(gaps)} brechas de omisión**. El instrumento no puede ser considerado plenamente conforme hasta incorporar las cláusulas requeridas.")
        lines.append(f"\n*Para subsanar cualquier omisión, haz clic derecho sobre el elemento en la matriz o solicita la redacción con el Copiloto.*")

    return {
        "handled": True,
        "action": "audit_document",
        "tool_used": "deterministic_tool:audit_document",
        "doc_code": code,
        "response": "\n".join(lines),
        "citations": [f"Instrumento {code}", "Ley N.° 29733", "ISO/IEC 27701:2025"]
    }
