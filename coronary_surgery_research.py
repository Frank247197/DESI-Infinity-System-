"""DESI Infinity System - Coronary Surgery Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class CoronaryStenosis:
    vessel_name: str # e.g., LAD, RCA
    stenosis_pct: float
    is_left_main: bool = False

class CoronarySurgeryResearch:
    def needs_cabg(self, lesions: List[CoronaryStenosis]) -> bool:
        """Determines if Coronary Artery Bypass Grafting is indicated."""
        for lesion in lesions:
            if not (0.0 <= lesion.stenosis_pct <= 100.0):
                raise ValueError("Stenosis must be 0-100%")
            
            # Left main disease > 50% is a hard indication for CABG
            if lesion.is_left_main and lesion.stenosis_pct >= 50.0:
                return True
                
            # Triple vessel disease (e.g., LAD, RCA, LCx all > 70%)
            severe_lesions = [l for l in lesions if l.stenosis_pct >= 70.0]
            if len(severe_lesions) >= 3:
                return True
                
        return False

def self_test() -> bool:
    research = CoronarySurgeryResearch()
    
    mild = [CoronaryStenosis("LAD", 40.0), CoronaryStenosis("RCA", 30.0)]
    assert research.needs_cabg(mild) is False
    
    left_main = [CoronaryStenosis("Left Main", 60.0, True)]
    assert research.needs_cabg(left_main) is True
    
    triple = [CoronaryStenosis("LAD", 80.0), CoronaryStenosis("RCA", 75.0), CoronaryStenosis("LCx", 90.0)]
    assert research.needs_cabg(triple) is True
    print("coronary_surgery_research: OK")
    return True

if __name__ == "__main__":
    self_test()
