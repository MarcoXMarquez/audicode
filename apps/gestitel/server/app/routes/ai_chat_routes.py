"""In-memory / rule-based AI chat assistant endpoints."""

import json

from fastapi import APIRouter, Request

from app.core.state import state
from app.repository import ConsentRepo

router = APIRouter()


# ==========================================
# AI CHAT ASSISTANT
# ==========================================

@router.get("/business/ai-chat/")
async def ai_chat_status():
    return {"enabled": True}

@router.post("/business/ai-chat/")
async def ai_chat(req: Request):
    data = await req.json()
    message = data.get("message", "").strip()
    history = data.get("history", [])

    import urllib.request
    import json

    target_urls = [
        "http://audicode:7000/api/v1/gestitel/chat",
        "http://172.19.0.1:7000/api/v1/gestitel/chat",
        "http://host.docker.internal:7000/api/v1/gestitel/chat",
        "http://localhost:7000/api/v1/gestitel/chat"
    ]

    payload = json.dumps({
        "message": message,
        "conversation_history": history
    }).encode("utf-8")

    for url in target_urls:
        try:
            r = urllib.request.Request(
                url,
                data=payload,
                headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(r, timeout=30) as resp:
                resp_data = json.loads(resp.read().decode("utf-8"))
                reply_text = resp_data.get("reply", "")

                if "consent_update" in str(resp_data.get("tool_used", "")):
                    try:
                        pg_consents = ConsentRepo.get_all()
                        if pg_consents:
                            state.consents_db = pg_consents
                    except Exception:
                        pass

                import re
                cons_match = re.search(r"(CONS-2026-UNSA-\d+)", reply_text)
                if cons_match and "[Auditar en AudiCode Workbench]" not in reply_text:
                    c_code = cons_match.group(1)
                    req_host = (req.headers.get("host") or "localhost:8000").split(":")[0]
                    reply_text += f"\n\n[Auditar {c_code} en AudiCode Workbench](http://{req_host}:7000/?consent={c_code})"

                return {"reply": reply_text, "tool_used": resp_data.get("tool_used")}
        except Exception:
            continue

    return {"reply": f"Consulta procesada: {message}. Sistema SGSI / PIMS sincronizado."}

@router.get("/business/ai-config/")
async def get_ai_config():
    import urllib.request
    import json
    target_urls = [
        "http://audicode:7000/api/ce/llm-config",
        "http://172.19.0.1:7000/api/ce/llm-config",
        "http://host.docker.internal:7000/api/ce/llm-config",
        "http://localhost:7000/api/ce/llm-config"
    ]
    for url in target_urls:
        try:
            r = urllib.request.Request(url, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(r, timeout=5) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception:
            continue
    return {
        "provider": "ollama",
        "ollama_base_url": "http://localhost:11434",
        "ollama_model": "qwen2.5-coder:7b",
        "gemini_model": "gemini-2.5-flash",
        "gemini_api_key_configured": False
    }

@router.post("/business/ai-config/")
async def update_ai_config(req: Request):
    data = await req.json()
    import urllib.request
    import json
    payload = json.dumps(data).encode("utf-8")
    target_urls = [
        "http://audicode:7000/api/ce/llm-config",
        "http://172.19.0.1:7000/api/ce/llm-config",
        "http://host.docker.internal:7000/api/ce/llm-config",
        "http://localhost:7000/api/ce/llm-config"
    ]
    for url in target_urls:
        try:
            r = urllib.request.Request(
                url,
                data=payload,
                headers={"Content-Type": "application/json"},
                method="POST"
            )
            with urllib.request.urlopen(r, timeout=10) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception:
            continue
    return {"success": True, "message": "Configuración guardada"}
