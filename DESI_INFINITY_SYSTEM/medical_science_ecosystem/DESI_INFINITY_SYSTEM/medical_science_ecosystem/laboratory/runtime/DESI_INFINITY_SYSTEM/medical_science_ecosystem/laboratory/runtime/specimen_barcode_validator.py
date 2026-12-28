"""DESI∞ INFINITY SYSTEM V6.2.0 — Specimen identifier format checker."""

from typing import Dict


def validate_barcode(barcode: str, prefix: str = "LAB-") -> Dict[str, object]:
    cleaned = barcode.strip()
    valid = cleaned.startswith(prefix) and len(cleaned) > len(prefix)
    return {"barcode": cleaned, "prefix": prefix, "valid": valid}
