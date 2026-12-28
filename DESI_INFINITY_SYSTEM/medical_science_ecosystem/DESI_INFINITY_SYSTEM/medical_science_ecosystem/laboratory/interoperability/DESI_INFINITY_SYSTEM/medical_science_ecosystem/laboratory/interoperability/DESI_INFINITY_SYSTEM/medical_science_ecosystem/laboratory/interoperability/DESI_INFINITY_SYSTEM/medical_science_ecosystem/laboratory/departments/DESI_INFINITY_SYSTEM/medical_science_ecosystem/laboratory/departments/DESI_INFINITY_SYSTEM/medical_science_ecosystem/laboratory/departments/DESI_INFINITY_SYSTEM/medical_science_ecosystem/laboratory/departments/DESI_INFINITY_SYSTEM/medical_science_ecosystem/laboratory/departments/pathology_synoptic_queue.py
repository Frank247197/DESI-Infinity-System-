"""DESI∞ INFINITY SYSTEM V6.2.0 — Digital pathology cassette, stain, and sign-off queue."""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class PathologyCase:
    case_id: str
    blocks: List[str] = field(default_factory=list)
    second_read_required: bool = True
    attending_signed_off: bool = False

    def sign_off(self, attending_id: str) -> Dict[str, object]:
        if self.second_read_required and not attending_id.strip():
            return {"case_id": self.case_id, "signed": False, "reason": "MISSING_ATTENDING_ID"}
        self.attending_signed_off = True
        return {"case_id": self.case_id, "signed": True, "attending_id": attending_id}
