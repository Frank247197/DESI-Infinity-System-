"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

De-identification and sensitive-field redaction helpers for MedicalDataPrivacy.
"""

from typing import Any, Dict, Iterable

DEFAULT_SENSITIVE_FIELDS = frozenset({"patient_name", "patient_id", "mrn", "dob", "ssn", "email", "phone"})


def redact_payload(payload: Dict[str, Any], extra_fields: Iterable[str] = ()) -> Dict[str, Any]:
    blocked = set(DEFAULT_SENSITIVE_FIELDS) | {f.lower() for f in extra_fields}
    return {
        key: ("[REDACTED]" if key.lower() in blocked else value)
        for key, value in payload.items()
    }
