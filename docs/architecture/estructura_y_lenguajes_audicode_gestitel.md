# Estructura (`tree`) y Distribución de Lenguajes — `audicode` y `GESTITEL`

> **Metodología:**
> - Los porcentajes principales se calculan sobre **código fuente propio** por **bytes** (criterio estándar de GitHub Linguist) y por **líneas de código**.
> - Se excluyen directorios de dependencias, caché y backups (`.git`, `.git_backup`, `node_modules`, `.venv`, `__pycache__`, `.pytest_cache`, `dist`, `data_backup_pre_fase2`).
> - Se presenta también una tabla con **configuración y documentación** (JSON, Markdown, YAML, TOML) y una nota sobre **bundles compilados / librerías vendoreadas** para total transparencia.
> - **TypeScript:** Ninguno de los dos proyectos contiene archivos `.ts` o `.tsx` (**0.00%** en ambos).

---

## 1. Proyecto `audicode`

### 1.1 Distribución de Lenguajes (Código fuente propio)

> Excluye librerías externas minificadas en `static/lib/*.min.js` (3.25 MB) y archivos de respaldo `.bak`.

| Lenguaje | % (por bytes) | % (por líneas) | Archivos | Líneas | Tamaño |
|---|---:|---:|---:|---:|---:|
| **JavaScript** | 46.11% | 43.06% | 152 | 132,535 | 5.83 MB |
| **Python** | 43.50% | 42.63% | 337 | 131,206 | 5.50 MB |
| **CSS** | 9.84% | 13.74% | 3 | 42,292 | 1.24 MB |
| **Shell (Bash)** | 0.28% | 0.32% | 5 | 986 | 36.0 KB |
| **HTML** | 0.22% | 0.20% | 2 | 614 | 28.2 KB |
| **SQL** | 0.05% | 0.04% | 2 | 128 | 6.5 KB |
| **Dockerfile** | 0.01% | 0.01% | 1 | 26 | 0.8 KB |
| **PowerShell** | 0.01% | 0.01% | 1 | 17 | 0.7 KB |
| **Batch** | 0.00% | 0.00% | 1 | 7 | 0.2 KB |
| **TOTAL** | **100.00%** | **100.00%** | **504** | **307,811** | **12.65 MB** |

### 1.2 Distribución incluyendo Configuración y Documentación (archivos propios)

| Lenguaje | % (por bytes) | % (por líneas) | Archivos | Líneas | Tamaño |
|---|---:|---:|---:|---:|---:|
| **JavaScript** | 40.42% | 38.48% | 152 | 132,535 | 5.83 MB |
| **Python** | 38.14% | 38.10% | 337 | 131,206 | 5.50 MB |
| **CSS** | 8.62% | 12.28% | 3 | 42,292 | 1.24 MB |
| **JSON** | 7.23% | 7.87% | 92 | 27,095 | 1.04 MB |
| **Markdown** | 5.08% | 2.72% | 103 | 9,366 | 750.3 KB |
| **Shell (Bash)** | 0.24% | 0.29% | 5 | 986 | 36.0 KB |
| **HTML** | 0.19% | 0.18% | 2 | 614 | 28.2 KB |
| **SQL** | 0.04% | 0.04% | 2 | 128 | 6.5 KB |
| **YAML** | 0.02% | 0.03% | 4 | 112 | 2.9 KB |
| **Dockerfile** | 0.01% | 0.01% | 1 | 26 | 0.8 KB |
| **PowerShell** | 0.00% | 0.00% | 1 | 17 | 0.7 KB |
| **Batch** | 0.00% | 0.00% | 1 | 7 | 0.2 KB |
| **TOML** | 0.00% | 0.00% | 1 | 6 | 0.2 KB |
| **TOTAL** | **100.00%** | **100.00%** | **704** | **344,390** | **14.43 MB** |

### 1.3 Archivos vendoreados / minificados excluidos del código propio

| Lenguaje | % (por bytes) | % (por líneas) | Archivos | Líneas | Tamaño |
|---|---:|---:|---:|---:|---:|
| **JavaScript** | 100.00% | 100.00% | 6 | 21,385 | 3.23 MB |
| **TOTAL** | **100.00%** | **100.00%** | **6** | **21,385** | **3.23 MB** |

### 1.4 Árbol de directorios (`tree`) — `audicode`

