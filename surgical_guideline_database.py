"""DESI Infinity System - Surgical Guideline Database (v6.2.0).

Holds the unbreakable rules (Standard of Care) that the AI cannot override.
"""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ClinicalGuideline:
    guideline_id: str
    organization: str # e.g., WHO, ACS
    procedure: str
    mandatory_step: str

class GuidelineDatabase:
    def __init__(self) -> None:
        self._guidelines: Dict[str, List[ClinicalGuideline]] = {}

    def add_guideline(self, gl: ClinicalGuideline) -> None:
        self._guidelines.setdefault(gl.procedure.lower(), []).append(gl)

    def get_mandatory_steps(self, procedure: str) -> List[str]:
        proc = procedure.lower()
        if proc not in self._guidelines:
            return []
        return [g.mandatory_step for g in self._guidelines[proc]]

    def verify_compliance(self, procedure: str, completed_steps: List[str]) -> bool:
        """Ensures the surgeon/AI hasn't skipped a mandated safety step."""
        required = self.get_mandatory_steps(procedure)
        return all(step in completed_steps for step in required)

def self_test() -> bool:
    db = GuidelineDatabase()
    db.add_guideline(ClinicalGuideline("G1", "WHO", "Appendectomy", "Administer prophylactic antibiotics"))
    db.add_guideline(ClinicalGuideline("G2", "ACS", "Appendectomy", "Time-out checklist before incision"))
    
    # Missing the time-out checklist
    assert db.verify_compliance("Appendectomy", ["Administer prophylactic antibiotics"]) is False
    
    # Completed all steps
    assert db.verify_compliance("Appendectomy", ["Administer prophylactic antibiotics", "Time-out checklist before incision"]) is True
    print("surgical_guideline_database: OK")
    return True

if __name__ == "__main__":
    self_test()
