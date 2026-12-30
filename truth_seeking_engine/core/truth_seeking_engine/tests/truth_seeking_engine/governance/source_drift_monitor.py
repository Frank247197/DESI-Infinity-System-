"""DESI∞ INFINITY SYSTEM V6.2.0 — Flags silent content/hash mutations on cited URLs."""

from typing import Dict


def detect_source_drift(url: str, previous_sha256: str, current_sha256: str) -> Dict[str, object]:
    drifted = previous_sha256.strip().lower() != current_sha256.strip().lower()
    return {
        "url": url,
        "drifted": drifted,
        "action": "REVERIFY_CLAIM_AND_DEMOTE" if drifted else "KEEP_VERIFIED",
    }