```text
audicode/
├── assets
│   ├── audicodelogo.png
│   ├── icon.ico
│   └── screenshot.png
├── companion
│   ├── __init__.py
│   ├── pairing.py
│   ├── README.md
│   └── routes.py
├── config
│   └── searxng
│       └── settings.yml
├── core
│   ├── consent_engine
│   │   ├── audit_gate.py
│   │   ├── backends.py
│   │   ├── deterministic_handlers.py
│   │   ├── document_auditor.py
│   │   ├── gestitel_templates.py
│   │   ├── __init__.py
│   │   ├── llm_provider.py
│   │   ├── normalize.py
│   │   ├── response_synthesizer.py
│   │   ├── router.py
│   │   ├── rules.py
│   │   ├── schemas.py
│   │   ├── semantic_parser.py
│   │   └── verifier.py
│   ├── atomic_io.py
│   ├── auth.py
│   ├── constants.py
│   ├── database.py
│   ├── exceptions.py
│   ├── __init__.py
│   ├── log_safety.py
│   ├── middleware.py
│   ├── mode_config.py
│   ├── models.py
│   ├── platform_compat.py
│   ├── request_guard.py
│   └── session_manager.py
├── data
│   ├── cache
│   │   ├── content
│   │   └── search
│   ├── deep_research
│   ├── exports
│   │   └── test_mcp_export_consent.xlsx
│   ├── logs
│   │   ├── app.log
│   │   └── search_engine_error.log
│   ├── mail-attachments
│   │   └── _compose
│   ├── personal_docs
│   │   └── runbook
│   ├── rag
│   ├── skills
│   │   ├── consent-audit-on-write
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   └── sample_on_write.json
│   │   │   │   ├── benchmark.json
│   │   │   │   └── evals.json
│   │   │   ├── scripts
│   │   │   │   └── audit_on_write.py
│   │   │   └── SKILL.md
│   │   ├── consent-ledger-auditor
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   └── sample_ledger.json
│   │   │   │   ├── benchmark.json
│   │   │   │   └── evals.json
│   │   │   ├── scripts
│   │   │   │   └── ledger_auditor.py
│   │   │   └── SKILL.md
│   │   ├── consent-process-determination
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   └── sample_process.json
│   │   │   │   ├── benchmark.json
│   │   │   │   └── evals.json
│   │   │   ├── scripts
│   │   │   │   └── process_determination.py
│   │   │   └── SKILL.md
│   │   ├── consent-validator
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   ├── sample_cookie_banner_config.json
│   │   │   │   │   └── sample_web_form_consent_log.csv
│   │   │   │   ├── benchmark.json
│   │   │   │   └── evals.json
│   │   │   ├── references
│   │   │   │   └── consent_matrix.md
│   │   │   ├── scripts
│   │   │   │   └── consent_flow_checker.py
│   │   │   └── SKILL.md
│   │   ├── consent-validity-checker
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   └── sample_validity.json
│   │   │   │   ├── benchmark.json
│   │   │   │   └── evals.json
│   │   │   ├── scripts
│   │   │   │   └── validity_checker.py
│   │   │   └── SKILL.md
│   │   ├── data-minimization-checker
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   ├── sample_ecommerce_ddl.sql
│   │   │   │   │   └── sample_mobile_analytics_payload.json
│   │   │   │   └── evals.json
│   │   │   ├── references
│   │   │   │   └── pii_catalog.md
│   │   │   ├── scripts
│   │   │   │   └── schema_minimization_checker.py
│   │   │   └── SKILL.md
│   │   ├── incident-response-planner
│   │   │   ├── assets
│   │   │   │   ├── sample_record.json
│   │   │   │   └── sample_record.md
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   ├── sample_lost_encrypted_laptop_incident.json
│   │   │   │   │   └── sample_ransomware_exfiltration_breach.json
│   │   │   │   └── evals.json
│   │   │   ├── references
│   │   │   │   └── breach_notification_rules.md
│   │   │   ├── scripts
│   │   │   │   └── incident_record_generator.py
│   │   │   └── SKILL.md
│   │   ├── pia-reviewer
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   ├── sample_high_risk_ai_screening.json
│   │   │   │   │   └── sample_low_risk_internal_tool.json
│   │   │   │   └── evals.json
│   │   │   ├── references
│   │   │   │   ├── iso-29134-report-template.md
│   │   │   │   ├── pia_threshold_matrix.md
│   │   │   │   └── privacy-risk-matrix-guide.md
│   │   │   ├── scripts
│   │   │   │   └── pia_risk_scorer.py
│   │   │   └── SKILL.md
│   │   ├── pii-rights-manager
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   ├── sample_batch_dsar_log.json
│   │   │   │   │   ├── sample_erasure_request_complex.json
│   │   │   │   │   └── sample_excessive_auth_access_case.json
│   │   │   │   └── evals.json
│   │   │   ├── references
│   │   │   │   ├── data-portability-standards.md
│   │   │   │   ├── dsar-verification-handling-sop.md
│   │   │   │   ├── rights_timeline_matrix.md
│   │   │   │   └── third-party-notification-protocol.md
│   │   │   ├── scripts
│   │   │   │   └── deadline_calculator.py
│   │   │   └── SKILL.md
│   │   ├── pii-transfer-auditor
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   ├── sample_cross_border_cloud_flow.json
│   │   │   │   │   └── sample_international_transfer_inventory.csv
│   │   │   │   └── evals.json
│   │   │   ├── references
│   │   │   │   └── transfer_mechanisms_guide.md
│   │   │   ├── scripts
│   │   │   │   └── transfer_record_validator.py
│   │   │   └── SKILL.md
│   │   ├── privacy
│   │   │   ├── consent-audit-on-write
│   │   │   │   ├── evals
│   │   │   │   │   └── benchmark.json
│   │   │   │   └── SKILL.md
│   │   │   ├── consent-ledger-auditor
│   │   │   │   ├── evals
│   │   │   │   │   └── benchmark.json
│   │   │   │   └── SKILL.md
│   │   │   ├── consent-process-determination
│   │   │   │   ├── evals
│   │   │   │   │   └── benchmark.json
│   │   │   │   └── SKILL.md
│   │   │   ├── consent-validity-checker
│   │   │   │   ├── evals
│   │   │   │   │   └── benchmark.json
│   │   │   │   └── SKILL.md
│   │   │   ├── privacy-notice-reviewer
│   │   │   │   ├── evals
│   │   │   │   │   └── benchmark.json
│   │   │   │   └── SKILL.md
│   │   │   └── processor-terms-reviewer
│   │   │       ├── evals
│   │   │       │   └── benchmark.json
│   │   │       └── SKILL.md
│   │   ├── privacy-notice-reviewer
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   └── sample_notice.json
│   │   │   │   ├── benchmark.json
│   │   │   │   └── evals.json
│   │   │   ├── scripts
│   │   │   │   └── notice_reviewer.py
│   │   │   └── SKILL.md
│   │   ├── privacy-policy-reviewer
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   ├── sample_external_privacy_notice.md
│   │   │   │   │   ├── sample_internal_pims_policy.md
│   │   │   │   │   └── sample_layered_privacy_notice.md
│   │   │   │   └── evals.json
│   │   │   ├── references
│   │   │   │   └── checklist.md
│   │   │   ├── scripts
│   │   │   │   └── policy_structure_scanner.py
│   │   │   └── SKILL.md
│   │   ├── processor-contract-validator
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   ├── sample_cloud_provider_standard_terms.md
│   │   │   │   │   ├── sample_compliant_b2b_dpa.md
│   │   │   │   │   └── sample_vendor_dpa_deficiencies.md
│   │   │   │   └── evals.json
│   │   │   ├── references
│   │   │   │   ├── joint-controller-agreement-guide.md
│   │   │   │   ├── mandatory_clauses_dpa.md
│   │   │   │   └── subprocessor-governance-framework.md
│   │   │   ├── scripts
│   │   │   │   ├── check_dpa_clauses.py
│   │   │   │   └── clause_gap_detector.py
│   │   │   └── SKILL.md
│   │   ├── processor-terms-reviewer
│   │   │   ├── evals
│   │   │   │   ├── fixtures
│   │   │   │   │   └── sample_contract.json
│   │   │   │   ├── benchmark.json
│   │   │   │   └── evals.json
│   │   │   ├── scripts
│   │   │   │   └── terms_reviewer.py
│   │   │   └── SKILL.md
│   │   └── _usage.json
│   ├── synthetic
│   │   └── unsa
│   │       ├── clave
│   │       │   └── clave_anomalias.json
│   │       ├── docs
│   │       │   ├── AVISO-EMPLEO-v1.3.md
│   │       │   ├── AVISO-MATRICULA-v1.0.md
│   │       │   ├── DPA-BIOM-2026.md
│   │       │   ├── DPA-CLOUD-2026.md
│   │       │   ├── DPA-EMPLEO-2026.md
│   │       │   ├── POL-BIBLIO-UNSA-v3.1.md
│   │       │   ├── POL-BORRADOR-CEPRUNSA-v0.9.md
│   │       │   ├── POL-INVESTIGACION-v1.0.md
│   │       │   └── POL-UNSA-BIEN-v2.0.md
│   │       └── xlsx
│   │           ├── unsa_assets.xlsx
│   │           ├── unsa_consents.xlsx
│   │           ├── unsa_documents.xlsx
│   │           └── unsa_processes.xlsx
│   ├── templates
│   │   └── gestitel
│   │       ├── asset_template.xlsx
│   │       ├── consent_template.xlsx
│   │       ├── document_template.xlsx
│   │       └── process_template.xlsx
│   ├── tts_cache
│   ├── uploads
│   │   ├── 2026
│   │   │   └── 10
│   │   │       └── 27
│   │   │           ├── 6fb3a288edef4b9399c99faf1d1c6b37.pdf
│   │   │           └── 9bd691c0fc1d4a3fad85fa5b357b9859.pdf
│   │   ├── uploads.json
│   │   └── uploads.json.bak
│   ├── app.db
│   ├── .app_key
│   ├── consent_engine.db
│   ├── memory.json
│   ├── presets.json
│   ├── scheduled_emails.db
│   └── settings.json
├── docs
│   └── fase2
│       ├── capturas
│       │   ├── 01_audicode_sin_auth_7000.png
│       │   ├── 02_rag_exacto_aviso_empleo.png
│       │   ├── 03_modificar_sofia_no_otorgado.png
│       │   ├── 04_crear_consentimiento_4_secciones.png
│       │   ├── 05_procesos_si_no_y_visor_citas.png
│       │   ├── 06_roundtrip_excel_7000_a_8000.png
│       │   ├── 07_selector_ollama_gemini_y_trampa.png
│       │   ├── gestitel_asistente_incrustado_adaptativo.png
│       │   └── gestitel_modificacion_audit_on_write.png
│       ├── guion_prueba_fase2.md
│       ├── metricas.md
│       └── normativa_verificada.md
├── .github
│   └── workflows
│       ├── ci.yml
│       └── release.yml
├── integrations
│   ├── claude
│   │   ├── skills
│   │   │   └── odysseus
│   │   │       ├── scripts
│   │   │       │   └── odysseus_api.py
│   │   │       └── SKILL.md
│   │   └── README.md
│   └── codex
│       ├── .codex-plugin
│       │   └── plugin.json
│       ├── scripts
│       │   └── odysseus_api.py
│       ├── skills
│       │   └── odysseus
│       │       └── SKILL.md
│       └── README.md
├── mcp_servers
│   ├── consent_pims_server.py
│   ├── email_server.py
│   ├── image_gen_server.py
│   ├── __init__.py
│   ├── memory_server.py
│   └── rag_server.py
├── routes
│   ├── contacts
│   │   ├── contacts_routes.py
│   │   └── __init__.py
│   ├── gallery
│   │   ├── gallery_helpers.py
│   │   ├── gallery_routes.py
│   │   └── __init__.py
│   ├── history
│   │   ├── history_routes.py
│   │   └── __init__.py
│   ├── memory
│   │   ├── __init__.py
│   │   └── memory_routes.py
│   ├── research
│   │   ├── __init__.py
│   │   └── research_routes.py
│   ├── admin_wipe_routes.py
│   ├── api_token_routes.py
│   ├── assistant_routes.py
│   ├── auth_routes.py
│   ├── backup_routes.py
│   ├── calendar_routes.py
│   ├── chatgpt_subscription_routes.py
│   ├── chat_helpers.py
│   ├── chat_routes.py
│   ├── cleanup_routes.py
│   ├── codex_routes.py
│   ├── compare_routes.py
│   ├── consent_agent_routes.py
│   ├── contacts_routes.py
│   ├── cookbook_helpers.py
│   ├── cookbook_output.py
│   ├── cookbook_routes.py
│   ├── copilot_routes.py
│   ├── device_flow.py
│   ├── diagnostics_routes.py
│   ├── document_helpers.py
│   ├── document_routes.py
│   ├── editor_draft_routes.py
│   ├── email_helpers.py
│   ├── email_pollers.py
│   ├── email_routes.py
│   ├── embedding_routes.py
│   ├── emoji_routes.py
│   ├── font_routes.py
│   ├── gallery_helpers.py
│   ├── gallery_routes.py
│   ├── history_routes.py
│   ├── hwfit_routes.py
│   ├── __init__.py
│   ├── mcp_routes.py
│   ├── memory_routes.py
│   ├── model_routes.py
│   ├── note_routes.py
│   ├── personal_routes.py
│   ├── prefs_routes.py
│   ├── preset_routes.py
│   ├── research_routes.py
│   ├── search_routes.py
│   ├── session_routes.py
│   ├── shell_routes.py
│   ├── signature_routes.py
│   ├── skills_routes.py
│   ├── stt_routes.py
│   ├── task_routes.py
│   ├── tts_routes.py
│   ├── upload_routes.py
│   ├── _validators.py
│   ├── vault_routes.py
│   ├── webhook_routes.py
│   └── workspace_routes.py
├── screenshots
│   ├── after
│   │   ├── 00_dashboard.png
│   │   ├── 01_padron_consentimientos.png
│   │   ├── 02_bandeja_hallazgos_tricolumna.png
│   │   ├── 03_visor_forense_documental_matriz.png
│   │   ├── 04_copiloto_pims_drawer.png
│   │   └── 05_auditor_forense_archivos.png
│   ├── before
│   │   ├── 01_padron_consentimientos.png
│   │   ├── 02_bandeja_hallazgos_tricolumna.png
│   │   ├── 03_visor_forense_documental_matriz.png
│   │   ├── 04_copiloto_pims_drawer.png
│   │   └── 05_auditor_forense_archivos.png
│   ├── 01_padron_consentimientos.png
│   ├── 02_bandeja_hallazgos_tricolumna.png
│   ├── 03_visor_forense_documental_matriz.png
│   ├── 04_copiloto_pims_drawer.png
│   ├── 05_auditor_forense_archivos.png
│   ├── test_phase3_consents.png
│   ├── test_phase3_consents_ready.png
│   └── test_phase4_findings.png
├── scripts
│   ├── _completion
│   │   ├── odysseus.bash
│   │   └── odysseus.zsh
│   ├── demo_email
│   │   ├── demo_account.py
│   │   ├── manage.sh
│   │   └── seed_demo_emails.py
│   ├── _lib
│   │   ├── cli.py
│   │   └── __init__.py
│   ├── add_hwfit_models.py
│   ├── agent_migration_manifest.py
│   ├── backfill_model_release_dates.py
│   ├── build_windows.ps1
│   ├── check-docker-amd-gpu.sh
│   ├── check-docker-gpu.sh
│   ├── claim_ownerless.py
│   ├── completar_skills_structure.py
│   ├── crear_skills_fase2d.py
│   ├── diffusion_server.py
│   ├── encode_previews.sh
│   ├── fix_paths.py
│   ├── generar_dataset_unsa.py
│   ├── hf_download.py
│   ├── import_from_vllm_recipes.py
│   ├── index_documents.py
│   ├── medir_fase2.py
│   ├── migrate_faiss_to_chroma.py
│   ├── odysseus
│   ├── odysseus-backup
│   ├── odysseus-calendar
│   ├── odysseus-contacts
│   ├── odysseus-cookbook
│   ├── odysseus-docs
│   ├── odysseus-gallery
│   ├── odysseus-logs
│   ├── odysseus-mail
│   ├── odysseus-mcp
│   ├── odysseus-memory
│   ├── odysseus-notes
│   ├── odysseus-personal
│   ├── odysseus-preset
│   ├── odysseus-research
│   ├── odysseus-sessions
│   ├── odysseus-signature
│   ├── odysseus-skills
│   ├── odysseus-tasks
│   ├── odysseus-theme
│   ├── odysseus-webhook
│   ├── pr_blocker_audit.py
│   ├── update_database.py
│   └── validar_dataset.py
├── services
│   ├── docs
│   │   ├── __init__.py
│   │   └── service.py
│   ├── faces
│   │   └── __init__.py
│   ├── hwfit
│   │   ├── data
│   │   │   └── hf_models.json
│   │   ├── fit.py
│   │   ├── hardware.py
│   │   ├── image_models.py
│   │   ├── __init__.py
│   │   ├── models.py
│   │   └── profiles.py
│   ├── memory
│   │   ├── __init__.py
│   │   ├── memory_extractor.py
│   │   ├── memory.py
│   │   ├── memory_vector.py
│   │   ├── service.py
│   │   ├── skill_extractor.py
│   │   ├── skill_format.py
│   │   ├── skill_importer.py
│   │   └── skills.py
│   ├── research
│   │   ├── __init__.py
│   │   ├── research_handler.py
│   │   └── service.py
│   ├── search
│   │   ├── analytics.py
│   │   ├── cache.py
│   │   ├── content.py
│   │   ├── core.py
│   │   ├── __init__.py
│   │   ├── providers.py
│   │   ├── query.py
│   │   ├── ranking.py
│   │   └── service.py
│   ├── shell
│   │   ├── __init__.py
│   │   └── service.py
│   ├── stt
│   │   ├── __init__.py
│   │   └── stt_service.py
│   ├── tts
│   │   ├── __init__.py
│   │   └── tts_service.py
│   ├── youtube
│   │   ├── __init__.py
│   │   └── youtube_handler.py
│   └── __init__.py
├── skills
│   ├── consent-audit-on-write
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   └── sample_on_write.json
│   │   │   ├── benchmark.json
│   │   │   └── evals.json
│   │   ├── scripts
│   │   │   └── audit_on_write.py
│   │   └── SKILL.md
│   ├── consent-ledger-auditor
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   └── sample_ledger.json
│   │   │   ├── benchmark.json
│   │   │   └── evals.json
│   │   ├── scripts
│   │   │   └── ledger_auditor.py
│   │   └── SKILL.md
│   ├── consent-process-determination
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   └── sample_process.json
│   │   │   ├── benchmark.json
│   │   │   └── evals.json
│   │   ├── scripts
│   │   │   └── process_determination.py
│   │   └── SKILL.md
│   ├── consent-validator
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   ├── sample_cookie_banner_config.json
│   │   │   │   └── sample_web_form_consent_log.csv
│   │   │   ├── benchmark.json
│   │   │   └── evals.json
│   │   ├── references
│   │   │   └── consent_matrix.md
│   │   ├── scripts
│   │   │   └── consent_flow_checker.py
│   │   └── SKILL.md
│   ├── consent-validity-checker
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   └── sample_validity.json
│   │   │   ├── benchmark.json
│   │   │   └── evals.json
│   │   ├── scripts
│   │   │   └── validity_checker.py
│   │   └── SKILL.md
│   ├── data-minimization-checker
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   ├── sample_ecommerce_ddl.sql
│   │   │   │   └── sample_mobile_analytics_payload.json
│   │   │   └── evals.json
│   │   ├── references
│   │   │   └── pii_catalog.md
│   │   ├── scripts
│   │   │   └── schema_minimization_checker.py
│   │   └── SKILL.md
│   ├── incident-response-planner
│   │   ├── assets
│   │   │   ├── sample_record.json
│   │   │   └── sample_record.md
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   ├── sample_lost_encrypted_laptop_incident.json
│   │   │   │   └── sample_ransomware_exfiltration_breach.json
│   │   │   └── evals.json
│   │   ├── references
│   │   │   └── breach_notification_rules.md
│   │   ├── scripts
│   │   │   └── incident_record_generator.py
│   │   └── SKILL.md
│   ├── pia-reviewer
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   ├── sample_high_risk_ai_screening.json
│   │   │   │   └── sample_low_risk_internal_tool.json
│   │   │   └── evals.json
│   │   ├── references
│   │   │   ├── iso-29134-report-template.md
│   │   │   ├── pia_threshold_matrix.md
│   │   │   └── privacy-risk-matrix-guide.md
│   │   ├── scripts
│   │   │   └── pia_risk_scorer.py
│   │   └── SKILL.md
│   ├── pii-rights-manager
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   ├── sample_batch_dsar_log.json
│   │   │   │   ├── sample_erasure_request_complex.json
│   │   │   │   └── sample_excessive_auth_access_case.json
│   │   │   └── evals.json
│   │   ├── references
│   │   │   ├── data-portability-standards.md
│   │   │   ├── dsar-verification-handling-sop.md
│   │   │   ├── rights_timeline_matrix.md
│   │   │   └── third-party-notification-protocol.md
│   │   ├── scripts
│   │   │   └── deadline_calculator.py
│   │   └── SKILL.md
│   ├── pii-transfer-auditor
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   ├── sample_cross_border_cloud_flow.json
│   │   │   │   └── sample_international_transfer_inventory.csv
│   │   │   └── evals.json
│   │   ├── references
│   │   │   └── transfer_mechanisms_guide.md
│   │   ├── scripts
│   │   │   └── transfer_record_validator.py
│   │   └── SKILL.md
│   ├── privacy-notice-reviewer
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   └── sample_notice.json
│   │   │   ├── benchmark.json
│   │   │   └── evals.json
│   │   ├── scripts
│   │   │   └── notice_reviewer.py
│   │   └── SKILL.md
│   ├── privacy-policy-reviewer
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   ├── sample_external_privacy_notice.md
│   │   │   │   ├── sample_internal_pims_policy.md
│   │   │   │   └── sample_layered_privacy_notice.md
│   │   │   └── evals.json
│   │   ├── references
│   │   │   └── checklist.md
│   │   ├── scripts
│   │   │   └── policy_structure_scanner.py
│   │   └── SKILL.md
│   ├── processor-contract-validator
│   │   ├── evals
│   │   │   ├── fixtures
│   │   │   │   ├── sample_cloud_provider_standard_terms.md
│   │   │   │   ├── sample_compliant_b2b_dpa.md
│   │   │   │   └── sample_vendor_dpa_deficiencies.md
│   │   │   └── evals.json
│   │   ├── references
│   │   │   ├── joint-controller-agreement-guide.md
│   │   │   ├── mandatory_clauses_dpa.md
│   │   │   └── subprocessor-governance-framework.md
│   │   ├── scripts
│   │   │   ├── check_dpa_clauses.py
│   │   │   └── clause_gap_detector.py
│   │   └── SKILL.md
│   └── processor-terms-reviewer
│       ├── evals
│       │   ├── fixtures
│       │   │   └── sample_contract.json
│       │   ├── benchmark.json
│       │   └── evals.json
│       ├── scripts
│       │   └── terms_reviewer.py
│       └── SKILL.md
├── src
│   ├── agent_tools
│   │   ├── admin_tools.py
│   │   ├── bg_job_tools.py
│   │   ├── document_tools.py
│   │   ├── filesystem_tools.py
│   │   ├── __init__.py
│   │   ├── interaction_tools.py
│   │   ├── model_interaction_tools.py
│   │   ├── session_tools.py
│   │   ├── subprocess_tools.py
│   │   └── web_tools.py
│   ├── search
│   │   ├── analytics.py
│   │   ├── cache.py
│   │   ├── content.py
│   │   ├── core.py
│   │   ├── __init__.py
│   │   ├── providers.py
│   │   ├── query.py
│   │   └── ranking.py
│   ├── tools
│   │   ├── calendar.py
│   │   ├── _common.py
│   │   ├── contacts.py
│   │   ├── cookbook.py
│   │   ├── image.py
│   │   ├── __init__.py
│   │   ├── notes.py
│   │   ├── research.py
│   │   ├── search.py
│   │   ├── system.py
│   │   └── vault.py
│   ├── action_intents.py
│   ├── agent_identity.py
│   ├── agent_loop.py
│   ├── agent_runs.py
│   ├── ai_interaction.py
│   ├── api_key_manager.py
│   ├── app_helpers.py
│   ├── app_initializer.py
│   ├── assistant_log.py
│   ├── auth_helpers.py
│   ├── bg_jobs.py
│   ├── bg_monitor.py
│   ├── builtin_actions.py
│   ├── builtin_mcp.py
│   ├── caldav_sync.py
│   ├── caldav_writeback.py
│   ├── chatgpt_subscription.py
│   ├── chat_handler.py
│   ├── chat_helpers.py
│   ├── chat_processor.py
│   ├── chroma_client.py
│   ├── cleanup_service.py
│   ├── config.py
│   ├── constants.py
│   ├── context_budget.py
│   ├── context_compactor.py
│   ├── cookbook_serve_lifecycle.py
│   ├── copilot.py
│   ├── database.py
│   ├── deep_research.py
│   ├── document_actions.py
│   ├── document_processor.py
│   ├── email_thread_parser.py
│   ├── embedding_lanes.py
│   ├── embeddings.py
│   ├── endpoint_resolver.py
│   ├── event_bus.py
│   ├── exceptions.py
│   ├── generated_images.py
│   ├── goal_based_extractor.py
│   ├── host_docker_access.py
│   ├── integrations.py
│   ├── interactive_gate.py
│   ├── llm_core.py
│   ├── local_parsers.py
│   ├── markitdown_runtime.py
│   ├── mcp_manager.py
│   ├── mcp_oauth.py
│   ├── memory_provider.py
│   ├── memory.py
│   ├── memory_vector.py
│   ├── model_context.py
│   ├── model_discovery.py
│   ├── office_doc.py
│   ├── optional_deps.py
│   ├── pdf_form_doc.py
│   ├── pdf_forms.py
│   ├── pdf_runtime.py
│   ├── personal_docs.py
│   ├── preset_manager.py
│   ├── prompt_security.py
│   ├── rag_manager.py
│   ├── rag_singleton.py
│   ├── rag_vector.py
│   ├── rate_limiter.py
│   ├── readiness.py
│   ├── reminder_personas.py
│   ├── request_models.py
│   ├── research_handler.py
│   ├── research_utils.py
│   ├── runtime_paths.py
│   ├── secret_storage.py
│   ├── service_health.py
│   ├── session_actions.py
│   ├── session_search.py
│   ├── settings.py
│   ├── settings_scrub.py
│   ├── task_action_policy.py
│   ├── task_endpoint.py
│   ├── task_scheduler.py
│   ├── teacher_escalation.py
│   ├── text_helpers.py
│   ├── tls_overrides.py
│   ├── tool_execution.py
│   ├── tool_implementations.py
│   ├── tool_index.py
│   ├── tool_parsing.py
│   ├── tool_policy.py
│   ├── tool_schemas.py
│   ├── tool_security.py
│   ├── tool_utils.py
│   ├── topic_analyzer.py
│   ├── upload_handler.py
│   ├── upload_limits.py
│   ├── url_safety.py
│   ├── url_security.py
│   ├── user_time.py
│   ├── visual_report.py
│   ├── webhook_manager.py
│   └── youtube_handler.py
├── static
│   ├── consent
│   │   ├── consent_app.css
│   │   ├── consent_app.js
│   │   ├── purge.css
│   │   └── purge.js
│   ├── fonts
│   │   ├── custom
│   │   │   └── GohuFont.ttf
│   │   ├── FiraCode-Light.woff2
│   │   ├── FiraCode-Regular.woff2
│   │   ├── FiraCode-SemiBold.woff2
│   │   ├── Inter-Medium.woff2
│   │   ├── Inter-Regular.woff2
│   │   ├── Inter-SemiBold.woff2
│   │   ├── OpenDyslexic-Bold.woff2
│   │   └── OpenDyslexic-Regular.woff2
│   ├── icons
│   │   ├── icon-192.png
│   │   ├── icon-512.png
│   │   ├── icon-maskable-512.png
│   │   ├── ollama-mark-crop.png
│   │   ├── ollama-mark.png
│   │   ├── sglang-logo.png
│   │   └── sglang-mark.png
│   ├── js
│   │   ├── calendar
│   │   │   ├── reminders.js
│   │   │   └── utils.js
│   │   ├── color
│   │   │   └── hex.js
│   │   ├── compare
│   │   │   ├── icons.js
│   │   │   ├── index.js
│   │   │   ├── models.js
│   │   │   ├── panes.js
│   │   │   ├── probe.js
│   │   │   ├── scoreboard.js
│   │   │   ├── selector.js
│   │   │   ├── state.js
│   │   │   ├── stream.js
│   │   │   └── vote.js
│   │   ├── editor
│   │   │   ├── build
│   │   │   │   ├── controls.js
│   │   │   │   ├── popups.js
│   │   │   │   ├── right-panel.js
│   │   │   │   ├── toolbar.js
│   │   │   │   ├── topbar.js
│   │   │   │   └── transform-popup.js
│   │   │   ├── filters
│   │   │   │   ├── blur.js
│   │   │   │   └── edge-feather.js
│   │   │   ├── fx
│   │   │   │   ├── adj-popup.js
│   │   │   │   ├── filter-string.js
│   │   │   │   ├── histogram.js
│   │   │   │   └── pixel-pass.js
│   │   │   ├── tools
│   │   │   │   ├── clone.js
│   │   │   │   ├── crop.js
│   │   │   │   ├── flood-fill.js
│   │   │   │   ├── lasso.js
│   │   │   │   ├── lasso-mask.js
│   │   │   │   ├── move.js
│   │   │   │   ├── stroke.js
│   │   │   │   ├── transform-drag.js
│   │   │   │   ├── transform-handles.js
│   │   │   │   ├── transform-session.js
│   │   │   │   └── wand.js
│   │   │   ├── ai-inpaint.js
│   │   │   ├── ai-models.js
│   │   │   ├── ai-rembg.js
│   │   │   ├── ai-tool-runner.js
│   │   │   ├── ai-tools-misc.js
│   │   │   ├── canvas-coords.js
│   │   │   ├── canvas-events.js
│   │   │   ├── canvas-transforms.js
│   │   │   ├── checkerboard.js
│   │   │   ├── clipboard-and-drop.js
│   │   │   ├── composite-helpers.js
│   │   │   ├── harmonize-masks.js
│   │   │   ├── history-panel.js
│   │   │   ├── keyboard-shortcuts.js
│   │   │   ├── layer-helpers.js
│   │   │   ├── layer-panel.js
│   │   │   ├── mask-utils.js
│   │   │   ├── shortcuts-popover.js
│   │   │   ├── slider-ux.js
│   │   │   ├── snap.js
│   │   │   ├── state.js
│   │   │   ├── stroke-pipeline.js
│   │   │   ├── stroke-tool-sliders.js
│   │   │   ├── wire-import.js
│   │   │   ├── wire-inpaint-controls.js
│   │   │   ├── wire-merge-buttons.js
│   │   │   ├── wire-selection-controls.js
│   │   │   ├── wire-topbar.js
│   │   │   ├── wire-topbar-menus.js
│   │   │   └── wire-topbar-overflow.js
│   │   ├── emailLibrary
│   │   │   ├── replyRecipients.js
│   │   │   ├── signatureFold.js
│   │   │   ├── state.js
│   │   │   └── utils.js
│   │   ├── markdown
│   │   │   └── tableRow.js
│   │   ├── model
│   │   │   └── matchKey.js
│   │   ├── research
│   │   │   ├── jobs.js
│   │   │   └── panel.js
│   │   ├── util
│   │   │   └── ordinal.js
│   │   ├── a11y.js
│   │   ├── admin.js
│   │   ├── assistant.js
│   │   ├── calendar.js
│   │   ├── censor.js
│   │   ├── chat.js
│   │   ├── chatRenderer.js
│   │   ├── chatStream.js
│   │   ├── codeRunner.js
│   │   ├── colorPicker.js
│   │   ├── composerArrowUpRecall.js
│   │   ├── cookbook-deps-recipes.js
│   │   ├── cookbook-diagnosis.js
│   │   ├── cookbookDownload.js
│   │   ├── cookbook-hwfit.js
│   │   ├── cookbook.js
│   │   ├── cookbookPorts.js
│   │   ├── cookbookProgressSignal.js
│   │   ├── cookbookRunning.js
│   │   ├── cookbookSchedule.js
│   │   ├── cookbookServe.js
│   │   ├── document.js
│   │   ├── documentLibrary.js
│   │   ├── dragSort.js
│   │   ├── emailInbox.js
│   │   ├── emailLibrary.js
│   │   ├── emailShared.js
│   │   ├── emojiPicker.js
│   │   ├── emojiShortcodes.js
│   │   ├── escMenuStack.js
│   │   ├── fileHandler.js
│   │   ├── galleryEditor.js
│   │   ├── gallery.js
│   │   ├── group.js
│   │   ├── init.js
│   │   ├── keyboard-shortcuts.js
│   │   ├── langIcons.js
│   │   ├── markdown.js
│   │   ├── memory.js
│   │   ├── modalManager.js
│   │   ├── modalSnap.js
│   │   ├── modelPicker.js
│   │   ├── models.js
│   │   ├── modelSort.js
│   │   ├── MODULE_SUMMARY.md
│   │   ├── notes.js
│   │   ├── package.json
│   │   ├── platform.js
│   │   ├── presets.js
│   │   ├── providerDeviceFlow.js
│   │   ├── providers.js
│   │   ├── rag.js
│   │   ├── researchSynapse.js
│   │   ├── search-chat.js
│   │   ├── search.js
│   │   ├── section-management.js
│   │   ├── sessions.js
│   │   ├── settings.js
│   │   ├── sidebar-layout.js
│   │   ├── signature.js
│   │   ├── skills.js
│   │   ├── slashAutocomplete.js
│   │   ├── slashCommands.js
│   │   ├── spinner.js
│   │   ├── storage.js
│   │   ├── streamingRenderer.js
│   │   ├── streamingSegmenter.js
│   │   ├── tasks.js
│   │   ├── theme.js
│   │   ├── tileManager.js
│   │   ├── toolWindowZOrder.js
│   │   ├── tourAutoplay.js
│   │   ├── tourHints.js
│   │   ├── tts-ai.js
│   │   ├── ui.js
│   │   ├── voiceRecorder.js
│   │   ├── windowDrag.js
│   │   ├── windowResize.js
│   │   └── workspace.js
│   ├── lib
│   │   ├── docx.umd.min.js
│   │   ├── highlight.min.js
│   │   ├── html2pdf.bundle.min.js
│   │   ├── mammoth.browser.min.js
│   │   ├── qrcode.min.js
│   │   └── xlsx.full.min.js
│   ├── app.js
│   ├── audicodelogo.png
│   ├── icon.ico
│   ├── index.html
│   ├── index.html.odysseus.bak
│   ├── login.html
│   ├── manifest.json
│   ├── style.css
│   └── sw.js
├── tests
│   ├── consent_engine
│   │   ├── test_engine_full.py
│   │   ├── test_natural_dialogue.py
│   │   └── test_zero_token_handlers.py
│   ├── conftest.py
│   ├── test_app_smoke.py
│   ├── test_mcp_and_api.py
│   ├── test_request_guard.py
│   ├── test_skill_scripts.py
│   ├── test_skills_structure.py
│   └── test_support_files.py
├── AGENTS.md
├── app.py
├── AudiCode_Desktop.bat
├── audicode_desktop.py
├── audicode.spec
├── baseline_pytest.txt
├── CHANGELOG.md
├── CONTRIBUTING.md
├── docker-compose.yml
├── Dockerfile
├── .dockerignore
├── .env
├── .env.example
├── .gitignore
├── launcher.py
├── LICENSE
├── NOTAS_FASE0.md
├── pyproject.toml
├── .python-version
├── README.es.md
├── README.md
├── requirements-dev.txt
├── requirements-optional.txt
├── requirements.txt
├── SECURITY.md
├── temp_sge.js
├── test_fase2b_live.py
├── uv.lock
└── yge_dump.js

243 directories, 822 files
```

