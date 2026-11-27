"""Renderizador de espejos Markdown (.md) con depuración opcional de notas guía [^cN]."""

import re
from typing import Dict


def render_md_text(
    source_md: str,
    replacements: Dict[str, str],
    status: str = "B",
    strip_template_notes: bool = False,
) -> str:
    txt = source_md
    for k, v in replacements.items():
        if k in txt:
            txt = txt.replace(k, str(v))

    if strip_template_notes:
        marker = "## Notas y comentarios de la plantilla"
        if marker in txt:
            txt = txt.split(marker, 1)[0].rstrip() + "\n"
        txt = re.sub(r"\[\^c\d+\]", "", txt)
    elif status == "B" and "BORRADOR NO APROBADO" not in txt[:300]:
        banner = "> **BORRADOR NO APROBADO — NO CONSTITUYE EVIDENCIA DE CUMPLIMIENTO (ISO/IEC 27701:2025)**\n\n"
        txt = banner + txt

    return txt
