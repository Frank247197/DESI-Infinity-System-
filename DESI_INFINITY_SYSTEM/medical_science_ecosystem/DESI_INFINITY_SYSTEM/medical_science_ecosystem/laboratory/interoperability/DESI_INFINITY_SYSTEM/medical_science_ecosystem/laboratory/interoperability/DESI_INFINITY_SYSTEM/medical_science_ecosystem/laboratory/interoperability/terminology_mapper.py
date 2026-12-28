"""DESI∞ INFINITY SYSTEM V6.2.0 — LOINC, SNOMED CT, and UCUM lookup helpers."""

from typing import Dict, Optional

_LOINC_TABLE: Dict[str, Dict[str, str]] = {
    "hemoglobin": {"loinc": "718-7", "ucum": "g/dL", "snomed": "38082009"},
    "glucose": {"loinc": "2345-7", "ucum": "mg/dL", "snomed": "365812005"},
    "lactate": {"loinc": "2524-7", "ucum": "mmol/L", "snomed": "365740002"},
    "fibrinogen": {"loinc": "3255-7", "ucum": "mg/dL", "snomed": "365756002"},
}


def resolve_terminology(analyte: str) -> Optional[Dict[str, str]]:
    return _LOINC_TABLE.get(analyte.strip().lower())