---

## 2. Proyecto `GESTITEL`

### 2.1 Distribución de Lenguajes (Código fuente propio)

> Excluye bundles compilados/minificados en `static/assets/` y dumps de ingeniería inversa en `reverse/` (`index.min.js`, `index.formatted.js`, `index.html`), archivos `.bak*`, `package-lock.json` y dumps JSON de producción.

| Lenguaje | % (por bytes) | % (por líneas) | Archivos | Líneas | Tamaño |
|---|---:|---:|---:|---:|---:|
| **SQL** | 66.66% | 63.20% | 3 | 17,155 | 816.1 KB |
| **Python** | 25.72% | 29.11% | 11 | 7,902 | 314.9 KB |
| **JavaScript (JSX / React)** | 4.60% | 4.47% | 6 | 1,212 | 56.3 KB |
| **HTML** | 1.46% | 1.57% | 2 | 426 | 17.8 KB |
| **CSS** | 0.96% | 0.98% | 1 | 267 | 11.8 KB |
| **JavaScript** | 0.57% | 0.59% | 2 | 160 | 7.0 KB |
| **Dockerfile** | 0.03% | 0.08% | 1 | 21 | 0.4 KB |
| **TOTAL** | **100.00%** | **100.00%** | **26** | **27,143** | **1.20 MB** |

