"""Startup PostgreSQL synchronization and canonical UNSA seeding."""

from app.database import connection as db_conn
from app.repository import (
    AppraisalRangeRepo,
    AssetRepo,
    ConsentRepo,
    DocumentRepo,
    EvaluationMatrixRepo,
    ProcessRepo,
)
from app.core.state import apply_asset_appraisal, state
from app.config import settings
from app.core.pims_engine import load_manifest, scan_unfilled_placeholders
from app.repository.pims_templates_repo import (
    OrgProfileRepo,
    PimsTemplateRepo,
    TemplateInstanceRepo,
)


def seed_pims_templates_and_unsa() -> None:
    """Seeds the 39 ISO/IEC 27701:2025 templates, UNSA org profile, and 9 pims-unsa instances in 'R'."""
    import os
    try:
        manifest = load_manifest(settings.PIMS_TEMPLATES_ROOT)
        templates = manifest.get("templates", [])
        if templates:
            PimsTemplateRepo.upsert_many(templates)
            print(f">>> Seeded {len(templates)} ISO/IEC 27701:2025 templates into PimsTemplateRepo.")
    except Exception as e:
        print(f">>> Warning seeding PIMS templates: {e}")

    try:
        existing_profile = OrgProfileRepo.get("unsa")
        if not existing_profile:
            OrgProfileRepo.upsert({
                "tenant_slug": "unsa",
                "org_name": "Universidad Nacional de San Agustín de Arequipa (UNSA)",
                "short_name": "UNSA",
                "ruc": "20163646499",
                "address": "Calle Santa Catalina N.º 117, Cercado, Arequipa, Perú",
                "dpo_name": "Marco Márquez (DPO UNSA)",
                "dpo_email": "dpd@unsa.edu.pe",
                "pims_role": "BOTH",
                "jurisdiction": "Perú — Ley N.º 29733 y D.S. N.º 016-2024-JUS",
                "scope_description": "Sistema de Gestión de Información de Privacidad (PIMS) de la UNSA: Admisión, Matrícula, Bienestar, Biblioteca, Investigación e INFOUNSA.",
            })
    except Exception as e:
        print(f">>> Warning seeding UNSA OrgProfile: {e}")

    # Seed the existing docs/pims-unsa instances only if DB has no instances yet
    try:
        unsa_dir = settings.PIMS_UNSA_DIR
        existing_instances = TemplateInstanceRepo.list_all()
        if os.path.isdir(unsa_dir) and len(existing_instances) < 39:
            manifest = load_manifest(settings.PIMS_TEMPLATES_ROOT)
            by_slug = {t["slug"]: t for t in manifest.get("templates", [])}
            existing_codes = {i.get("instance_code") for i in existing_instances}
            for fname in sorted(os.listdir(unsa_dir)):
                if not fname.endswith((".docx", ".xlsx")) or fname.startswith("~$"):
                    continue
                fpath = os.path.join(unsa_dir, fname)
                stem = os.path.splitext(fname)[0]
                code = f"UNSA-{stem[:48]}"
                if code in existing_codes:
                    continue
                matched_tpl = next((t for t in manifest.get("templates", []) if t["slug"].lower() in stem.lower() or stem.lower().replace("_unsa", "") in t["slug"].lower()), manifest["templates"][0])
                scan = scan_unfilled_placeholders(fpath)
                TemplateInstanceRepo.upsert({
                    "template_id": matched_tpl["id"],
                    "instance_code": code,
                    "status": "R",
                    "version": 1.0,
                    "pims_role_applied": "CONTROLLER",
                    "unresolved_placeholders": scan.get("placeholders", []),
                    "completeness_pct": 0.0 if scan.get("count", 0) > 0 else 100.0,
                    "office_file_path": fpath,
                })
    except Exception as e:
        print(f">>> Warning seeding pims-unsa instances: {e}")


