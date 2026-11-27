"""
consent_pims_server.py
MCP Server for GESTITEL & UNSA PIMS Consent Management and Audit.
Protocol: stdio MCP Server exposing 7 tools:
1. consent_search
2. consent_create
3. consent_update
4. gestitel_template_generate
5. gestitel_template_import
6. process_check_consent
7. privacy_rag_query
"""
import asyncio
import os
import sys
import json
import hashlib
from datetime import datetime
from pathlib import Path

# Ensure audicode src/ and root are on PYTHONPATH
ROOT_DIR = str(Path(__file__).resolve().parents[4])
SRC_DIR = str(Path(__file__).resolve().parents[3])
for _p in (SRC_DIR, ROOT_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from audicode.features.consent_engine.backends import LocalSQLiteBackend, get_backend
from audicode.features.consent_engine.audit_gate import execute_audit_gate
from audicode.features.consent_engine.gestitel_templates import parse_template_xlsx, export_template_xlsx
from audicode.features.consent_engine.verifier import clasificar_cita, verificar_afirmacion
from audicode.features.consent_engine.normalize import norm

server = Server("consent_pims")
_backend = None

def get_db():
    global _backend
    if _backend is None:
        _backend = LocalSQLiteBackend()
    return _backend

@server.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="consent_search",
            description="Search consent records by DNI, subject name, consent code, privacy notice version, or status.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Free text search term"},
                    "consent_code": {"type": "string", "description": "Exact or partial consent code (e.g. CONS-2026-UNSA-001)"},
                    "dni": {"type": "string", "description": "Subject DNI / identification number"},
                    "subject_name": {"type": "string", "description": "Name or surname of the data subject"},
                    "notice_version": {"type": "string", "description": "Code or version of the privacy notice (e.g. POL-UNSA-BIEN-v2.0)"},
                    "status": {"type": "string", "enum": ["O", "N", "R", "E"], "description": "Status: O (Otorgado), N (No otorgado), R (Revocado), E (Expirado)"},
                },
            },
        ),
        Tool(
            name="consent_create",
            description="Register a new consent record, calculate evidence hash, execute Audit-on-Write gate, and persist.",
            inputSchema={
                "type": "object",
                "properties": {
                    "titular": {
                        "type": "object",
                        "description": "Data subject info: data_subject_id (DNI), data_subject_name, email, phone, is_minor, representative_name, representative_dni",
                        "required": ["data_subject_id", "data_subject_name"]
                    },
                    "tratamiento": {
                        "type": "object",
                        "description": "Processing info: purpose, process_code, purpose_category, legal_basis, privacy_notice_version",
                        "required": ["purpose", "privacy_notice_version"]
                    },
                    "evidencia": {
                        "type": "object",
                        "description": "Evidence info: capture_method (D/W/P), granted_at, expires_at, status (O/N/R/E), ip_address, evidence_url, evidence_hash"
                    },
                    "actor": {"type": "string", "description": "Auditor or system user performing the action", "default": "agente_pims"}
                },
                "required": ["titular", "tratamiento"]
            },
        ),
        Tool(
            name="consent_update",
            description="Update or modify an existing consent record by DNI, code, or fuzzy name (e.g. 'ria Sofía Quispe Mamani' -> status 'N'), executing the Audit-on-Write gate and logging history.",
            inputSchema={
                "type": "object",
                "properties": {
                    "locator": {"type": "string", "description": "DNI, consent code, or partial subject name to locate the consent"},
                    "patch": {
                        "type": "object",
                        "description": "Fields to update, e.g. {'status': 'N'} or {'purpose': '...'}"
                    },
                    "reason": {"type": "string", "description": "Reason for modification"},
                    "actor": {"type": "string", "description": "Actor executing modification", "default": "agente_pims"}
                },
                "required": ["locator", "patch"]
            },
        ),
        Tool(
            name="gestitel_template_generate",
            description="Export system records into any of the 4 official GESTITEL templates (.xlsx): document (7 cols), process (7 cols), asset (22 cols), consent (19 cols).",
            inputSchema={
                "type": "object",
                "properties": {
                    "template_type": {"type": "string", "enum": ["document", "process", "asset", "consent"], "description": "Official template type"},
                    "output_filename": {"type": "string", "description": "Optional custom filename inside data/exports/"}
                },
                "required": ["template_type"]
            },
        ),
        Tool(
            name="gestitel_template_import",
            description="Import and audit records from an official GESTITEL .xlsx template file, executing compliance rules.",
            inputSchema={
                "type": "object",
                "properties": {
                    "template_type": {"type": "string", "enum": ["document", "process", "asset", "consent"], "description": "Official template type"},
                    "file_path": {"type": "string", "description": "Absolute or workspace path to the .xlsx file"},
                    "run_audit": {"type": "boolean", "description": "Whether to run audit gate during import", "default": True}
                },
                "required": ["template_type", "file_path"]
            },
        ),
        Tool(
            name="process_check_consent",
            description="Verify if a university process explicitly requires data subject consent (SÍ / NO), its legal basis (art. 12-14 Ley 29733), and citation.",
            inputSchema={
                "type": "object",
                "properties": {
                    "process_code_or_text": {"type": "string", "description": "Process code (e.g. PROC-UNSA-01) or process name/description"}
                },
                "required": ["process_code_or_text"]
            },
        ),
        Tool(
            name="privacy_rag_query",
            description="Semantic/FTS5 text search over Privacy Notices and DPAs, strictly validated against the Zero Certification Rule, literal citations, and 3-namespace isolation.",
            inputSchema={
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "Question or topic to consult in privacy policies"},
                    "doc_code": {"type": "string", "description": "Optional specific document code to restrict search (e.g. POL-UNSA-BIEN-v2.0)"},
                    "namespace": {"type": "string", "description": "RAG namespace (default: ns:evidencia_institucional)", "default": "ns:evidencia_institucional"}
                },
                "required": ["question"]
            },
        ),
        Tool(
            name="pims_template_catalog",
            description="Lists the 39 ISO/IEC 27701:2025 master templates filtered by PIMS role (CONTROLLER, PROCESSOR, BOTH) or file_type.",
            inputSchema={
                "type": "object",
                "properties": {
                    "role": {"type": "string", "description": "Optional role filter: CONTROLLER, PROCESSOR, BOTH"},
                    "file_type": {"type": "string", "description": "Optional file_type filter: docx, xlsx, md"}
                },
            },
        ),
        Tool(
            name="pims_template_instantiate",
            description="Instantiates an ISO/IEC 27701:2025 template into a draft ('B') document with organization context and comment/placeholder tracking.",
            inputSchema={
                "type": "object",
                "properties": {
                    "template_slug": {"type": "string", "description": "Slug of the template from template_manifest.json"},
                    "context": {"type": "object", "description": "Key-value pairs for placeholder replacement"},
                    "strip_template_notes": {"type": "boolean", "default": False}
                },
                "required": ["template_slug"]
            },
        ),
        Tool(
            name="pims_template_audit",
            description="Runs forensic multi-rubric audit and R-023 placeholder/comment scan on a PIMS document path or raw content.",
            inputSchema={
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Path to .docx, .xlsx, .pdf, or .md file"},
                    "doc_type": {"type": "string", "default": "auto"}
                },
                "required": ["file_path"]
            },
        ),
        Tool(
            name="pims_template_remediate",
            description="Generates deterministic model clauses from ISO/IEC 27701:2025 templates (#30, #34, #31, #37) to remediate document gaps (0 tokens).",
            inputSchema={
                "type": "object",
                "properties": {
                    "template_slug": {"type": "string"},
                    "gaps": {"type": "array", "items": {"type": "string"}}
                },
                "required": ["template_slug"]
            },
        ),
        Tool(
            name="pims_excel_sync",
            description="Bilateral sync between GESTITEL/AudiCode JSON records and ISO/IEC 27701:2025 .xlsx workbooks (#15, #16, #28, #32, #33, #38) preserving 100% formulas.",
            inputSchema={
                "type": "object",
                "properties": {
                    "slug": {"type": "string", "description": "Excel template slug or order number"},
                    "direction": {"type": "string", "enum": ["export", "import"], "default": "export"},
                    "file_path": {"type": "string"},
                    "records": {"type": "array", "items": {"type": "object"}}
                },
                "required": ["slug"]
            },
        ),
        Tool(
            name="pims_soa_generate",
            description="Generates the ISO/IEC 27701:2025 Statement of Applicability (#15 SoA) applying role 4.1 (A.1 Controller / A.2 Processor / A.3 Common).",
            inputSchema={
                "type": "object",
                "properties": {
                    "role": {"type": "string", "enum": ["BOTH", "CONTROLLER", "PROCESSOR"], "default": "BOTH"},
                    "output_path": {"type": "string"}
                },
            },
        ),
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    db = get_db()

    # 1. consent_search
    if name == "consent_search":
        q = arguments.get("query")
        code = arguments.get("consent_code")
        dni = arguments.get("dni")
        sub_name = arguments.get("subject_name")
        notice = arguments.get("notice_version")
        status = arguments.get("status")

        query_term = q or sub_name
        results = db.search_consents(
            query=query_term,
            dni=dni,
            code=code,
            status=status,
            notice_version=notice
        )
        return [TextContent(type="text", text=json.dumps({"total": len(results), "consents": results}, indent=2, ensure_ascii=False))]

    # 2. consent_create
    elif name == "consent_create":
        titular = arguments.get("titular", {})
        tratamiento = arguments.get("tratamiento", {})
        evidencia = arguments.get("evidencia", {})
        actor = arguments.get("actor", "agente_pims")

        # Generate code if missing
        dni = titular.get("data_subject_id", "00000000")
        all_c = db.get_all_consents()
        next_num = len(all_c) + 1
        code = evidencia.get("consent_code") or f"CONS-2026-UNSA-{next_num:03d}"

        granted_at = evidencia.get("granted_at") or datetime.now().isoformat()
        expires_at = evidencia.get("expires_at")
        ev_hash = evidencia.get("evidence_hash")
        if not ev_hash:
            ev_hash = hashlib.sha256(f"{code}:{dni}:{granted_at}".encode("utf-8")).hexdigest()

        consent_dict = {
            "consent_code": code,
            "data_subject_id": dni,
            "data_subject_name": titular.get("data_subject_name"),
            "email": titular.get("email"),
            "phone": titular.get("phone"),
            "purpose": tratamiento.get("purpose"),
            "purpose_category": tratamiento.get("process_code") or tratamiento.get("purpose_category"),
            "legal_basis": tratamiento.get("legal_basis"),
            "privacy_notice_version": tratamiento.get("privacy_notice_version"),
            "capture_method": evidencia.get("capture_method", "D"),
            "granted_at": granted_at,
            "expires_at": expires_at,
            "revoked_at": evidencia.get("revoked_at"),
            "evidence_type": evidencia.get("evidence_type", "DIGITAL"),
            "ip_address": evidencia.get("ip_address"),
            "evidence_url": evidencia.get("evidence_url"),
            "observations": evidencia.get("observations", ""),
            "status": evidencia.get("status", "O"),
            "evidence_file_name": evidencia.get("evidence_file_name", f"{code}_evidencia.pdf"),
            "evidence_hash": ev_hash,
        }

        verdict, audited = execute_audit_gate(consent_dict, db, persist_history=False, actor=actor)
        db.upsert_consent(audited)
        db.add_history_entry(
            consent_code=code,
            action="consent_create",
            actor=actor,
            details=f"Registro creado. {verdict.summary}"
        )

        return [TextContent(type="text", text=json.dumps({
            "success": True,
            "consent_code": code,
            "status": audited.get("status"),
            "audit_verdict": verdict.model_dump(),
            "observations": audited.get("observations")
        }, indent=2, ensure_ascii=False))]

    # 3. consent_update
    elif name == "consent_update":
        locator = arguments.get("locator", "")
        patch = arguments.get("patch", {})
        reason = arguments.get("reason", "Actualización solicitada")
        actor = arguments.get("actor", "agente_pims")

        record = db.find_consent_fuzzy(locator)
        if not record:
            return [TextContent(type="text", text=json.dumps({"error": f"No se encontró ningún consentimiento que coincida con '{locator}'"}))]

        code = record["consent_code"]
        old_status = record.get("status")
        updated = dict(record)
        updated.update(patch)

        if patch.get("status") == "R" and not updated.get("revoked_at"):
            updated["revoked_at"] = datetime.now().date().isoformat()

        verdict, audited = execute_audit_gate(updated, db, persist_history=False, actor=actor)
        db.upsert_consent(audited)
        db.add_history_entry(
            consent_code=code,
            action=f"update:{patch.get('status', 'modified')}",
            actor=actor,
            details=f"Motivo: {reason}. {verdict.summary}"
        )

        return [TextContent(type="text", text=json.dumps({
            "success": True,
            "consent_code": code,
            "data_subject_name": audited.get("data_subject_name"),
            "old_status": old_status,
            "new_status": audited.get("status"),
            "audit_verdict": verdict.model_dump(),
            "observations": audited.get("observations")
        }, indent=2, ensure_ascii=False))]

    # 4. gestitel_template_generate
    elif name == "gestitel_template_generate":
        k = arguments.get("template_type")
        fname = arguments.get("output_filename") or f"export_{k}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        export_dir = os.path.join(ROOT_DIR, "data", "exports")
        os.makedirs(export_dir, exist_ok=True)
        out_path = os.path.join(export_dir, fname)

        if k == "consent":
            rows = db.get_all_consents()
        elif k == "document":
            rows = db.get_all_documents()
        elif k == "process":
            rows = db.get_all_processes()
        elif k == "asset":
            rows = db.get_all_assets()
        else:
            return [TextContent(type="text", text=json.dumps({"error": f"Tipo de plantilla inválido: {k}"}))]

        export_template_xlsx(k, rows, out_path)
        return [TextContent(type="text", text=json.dumps({
            "success": True,
            "template_type": k,
            "exported_file": out_path,
            "row_count": len(rows)
        }, indent=2))]

    # 5. gestitel_template_import
    elif name == "gestitel_template_import":
        k = arguments.get("template_type")
        fpath = arguments.get("file_path")
        run_audit = arguments.get("run_audit", True)

        if not fpath or not os.path.exists(fpath):
            return [TextContent(type="text", text=json.dumps({"error": f"Archivo no encontrado: {fpath}"}))]

        rows = parse_template_xlsx(fpath, k)
        imported = 0
        findings_total = 0

        for r in rows:
            if k == "consent":
                if run_audit:
                    verdict, audited = execute_audit_gate(r, db, persist_history=False, actor="import_mcp")
                    findings_total += len(verdict.findings)
                    db.upsert_consent(audited)
                else:
                    db.upsert_consent(r)
            elif k == "document":
                db.upsert_document(r)
            elif k == "process":
                db.upsert_process(r)
            elif k == "asset":
                db.upsert_asset(r)
            imported += 1

        return [TextContent(type="text", text=json.dumps({
            "success": True,
            "template_type": k,
            "imported_rows": imported,
            "total_findings_detected": findings_total
        }, indent=2))]

    # 6. process_check_consent
    elif name == "process_check_consent":
        proc_input = arguments.get("process_code_or_text", "").strip()
        procs = db.get_all_processes()
        target = None
        for p in procs:
            if p.get("code") and p["code"].lower() == proc_input.lower():
                target = p
                break
            if p.get("name") and norm(proc_input) in norm(p["name"]):
                target = p
                break

        if not target:
            return [TextContent(type="text", text=json.dumps({"error": f"Proceso no encontrado para '{proc_input}'"}))]

        req = target.get("requires_consent") == 1
        req_str = "SÍ" if req else "NO"
        basis = target.get("legal_basis") or ("Consentimiento libre, expreso e informado" if req else "Obligación legal / Relación contractual")
        law = "Art. 12-13 Ley N.° 29733" if req else "Art. 14 num. 1 y 5 Ley N.° 29733 (Excepciones)"
        citation = f"Proceso {target.get('code')}: {target.get('name')}."

        return [TextContent(type="text", text=json.dumps({
            "process_code": target.get("code"),
            "process_name": target.get("name"),
            "requiere_consentimiento": req_str,
            "base_legal": basis,
            "articulo_ley": law,
            "cita_literal": citation,
            "tipo_proceso": target.get("type"),
            "area_responsable": target.get("area")
        }, indent=2, ensure_ascii=False))]

    # 7. privacy_rag_query
    elif name == "privacy_rag_query":
        q = arguments.get("question", "")
        doc_code = arguments.get("doc_code")
        rag_ns = arguments.get("namespace") or "ns:evidencia_institucional"

        fragments = db.search_doc_fragments(q, doc_code=doc_code)
        all_docs = {d["code"]: d.get("content_md") or "" for d in db.get_all_documents() if d.get("code")}

        # Build citation check
        best_fragment = fragments[0] if fragments else None
        citation_text = ""
        verification = {"resultado": "Sin evidencia", "clasificacion_cita": "no_literal", "es_valida": False, "rag_namespace": rag_ns}

        if best_fragment:
            citation_text = best_fragment.get("fragment_text", "").strip()[:200]
            target_doc = best_fragment.get("doc_code")
            verification = verificar_afirmacion(
                afirmacion=f"El documento {target_doc} aborda la consulta planteada.",
                cita=citation_text[:100],
                doc_code=target_doc,
                docs_catalog=all_docs,
                rag_namespace=rag_ns,
            )

        return [TextContent(type="text", text=json.dumps({
            "question": q,
            "namespace": rag_ns,
            "fragments_found": len(fragments),
            "top_match": best_fragment,
            "verification": verification
        }, indent=2, ensure_ascii=False))]

    # 8. pims_template_catalog
    elif name == "pims_template_catalog":
        from audicode.features.consent_engine.pims_engine import get_templates_root, load_manifest
        templates_root = str(get_templates_root())
        manifest = load_manifest(templates_root)
        items = manifest.get("templates", [])
        role = (arguments.get("role") or "").upper()
        ftype = (arguments.get("file_type") or "").lower()
        role_map = {"CONTROLLER": ("A", "C", "BOTH", "CONTROLLER"), "PROCESSOR": ("A", "P", "BOTH", "PROCESSOR"), "BOTH": ("A", "C", "P", "BOTH", "CONTROLLER", "PROCESSOR")}
        if role and role != "ALL":
            allowed_r = role_map.get(role, (role, "A", "BOTH"))
            items = [t for t in items if (t.get("pims_role") or t.get("role_scope") or "A") in allowed_r]
        if ftype and ftype != "all":
            items = [t for t in items if (t.get("file_format") or t.get("file_type")) == ftype]
        return [TextContent(type="text", text=json.dumps({"total": len(items), "templates": items}, indent=2, ensure_ascii=False))]

    # 9. pims_template_instantiate
    elif name == "pims_template_instantiate":
        from audicode.features.consent_engine.pims_engine import instantiate_template
        templates_root = os.getenv(
            "PIMS_TEMPLATES_ROOT",
            os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "..", "docs", "templates", "iso-27701-2025")),
        )
        out_dir = os.getenv("PIMS_INSTANCES_DIR", os.path.join(os.path.dirname(templates_root), "_instances_tmp"))
        res = instantiate_template(
            slug=arguments["template_slug"],
            context=arguments.get("context") or {},
            output_dir=out_dir,
            templates_root=templates_root,
            strip_template_notes=bool(arguments.get("strip_template_notes", False)),
        )
        return [TextContent(type="text", text=json.dumps(res, indent=2, ensure_ascii=False))]

    # 10. pims_template_audit
    elif name == "pims_template_audit":
        from audicode.features.consent_engine.document_auditor import audit_document_bytes
        fpath = arguments["file_path"]
        if not os.path.isfile(fpath):
            return [TextContent(type="text", text=json.dumps({"success": False, "error": f"Archivo no encontrado: {fpath}"}))]
        with open(fpath, "rb") as f:
            content = f.read()
        res = audit_document_bytes(content, os.path.basename(fpath), doc_type=arguments.get("doc_type", "auto"))
        return [TextContent(type="text", text=json.dumps(res, indent=2, ensure_ascii=False))]

    # 11. pims_template_remediate
    elif name == "pims_template_remediate":
        from audicode.features.consent_engine.deterministic_handlers import remediate_template_gaps
        res = remediate_template_gaps(arguments["template_slug"], arguments.get("gaps") or [])
        return [TextContent(type="text", text=json.dumps(res, indent=2, ensure_ascii=False))]

    # 12. pims_excel_sync
    elif name == "pims_excel_sync":
        from audicode.features.consent_engine.pims_engine import export_records_to_workbook, import_records_from_workbook, load_manifest
        templates_root = os.getenv(
            "PIMS_TEMPLATES_ROOT",
            os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "..", "docs", "templates", "iso-27701-2025")),
        )
        manifest = load_manifest(templates_root)
        slug = arguments["slug"]
        tpl = next((t for t in manifest.get("templates", []) if t.get("slug") == slug or str(t.get("id") or t.get("order_index")) == str(slug)), None)
        fmt = (tpl.get("file_format") or tpl.get("file_type")) if tpl else None
        if not tpl or fmt != "xlsx":
            return [TextContent(type="text", text=json.dumps({"success": False, "error": f"Plantilla Excel no encontrada: {slug}"}))]
        rel_path = tpl.get("source_office_path") or tpl.get("relative_path", "")
        direction = arguments.get("direction", "export")
        if direction == "import":
            fpath = arguments.get("file_path") or os.path.join(templates_root, rel_path)
            recs = import_records_from_workbook(fpath, tpl.get("excel_spec"))
            return [TextContent(type="text", text=json.dumps({"success": True, "count": len(recs), "records": recs}, indent=2, ensure_ascii=False))]
        else:
            src_path = os.path.join(templates_root, rel_path)
            out_path = arguments.get("file_path") or os.path.join(os.path.dirname(templates_root), "_instances_tmp", os.path.basename(src_path))
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            res = export_records_to_workbook(src_path, out_path, arguments.get("records") or [], tpl.get("excel_spec"))
            return [TextContent(type="text", text=json.dumps(res, indent=2, ensure_ascii=False))]

    # 13. pims_soa_generate
    elif name == "pims_soa_generate":
        from audicode.features.consent_engine.pims_engine import generate_soa_workbook, load_manifest
        templates_root = os.getenv(
            "PIMS_TEMPLATES_ROOT",
            os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "..", "docs", "templates", "iso-27701-2025")),
        )
        manifest = load_manifest(templates_root)
        tpl15 = next((t for t in manifest.get("templates", []) if (t.get("id") or t.get("order_index")) == 15 or t.get("slug") == "tpl-soa-full"), None)
        if not tpl15:
            return [TextContent(type="text", text=json.dumps({"success": False, "error": "Plantilla #15 SoA no encontrada"}))]
        rel_path = tpl15.get("source_office_path") or tpl15.get("relative_path", "")
        src_path = os.path.join(templates_root, rel_path)
        out_path = arguments.get("output_path") or os.path.join(os.path.dirname(templates_root), "_instances_tmp", "SoA_UNSA_Generated.xlsx")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        res = generate_soa_workbook(src_path, out_path, role=arguments.get("role", "BOTH"))
        return [TextContent(type="text", text=json.dumps(res, indent=2, ensure_ascii=False))]

    return [TextContent(type="text", text=f"Unknown tool: {name}")]

async def run():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(run())