### 2.2 Distribución incluyendo Bundles Compilados e Ingeniería Inversa (`static/assets/` + `reverse/`)

| Lenguaje | % (por bytes) | % (por líneas) | Archivos | Líneas | Tamaño |
|---|---:|---:|---:|---:|---:|
| **JavaScript** | 83.72% | 78.56% | 6 | 99,797 | 6.62 MB |
| **SQL** | 10.07% | 13.50% | 3 | 17,155 | 816.1 KB |
| **Python** | 3.89% | 6.22% | 11 | 7,902 | 314.9 KB |
| **CSS** | 1.30% | 0.21% | 2 | 268 | 105.5 KB |
| **JavaScript (JSX / React)** | 0.69% | 0.95% | 6 | 1,212 | 56.3 KB |
| **HTML** | 0.32% | 0.54% | 3 | 680 | 25.6 KB |
| **Dockerfile** | 0.01% | 0.02% | 1 | 21 | 0.4 KB |
| **TOTAL** | **100.00%** | **100.00%** | **32** | **127,035** | **7.91 MB** |

### 2.3 Distribución incluyendo Configuración y Documentación (archivos propios)

| Lenguaje | % (por bytes) | % (por líneas) | Archivos | Líneas | Tamaño |
|---|---:|---:|---:|---:|---:|
| **SQL** | 66.59% | 63.06% | 3 | 17,155 | 816.1 KB |
| **Python** | 25.69% | 29.05% | 11 | 7,902 | 314.9 KB |
| **JavaScript (JSX / React)** | 4.59% | 4.46% | 6 | 1,212 | 56.3 KB |
| **HTML** | 1.46% | 1.57% | 2 | 426 | 17.8 KB |
| **CSS** | 0.96% | 0.98% | 1 | 267 | 11.8 KB |
| **JavaScript** | 0.57% | 0.59% | 2 | 160 | 7.0 KB |
| **YAML** | 0.07% | 0.14% | 1 | 37 | 0.9 KB |
| **JSON** | 0.04% | 0.08% | 1 | 23 | 0.5 KB |
| **Dockerfile** | 0.03% | 0.08% | 1 | 21 | 0.4 KB |
| **TOTAL** | **100.00%** | **100.00%** | **28** | **27,203** | **1.20 MB** |

