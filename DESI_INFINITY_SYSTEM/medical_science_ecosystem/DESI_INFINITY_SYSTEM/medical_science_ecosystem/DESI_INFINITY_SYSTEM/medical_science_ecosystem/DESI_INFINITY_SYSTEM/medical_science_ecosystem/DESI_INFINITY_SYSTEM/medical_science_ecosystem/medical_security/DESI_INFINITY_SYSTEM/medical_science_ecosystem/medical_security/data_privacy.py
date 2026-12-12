import hashlib
import re

PHI_PATTERNS = [
    re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    re.compile(r"\bMRN[:\s#-]*\d+\b", re.IGNORECASE),
]


class MedicalDataPrivacy:
    def __init__(self):
        self.version = "V6.2.0"

    def redact_identifiers(self, text: str) -> str:
        cleaned = text
        for pat in PHI_PATTERNS:
            cleaned = pat.sub("[REDACTED_PHI]", cleaned)
        return cleaned

    def pseudonymize_subject(self, raw_id: str, salt: str = "DESI_V6_2_0") -> str:
        digest = hashlib.sha256(f"{salt}:{raw_id}".encode("utf-8")).hexdigest()[:16]
        return f"SUBJ_{digest}"
