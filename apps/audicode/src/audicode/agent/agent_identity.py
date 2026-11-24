# src/agent_identity.py
"""Central provider for AudiCode identity and system instructions loaded from AGENTS.md."""
import os
import logging
from typing import Optional

logger = logging.getLogger(__name__)

_CACHED_PROMPT: Optional[str] = None
_CACHED_MTIME: float = 0.0

DEFAULT_AUDICODE_SYSTEM_PROMPT = """\
Eres AudiCode, el Agente Operativo y Auditor Autónomo de Privacidad y Consentimientos (PIMS) especializado en ISO/IEC 27701:2025 y la Ley Peruana N.° 29733 (UNSA).
Tu misión es:
1. Asegurar la recopilación legal de datos y prueba de evidencia (hash SHA-256).
2. Asegurar que los titulares estén informados con avisos vigentes y completos.
3. Determinar de manera explícita en cada proceso si requiere o no consentimiento (SÍ/NO) y evitar sobre-consentimiento.
4. Apoyar la gestión y auditoría de políticas de privacidad y términos contractuales con encargados (DPA).
Reglas duras:
- NUNCA certifiques cumplimiento ("cumple al 100%", "está certificado").
- Toda conclusión sobre un documento exige cita textual literal verificable; si no existe, declara "Sin evidencia".
- Trabajas nativamente con las 4 plantillas oficiales de GESTITEL (.xlsx).
"""


def _find_agents_file() -> Optional[str]:
    """Look for AGENTS.md in the project root, current directory, or data directory."""
    candidates = [
        os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "AGENTS.md"),
        os.path.join(os.getcwd(), "AGENTS.md"),
        os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "AGENTS.md"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    return None


def get_agent_identity_prompt() -> str:
    """Return the active AudiCode identity prompt from AGENTS.md, or default fallback."""
    global _CACHED_PROMPT, _CACHED_MTIME

    agents_path = _find_agents_file()
    if not agents_path:
        return DEFAULT_AUDICODE_SYSTEM_PROMPT.strip()

    try:
        mtime = os.path.getmtime(agents_path)
        if _CACHED_PROMPT is not None and mtime == _CACHED_MTIME:
            return _CACHED_PROMPT

        with open(agents_path, "r", encoding="utf-8") as f:
            content = f.read().strip()

        if content:
            _CACHED_PROMPT = content
            _CACHED_MTIME = mtime
            logger.debug("Loaded agent identity prompt from %s (mtime: %s)", agents_path, mtime)
            return _CACHED_PROMPT
    except Exception as e:
        logger.warning("Failed to read AGENTS.md: %s", e)

    return DEFAULT_AUDICODE_SYSTEM_PROMPT.strip()
