"""DESI Infinity System - Vascular Outcome Analyzer (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class BypassOutcome:
    months_followup: int
    is_patent: bool
    patient_alive: bool

    def primary_patency_success(self) -> str:
        if not self.patient_alive: return "MORTALITY"
        if self.is_patent and self.months_followup >= 12:
            return "SUCCESS: 1-year primary patency achieved."
        return "FAILURE: Graft occluded."

def self_test() -> bool:
    assert "SUCCESS" in BypassOutcome(12, True, True).primary_patency_success()
    assert "FAILURE" in BypassOutcome(6, False, True).primary_patency_success()
    print("vascular_outcome_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
