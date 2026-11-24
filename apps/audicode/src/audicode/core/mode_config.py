"""
Mode Configuration for AudiCode (Consent PIMS Mode vs Full Odysseus Mode).
Provides feature gating to selectively deactivate non-privacy routers,
tools, background tasks, and MCP servers without deleting files.
"""
import os
from typing import Set

def get_current_mode() -> str:
    return os.getenv("AUDICODE_MODE", "consent").lower().strip()

def is_consent_mode() -> bool:
    return get_current_mode() == "consent"

# Allowed routers in consent mode (all others return 404 / are not mounted)
ALLOWED_CONSENT_ROUTERS: Set[str] = {
    "auth",
    "upload",
    "session",
    "memory",
    "skills",
    "chat",
    "history",
    "preset",
    "diagnostics",
    "cleanup",
    "personal",
    "embedding",
    "model",
    "document",
    "prefs",
    "backup",
    "mcp",
    "api_token",
    "consent_agent",
}

# Explicitly disabled in consent mode:
# emoji, admin_wipe, research, search, copilot, chatgpt_subscription,
# tts, stt, signature, gallery, editor_draft, task, assistant,
# calendar, shell, cookbook, workspace, hwfit, compare, font,
# webhook, note, email, codex, claude, vault, contacts, companion.

def is_router_enabled(router_name: str) -> bool:
    if not is_consent_mode():
        return True
    return router_name.lower().strip() in ALLOWED_CONSENT_ROUTERS

# Allowed tools in consent mode (excludes bash, python, web_search, email, cookbook, etc.)
ALLOWED_CONSENT_TOOLS: Set[str] = {
    "read_file",
    "create_document",
    "update_document",
    "edit_document",
    "suggest_document",
    "manage_documents",
    "ask_user",
    "update_plan",
    "manage_session",
    "list_sessions",
    "manage_skills",
    "manage_memory",
    # Consent MCP & RAG tools
    "consent_search",
    "consent_create",
    "consent_update",
    "gestitel_template_generate",
    "gestitel_template_import",
    "process_check_consent",
    "privacy_rag_query",
    "rag_search",
}

# Allowed skills in consent mode
ALLOWED_CONSENT_SKILLS: Set[str] = {
    "consent-validator",
    "privacy-policy-reviewer",
    "processor-contract-validator",
    "consent-process-determination",
    "consent-validity-checker",
    "consent-ledger-auditor",
    "consent-audit-on-write",
    "privacy-notice-reviewer",
    "processor-terms-reviewer",
}

# Allowed builtin MCP servers in consent mode
ALLOWED_BUILTIN_MCP: Set[str] = {
    "rag",
    "consent_pims",
}
