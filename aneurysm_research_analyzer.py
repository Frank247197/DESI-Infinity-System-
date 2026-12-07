"""DESI Infinity System - Aneurysm Research Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class Aneurysm:
    aneurysm_id: str
    size_mm: float
    location: str # e.g., ACoA, PCoA, MCA
    has_sentinel_bleed: bool

class AneurysmAnalyzer:
    def calculate_rupture_risk(self, aneurysm: Aneurysm) -> str:
        if aneurysm.size_mm <= 0:
            raise ValueError("Size must be > 0")
            
        risk_score = 0
        if aneurysm.size_mm >= 7.0: risk_score += 2
        elif aneurysm.size_mm >= 4.0: risk_score += 1
        
        # Posterior circulation (PCoA, basilar) and ACoA have higher rupture risks
        if aneurysm.location in ("PCoA", "Basilar", "ACoA"): 
            risk_score += 2
            
        if aneurysm.has_sentinel_bleed:
            risk_score += 3 # Extremely high risk, imminent rupture
            
        if risk_score >= 5: return "CRITICAL: Immediate surgical clipping/coiling indicated."
        if risk_score >= 3: return "HIGH: Urgent intervention recommended."
        return "LOW: Monitor with serial imaging."

def self_test() -> bool:
    analyzer = AneurysmAnalyzer()
    
    low_risk = Aneurysm("A1", 3.0, "MCA", False)
    assert "LOW" in analyzer.calculate_rupture_risk(low_risk)
    
    critical = Aneurysm("A2", 8.0, "PCoA", True)
    assert "CRITICAL" in analyzer.calculate_rupture_risk(critical)
    print("aneurysm_research_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
