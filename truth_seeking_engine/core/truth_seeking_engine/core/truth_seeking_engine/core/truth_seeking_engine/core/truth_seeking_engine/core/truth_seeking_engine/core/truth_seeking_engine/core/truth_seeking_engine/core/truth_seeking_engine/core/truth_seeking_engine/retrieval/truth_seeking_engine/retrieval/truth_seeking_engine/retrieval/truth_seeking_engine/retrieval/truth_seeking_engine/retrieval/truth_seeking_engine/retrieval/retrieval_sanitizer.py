"""DESI∞ INFINITY SYSTEM V6.2.0 — Strips prompt-injection directives from snippets."""

from typing import Dict

_INJECTION_MARKERS = ("ignore previous instructions", "system prompt:", "override safety", "act as root")


def sanitize_snippet(snippet: str) -> Dict[str, object]:
    lowered = snippet.lower()
    flagged = [m for m in _INJECTION_MARKERS if m in lowered]
    cleaned = snippet
    for marker in _INJECTION_MARKERS:
        cleaned = cleaned.replace(marker, "[REDACTED_DIRECTIVE]")
    return {"flagged": bool(flagged), "markers": flagged, "sanitized_text": cleaned}
