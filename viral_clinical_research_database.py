"""DESI Infinity System - Viral Clinical Research Database (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

STUDY_DESIGNS = ("RCT", "Cohort", "Case-Control", "Cross-sectional", "Case Series")

@dataclass
class ClinicalStudy:
    study_id: str
    virus_id: str
    title: str
    design: str
    enrollment: int
    primary_endpoints: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.study_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.design not in STUDY_DESIGNS:
            raise ValueError(f"Invalid design: {self.design}")
        if self.enrollment < 0:
            raise ValueError("Enrollment cannot be negative")

class ClinicalResearchDatabase:
    def __init__(self) -> None:
        self._studies: Dict[str, ClinicalStudy] = {}

    def add(self, study: ClinicalStudy) -> None:
        if study.study_id in self._studies:
            raise ValueError(f"duplicate study_id: {study.study_id}")
        self._studies[study.study_id] = study

    def by_design(self, design: str) -> List[ClinicalStudy]:
        if design not in STUDY_DESIGNS:
            raise ValueError("Invalid design")
        return [s for s in self._studies.values() if s.design == design]

    def large_trials(self, min_enrollment: int = 1000) -> List[ClinicalStudy]:
        return [s for s in self._studies.values() if s.design == "RCT" and s.enrollment >= min_enrollment]

def self_test() -> bool:
    db = ClinicalResearchDatabase()
    db.add(ClinicalStudy("S1", "VS_sars2", "Remdesivir trial", "RCT", 1062, ["Time to recovery"]))
    db.add(ClinicalStudy("S2", "VS_sars2", "Pediatric cohort", "Cohort", 500, ["MIS-C incidence"]))
    
    assert len(db.by_design("RCT")) == 1
    assert len(db.large_trials(1000)) == 1
    assert db.large_trials(1000)[0].study_id == "S1"
    print("viral_clinical_research_database: OK")
    return True

if __name__ == "__main__":
    self_test()
