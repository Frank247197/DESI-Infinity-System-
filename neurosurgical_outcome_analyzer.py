"""DESI Infinity System - Neurosurgical Outcome Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class OutcomeRecord:
    record_id: str
    preop_mrs: int # Modified Rankin Scale 0-6
    postop_mrs: int 

class NeurosurgicalOutcome:
    def analyze_improvement(self, record: OutcomeRecord) -> str:
        if not (0 <= record.preop_mrs <= 6 and 0 <= record.postop_mrs <= 6):
            raise ValueError("mRS scores must be between 0 and 6")
            
        diff = record.preop_mrs - record.postop_mrs
        
        if diff >= 2:
            return "EXCELLENT: Significant functional improvement."
        elif diff == 1:
            return "GOOD: Mild functional improvement."
        elif diff == 0:
            return "STABLE: No change in disability."
        return "POOR: Functional decline post-surgery."

def self_test() -> bool:
    analyzer = NeurosurgicalOutcome()
    
    excellent = OutcomeRecord("O1", 4, 1)
    assert "EXCELLENT" in analyzer.analyze_improvement(excellent)
    
    poor = OutcomeRecord("O2", 1, 3)
    assert "POOR" in analyzer.analyze_improvement(poor)
    print("neurosurgical_outcome_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
