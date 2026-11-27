-- Migración SQL aditiva para soporte integral de las 39 plantillas ISO/IEC 27701:2025
-- Esquema: demo (PostgreSQL 16 gestitel_db)

CREATE SCHEMA IF NOT EXISTS demo;

CREATE TABLE IF NOT EXISTS demo.core_organizationprofile (
    id BIGSERIAL PRIMARY KEY,
    tenant_slug VARCHAR(64) UNIQUE NOT NULL,
    org_name VARCHAR(255) NOT NULL,
    ruc_or_tax_id VARCHAR(32),
    legal_address TEXT,
    logo_path VARCHAR(512),
    pims_role_profile VARCHAR(20) NOT NULL DEFAULT 'CONTROLLER',
    dpo_name VARCHAR(255),
    dpo_title VARCHAR(255),
    dpo_email VARCHAR(255),
    dpo_formal_status VARCHAR(32) NOT NULL DEFAULT 'PENDIENTE_ROF',
    top_management_title VARCHAR(255),
    top_management_name VARCHAR(255),
    supervisory_authority VARCHAR(255),
    default_channels JSONB DEFAULT '[]'::jsonb,
    legal_framework_refs JSONB DEFAULT '[]'::jsonb,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS demo.core_pimstemplate (
    id BIGSERIAL PRIMARY KEY,
    template_code VARCHAR(32) UNIQUE NOT NULL,
    slug VARCHAR(64) UNIQUE NOT NULL,
    title VARCHAR(255) NOT NULL,
    folder_group VARCHAR(32),
    file_format VARCHAR(16) NOT NULL,
    pims_role VARCHAR(1) NOT NULL DEFAULT 'A',
    tier VARCHAR(4) NOT NULL DEFAULT 'T2',
    is_mandatory_iso BOOLEAN NOT NULL DEFAULT FALSE,
    gestitel_module VARCHAR(64),
    iso_clauses JSONB DEFAULT '[]'::jsonb,
    annex_a_controls JSONB DEFAULT '[]'::jsonb,
    law_29733_refs JSONB DEFAULT '[]'::jsonb,
    source_office_path TEXT NOT NULL,
    source_md_path TEXT NOT NULL,
    placeholder_schema JSONB DEFAULT '[]'::jsonb,
    audit_rubric_schema JSONB DEFAULT '{}'::jsonb,
    master_sha256 VARCHAR(64) NOT NULL
);

CREATE TABLE IF NOT EXISTS demo.core_templateinstance (
    id BIGSERIAL PRIMARY KEY,
    template_id BIGINT REFERENCES demo.core_pimstemplate(id) ON DELETE SET NULL,
    document_id BIGINT REFERENCES demo.core_document(id) ON DELETE SET NULL,
    org_profile_id BIGINT REFERENCES demo.core_organizationprofile(id) ON DELETE SET NULL,
    instance_code VARCHAR(64) UNIQUE NOT NULL,
    version NUMERIC(6,2) NOT NULL DEFAULT 1.0,
    status VARCHAR(1) NOT NULL DEFAULT 'B',
    pims_role_applied VARCHAR(20) NOT NULL DEFAULT 'CONTROLLER',
    resolved_variables JSONB DEFAULT '{}'::jsonb,
    unresolved_placeholders JSONB DEFAULT '[]'::jsonb,
    completeness_pct NUMERIC(5,2) NOT NULL DEFAULT 0.0,
    rendered_md_content TEXT,
    office_file_path VARCHAR(512),
    office_file_sha256 VARCHAR(64),
    last_audit_score NUMERIC(5,2),
    last_audit_verdict VARCHAR(20),
    last_audited_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS demo.core_privacyobjective (
    id BIGSERIAL PRIMARY KEY,
    code VARCHAR(32) UNIQUE NOT NULL,
    objective_text TEXT NOT NULL,
    policy_alignment VARCHAR(255),
    action_plan TEXT,
    resources_required TEXT,
    responsible VARCHAR(255),
    due_date DATE,
    measurable_target TEXT,
    comm_channel VARCHAR(255),
    progress_pct NUMERIC(5,2) NOT NULL DEFAULT 0.0,
    status VARCHAR(32) NOT NULL DEFAULT 'En curso'
);

CREATE TABLE IF NOT EXISTS demo.core_kpiresult (
    id BIGSERIAL PRIMARY KEY,
    objective_id BIGINT REFERENCES demo.core_privacyobjective(id) ON DELETE CASCADE,
    kpi_code VARCHAR(32) NOT NULL,
    period_label VARCHAR(32) NOT NULL,
    numerator NUMERIC(12,2),
    denominator NUMERIC(12,2),
    result_value NUMERIC(12,4),
    target_value NUMERIC(12,4),
    traffic_light VARCHAR(20) NOT NULL DEFAULT 'Alerta',
    trend_analysis TEXT,
    corrective_action_ref VARCHAR(64)
);

CREATE TABLE IF NOT EXISTS demo.core_pimschange (
    id BIGSERIAL PRIMARY KEY,
    change_code VARCHAR(64) UNIQUE NOT NULL,
    change_type VARCHAR(32) NOT NULL DEFAULT 'PLANIFICADO_6_3',
    process_id BIGINT,
    description_pii_impact TEXT,
    requires_eipd BOOLEAN NOT NULL DEFAULT FALSE,
    requires_risk_eval BOOLEAN NOT NULL DEFAULT FALSE,
    requires_ropa_soa_update BOOLEAN NOT NULL DEFAULT FALSE,
    mitigation_actions TEXT,
    approved_by VARCHAR(255),
    implemented_at DATE,
    status VARCHAR(32) NOT NULL DEFAULT 'Abierto'
);

ALTER TABLE demo.core_document
    ADD COLUMN IF NOT EXISTS template_id BIGINT,
    ADD COLUMN IF NOT EXISTS pims_role VARCHAR(1),
    ADD COLUMN IF NOT EXISTS iso_clauses JSONB DEFAULT '[]'::jsonb,
    ADD COLUMN IF NOT EXISTS content_md TEXT,
    ADD COLUMN IF NOT EXISTS sha256_hash VARCHAR(64);
