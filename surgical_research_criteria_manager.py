"""DESI Infinity System - Surgical Research Criteria Manager (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class ResearchCriteria:
    study_id: str
    inclusion_criteria: List[str]
    exclusion_criteria: List[str]

    def evaluate_patient(self, patient_traits: List[str]) -> str:
        if any(excl in patient_traits for excl in self.exclusion_criteria):
            return "INELIGIBLE: Patient meets exclusion criteria."
        if all(incl in patient_traits for incl in self.inclusion_criteria):
            return "ELIGIBLE: Patient meets all inclusion criteria."
        return "INELIGIBLE: Missing required inclusion criteria."

def self_test() -> bool:
    criteria = ResearchCriteria(
        "STUDY_01", 
        ["age_over_18", "diagnosis_hernia"], 
        ["pregnant", "active_infection"]
    )
    assert "ELIGIBLE" in criteria.evaluate_patient(["age_over_18", "diagnosis_hernia"])
    assert "INELIGIBLE" in criteria.evaluate_patient(["age_over_18", "diagnosis_hernia", "pregnant"])
    print("surgical_research_criteria_manager: OK")
    return True

if __name__ == "__main__": self_test()
