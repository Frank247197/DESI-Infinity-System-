"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Produces lightweight deterministic content tags for non-cryptographic indexing.
"""

import hashlib


def digest_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()
