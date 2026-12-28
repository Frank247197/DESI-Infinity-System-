"""DESI∞ INFINITY SYSTEM V6.2.0 — Blood bank ABO/Rh compatibility & MTP drill tracker."""

from dataclasses import dataclass
from typing import Dict, List

_COMPATIBLE_RBC: Dict[str, List[str]] = {
    "O-": ["O-"],
    "O+": ["O-", "O+"],
    "A-": ["O-", "A-"],
    "A+": ["O-", "O+", "A-", "A+"],
    "B-": ["O-", "B-"],
    "B+": ["O-", "O+", "B-", "B+"],
    "AB-": ["O-", "A-", "B-", "AB-"],
    "AB+": ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"],
}


def is_rbc_compatible(recipient_type: str, donor_type: str) -> bool:
    allowed = _COMPATIBLE_RBC.get(recipient_type.strip().upper(), [])
    return donor_type.strip().upper() in allowed


@dataclass
class MassiveTransfusionDrill:
    drill_id: str
    rbc_units_issued: int = 0
    ffp_units_issued: int = 0
    platelets_units_issued: int = 0
    adverse_reactions: List[str] = None

    def __post_init__(self) -> None:
        if self.adverse_reactions is None:
            self.adverse_reactions = []

    def issue_pack(self, rbc: int = 1, ffp: int = 1, platelets: int = 1) -> Dict[str, int]:
        self.rbc_units_issued += max(0, rbc)
        self.ffp_units_issued += max(0, ffp)
        self.platelets_units_issued += max(0, platelets)
        return {
            "rbc": self.rbc_units_issued,
            "ffp": self.ffp_units_issued,
            "platelets": self.platelets_units_issued,
        }
