"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Pre-analytical specimen acceptance and rejection rule checks.
"""

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class SpecimenDecision:
    specimen_id: str
    accepted: bool
    reasons: List[str]


def evaluate_specimen(
    specimen_id: str,
    hemolyzed: bool = False,
    clotted: bool = False,
    volume_ml: float = 3.0,
    min_volume_ml: float = 1.0,
) -> SpecimenDecision:
    reasons: List[str] = []
    if hemolyzed:
        reasons.append("HEMOLYSED_SPECIMEN")
    if clotted:
        reasons.append("CLOTTED_SPECIMEN")
    if volume_ml < min_volume_ml:
        reasons.append("INSUFFICIENT_VOLUME")
    return SpecimenDecision(
        specimen_id=specimen_id,
        accepted=len(reasons) == 0,
        reasons=reasons,
    )