### 2.4 Árbol de directorios (`tree`) — `GESTITEL`

```text
GESTITEL/
├── init-db
│   ├── legacy
│   │   ├── 01_schema.sql
│   │   └── 02_unsa_seeds.sql
│   └── 01_init_gestitel_db.sql
├── public
├── reverse
│   ├── index.formatted.js
│   ├── index.html
│   └── index.min.js
├── screenshots
│   ├── 01_consents_list_and_metrics.png
│   ├── 02_modal_revocacion.png
│   ├── 03_asistente_ia_conversacion.png
│   ├── 04_procesos_unsa.png
│   ├── 05_auditorias_modulo.png
│   ├── 06_gestion_documental_unsa.png
│   ├── 07_inventario_activos_unsa.png
│   ├── 08_arcop_unsa.png
│   ├── 09_auditorias_unsa.png
│   ├── 10_incidentes_unsa.png
│   ├── 11_capacitaciones_unsa.png
│   ├── 12_modal_nuevo_proceso.png
│   ├── 13_consentimiento_evidencia_modal.png
│   ├── 14_arcop_detalle_modal.png
│   ├── 15_auditoria_hallazgos_modal.png
│   ├── 16_incidente_detalle_modal.png
│   ├── 17_datos_cuenta_modal.png
│   ├── 18_revocar_consentimiento_modal.png
│   ├── 19_brecha_dashboard_unsa.png
│   ├── 20_brecha_clausulas_unsa.png
│   ├── 21_brecha_control_modal_unsa.png
│   ├── 22_brecha_anexo_a_unsa.png
│   └── 23_activos_guardado_exitoso.png
├── src
│   ├── components
│   │   ├── AIAssistantDrawer.jsx
│   │   ├── ConsentsModule.jsx
│   │   ├── NewConsentModal.jsx
│   │   └── Sidebar.jsx
│   ├── App.jsx
│   ├── index.css
│   ├── main.jsx
│   └── mockData.js
├── static
│   ├── assets
│   │   ├── index-B7ou5k7V.css
│   │   ├── index-CGN-Qghz.js
│   │   ├── index-CGN-Qghz.js.bak
│   │   └── marked.min.js
│   ├── media
│   │   ├── consents
│   │   └── documents
│   │       ├── Declaracion_de_aplicabilidad_ES.docx
│   │       ├── MAN-CONSENT-UNSA-003.docx
│   │       ├── POL-PIMS-UNSA-002.docx
│   │       ├── POL-SGSI-UNSA-001.docx
│   │       ├── PRO-ARCO-UNSA-001.docx
│   │       └── SOA-UNSA-001.docx
│   └── index.html
├── annex_a_assessments_dump.json
├── annex_a_controls_dump.json
├── asset_template.xlsx
├── consent_template.xlsx
├── db.py
├── db.py.bak_pre2a
├── docker-compose.yml
├── Dockerfile
├── .dockerignore
├── document_template.xlsx
├── excel_io.py
├── fix_route_order.py
├── generate_unsa_seeds.py
├── index.html
├── original_consents.png
├── package.json
├── package-lock.json
├── patch_bundle.py
├── patch_server_db.py
├── patch_server_fase2a.py
├── process_template.xlsx
├── production_dump.json
├── reconstructed_ai_assistant.png
├── reconstructed_consents.png
├── reconstructed_modal.png
├── requirements.txt
├── server.py
├── server.py.bak_pre2a
├── tests_templates.py
├── update_server_full_mutations.py
├── update_server_full.py
└── vite.config.js

13 directories, 80 files
```
