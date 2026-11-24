"""
Text Normalization Utilities
NFKC normalization, quote sanitization, whitespace compression, and Markdown stripping.
"""
import re
import unicodedata

def norm(t: str) -> str:
    """
    Normalizes a text string for literal comparison:
    - Unicode NFKC
    - Curly quotes and apostrophes to standard ASCII
    - Strips markdown formatting markers (*, _, `, #, >)
    - Replaces table delimiters and colons with spaces
    - Collapses multiple whitespace characters to a single space
    - Converts to lowercase and trims
    """
    if not t:
        return ""
    t = unicodedata.normalize("NFKC", str(t))
    t = t.replace("“", '"').replace("”", '"').replace("«", '"').replace("»", '"').replace("’", "'")
    # Remove Markdown markers without leaving extra spaces
    t = re.sub(r"[*_`#>]", "", t)
    # Convert table borders and 'Field: value' delimiters to spaces
    t = re.sub(r"[|:]", " ", t)
    return re.sub(r"\s+", " ", t).strip().lower()

def strip_accents(t: str) -> str:
    """Removes diacritics / accents for unaccented search."""
    if not t:
        return ""
    t = unicodedata.normalize("NFD", str(t))
    return "".join(c for c in t if unicodedata.category(c) != "Mn")
