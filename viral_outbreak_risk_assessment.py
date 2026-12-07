"""DESI Infinity System - Viral Outbreak Risk Assessment (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class RiskProfile:
    region_id: str
    virus_id: str
    r0: float
    vaccination_rate: float # 0.0 to 1.0
    population_density: float # people per sq km

    def __post_init__(self) -> None:
        if self.r0 < 0:
            raise ValueError("R0 must be >= 0")
        if not (0.0 <= self.vaccination_rate <= 1.0):
            raise ValueError("Vaccination rate must be 0-1")

class RiskAssessment:
    def __init__(self) -> None:
        self._profiles: Dict[str, RiskProfile] = {}

    def add(self, profile: RiskProfile) -> None:
        self._profiles[profile.region_id] = profile

    def calculate_risk_score(self, region_id: str) -> float:
        p = self._profiles[region_id]
        # Simple weighted formula: (R0 * 0.5) + (Density Factor * 0.3) - (Vaccination * 0.4)
        density_factor = min(p.population_density / 10000.0, 1.0) # Cap at 10k/km2
        score = (p.r0 * 0.5) + (density_factor * 0.3) - (p.vaccination_rate * 0.4)
        return round(max(0.0, score), 4)

    def high_risk_regions(self, threshold: float = 1.0) -> List[str]:
        return [rid for rid in self._profiles if self.calculate_risk_score(rid) >= threshold]

def self_test() -> bool:
    assessment = RiskAssessment()
    assessment.add(RiskProfile("R1", "VS_sars2", r0=5.0, vaccination_rate=0.1, population_density=5000))
    assessment.add(RiskProfile("R2", "VS_sars2", r0=5.0, vaccination_rate=0.9, population_density=5000))
    
    assert assessment.calculate_risk_score("R1") > assessment.calculate_risk_score("R2")
    assert len(assessment.high_risk_regions(1.0)) == 1
    assert assessment.high_risk_regions(1.0)[0] == "R1"
    print("viral_outbreak_risk_assessment: OK")
    return True

if __name__ == "__main__":
    self_test()