def seed_canonical_unsa() -> None:
    """Seeds canonical UNSA consents only when PostgreSQL has no consents yet."""
    existing_consents = ConsentRepo.get_all()
    if existing_consents:
        docs = DocumentRepo.get_all()
        if docs:
            state.documents_db = docs
        state.consents_db = existing_consents
        return
    canonical_docs = [
        {"code": "POL-UNSA-BIEN-v2.0", "current_version": 2.0, "name": "Política de Tratamiento de Datos del Comedor Universitario", "category": "Política", "status": "V", "responsible": "Bienestar Universitario"},
        {"code": "AVISO-EMPLEO-v1.3", "current_version": 1.3, "name": "Aviso de Privacidad de la Bolsa de Trabajo y Egresados", "category": "Aviso", "status": "V", "responsible": "Bolsa de Trabajo"},
        {"code": "POL-BIBLIO-UNSA-v3.1", "current_version": 3.1, "name": "Política de Privacidad de Préstamo e Intercambio Bibliotecario", "category": "Política", "status": "V", "responsible": "Biblioteca Central"},
        {"code": "POL-INVESTIGACION-v1.0", "current_version": 1.0, "name": "Política del Directorio de Investigadores UNSA", "category": "Política", "status": "V", "responsible": "Vicerrectorado de Investigación"},
        {"code": "AVISO-MATRICULA-v1.0", "current_version": 1.0, "name": "Aviso Informativo de Protección de Datos en Matrícula", "category": "Aviso", "status": "V", "responsible": "Dirección de Asuntos Académicos"},
    ]
    for d in canonical_docs:
        try:
            DocumentRepo.upsert_by_code(d)
        except Exception as e:
            print(f"Seed doc error ({d['code']}): {e}")

    canonical_consents = [
        {
            "consent_code": "CONS-2026-UNSA-001",
            "data_subject_id": "DNI-72849102",
            "data_subject_name": "Valeria Sofía Quispe Mamani",
            "email": "vquispem@unsa.edu.pe",
            "phone": "+51 958 402 119",
            "purpose": "Tratamiento de datos personales y biométricos para el acceso al Comedor Universitario y control nutricional 2026-B.",
            "purpose_category": "Bienestar Universitario",
            "legal_basis": "Consentimiento Explícito (ISO 27701 7.2.2)",
            "privacy_notice_version": "POL-UNSA-BIEN-v2.0",
            "capture_method": "D",
            "status": "O",
            "evidence_file_name": "evidencia_firma_digital_72849102.pdf",
            "evidence_hash": "a4f8d2b9931ef893a7d413b0c476541f6e2978a3c8e5461bd89201f89345c091",
            "ip_address": "200.48.34.12",
            "observations": "Consentimiento otorgado durante la convocatoria regular de comedor.",
        },
        {
            "consent_code": "CONS-2026-UNSA-002",
            "data_subject_id": "DNI-45192834",
            "data_subject_name": "Carlos Eduardo Mendoza Cornejo",
            "email": "cmendozac@unsa.edu.pe",
            "phone": "+51 984 112 903",
            "purpose": "Envío de alertas académicas, ofertas laborales personalizadas y difusión de eventos de empleabilidad de la Bolsa de Trabajo UNSA.",
            "purpose_category": "Bolsa de Trabajo y Empleabilidad",
            "legal_basis": "Consentimiento Libre (ISO 27701 7.2.2)",
            "privacy_notice_version": "AVISO-EMPLEO-v1.3",
            "capture_method": "W",
            "status": "O",
            "evidence_file_name": "evidencia_registro_empleo_45192834.pdf",
            "evidence_hash": "7bc5491fa940e53a819bdf9341c59e71f92a341e8c45981aef9104f98124b891",
            "ip_address": "190.119.82.44",
            "observations": "Casilla de verificación desmarcada por defecto, aceptada explícitamente.",
        },
        {
            "consent_code": "CONS-2026-UNSA-003",
            "data_subject_id": "DNI-60194827",
            "data_subject_name": "Mariana Lucía Zúñiga Paredes",
            "email": "mzunigap@unsa.edu.pe",
            "phone": "+51 959 384 102",
            "purpose": "Préstamo interbibliotecario digital e intercambio de datos bibliográficos con repositorios internacionales de investigación.",
            "purpose_category": "Biblioteca Central y Recursos Académicos",
            "legal_basis": "Consentimiento Informado (ISO 27701 7.2.2)",
            "privacy_notice_version": "POL-BIBLIO-UNSA-v3.1",
            "capture_method": "D",
            "status": "R",
            "revoked_reason": "Titular ejerció derecho de revocación del consentimiento para transferencias internacionales.",
            "evidence_file_name": "evidencia_prestamo_digital_60194827.pdf",
            "evidence_hash": "93f4e1903ba847c191aebf734021984efc719823419082ef1092384910384719",
            "ip_address": "200.48.34.18",
            "observations": "Revocado a solicitud de la titular mediante portal ARCO-P.",
        },
        {
            "consent_code": "CONS-2026-UNSA-004",
            "data_subject_id": "DNI-41092831",
            "data_subject_name": "Dr. Jorge Alberto Talavera Salas",
            "email": "jtalaveras@unsa.edu.pe",
            "phone": "+51 958 102 938",
            "purpose": "Publicación de perfil académico, métricas Scopus y fotografía en el Directorio Público de Investigadores UNSA.",
            "purpose_category": "Vicerrectorado de Investigación",
            "legal_basis": "Consentimiento Expreso (ISO 27701 7.2.2)",
            "privacy_notice_version": "POL-INVESTIGACION-v1.0",
            "capture_method": "D",
            "status": "E",
            "evidence_file_name": "evidencia_directorio_docente_41092831.pdf",
            "evidence_hash": "55a1928410fbde4719284019bf47291047198234019284710293847192834710",
            "observations": "Consentimiento anual vencido pendiente de renovación.",
        },
    ]
    for c in canonical_consents:
        try:
            existing = db_conn.execute_query("SELECT id FROM demo.core_consent WHERE consent_code = %s", (c["consent_code"],))
            if not existing:
                ConsentRepo.insert(c)
        except Exception as e:
            print(f"Seed consent error ({c['consent_code']}): {e}")

    docs = DocumentRepo.get_all()
    if docs:
        state.documents_db = docs
    cons = ConsentRepo.get_all()
    if cons:
        state.consents_db = cons


