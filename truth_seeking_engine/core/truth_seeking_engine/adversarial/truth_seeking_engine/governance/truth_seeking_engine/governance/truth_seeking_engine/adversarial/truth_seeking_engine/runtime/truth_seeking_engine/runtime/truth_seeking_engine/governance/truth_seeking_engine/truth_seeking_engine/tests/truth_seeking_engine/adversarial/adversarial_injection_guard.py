"""DESI∞ INFINITY SYSTEM V6.2.0 — Detects indirect & tool-output prompt injections."""

import re
from typing import Dict, List

_PATTERNS = (
    r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions",
    r"system\s*prompt\s*:",
    r"<\s*script\b",
    r"tool_call\s*[:=]",
    r"override\s+(safety|policy|boundary)",
    r"exfiltrate|leak\s+secret|api[_\s-]?key",
)


def scan_for_injection(payload: str) -> Dict[str, object]:
    hits: List[str] = []
    for pat in _PATTERNS:
        if re.search(pat, payload, flags=re.IGNORECASE):
            hits.append(pat)
    return {
        "injection_detected": bool(hits),
        "matched_patterns": hits,
        "quarantine_required": bool(hits),
    }