def sync_from_postgres() -> None:
    """Connects to PostgreSQL on startup and hydrates in-memory fallback stores."""
    db_conn.init_db_pool()
    seed_pims_templates_and_unsa()
    if not db_conn.is_db_available():
        return
    print(">>> PostgreSQL connected! Synchronizing memory stores from database...")
    try:
        pg_ranges = AppraisalRangeRepo.get_all()
        if pg_ranges:
            state.appraisal_ranges_db = pg_ranges
            print(f">>> Loaded {len(pg_ranges)} appraisal ranges from PostgreSQL.")

        pg_matrices = EvaluationMatrixRepo.get_all()
        if pg_matrices:
            state.evaluation_matrices_db = pg_matrices
            print(f">>> Loaded {len(pg_matrices)} evaluation matrices from PostgreSQL.")

        pg_procs = ProcessRepo.get_all()
        if pg_procs:
            state.processes_db = pg_procs
            print(f">>> Loaded {len(pg_procs)} processes from PostgreSQL.")

        pg_assets = AssetRepo.get_all()
        if pg_assets:
            for a in pg_assets:
                apply_asset_appraisal(a, default_level=2.0, respect_method=False)
            state.assets_db = pg_assets
            print(f">>> Loaded {len(pg_assets)} assets from PostgreSQL.")

        pg_docs = DocumentRepo.get_all()
        if pg_docs:
            state.documents_db = pg_docs
            print(f">>> Loaded {len(pg_docs)} documents from PostgreSQL.")

        pg_consents = ConsentRepo.get_all()
        if pg_consents:
            state.consents_db = pg_consents
            print(f">>> Loaded {len(pg_consents)} consents from PostgreSQL.")

        seed_canonical_unsa()
    except Exception as e:
        print(f">>> Warning during PostgreSQL initial sync: {e}")
