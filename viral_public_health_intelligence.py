"""DESI Infinity System - Viral Public Health Intelligence (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

INTERVENTIONS = ("masking", "lockdown", "vaccination", "testing", "distancing")

@dataclass
class InterventionRecord:
    intervention_id: str
    virus_id: str
    region_id: str
    intervention_type: str
    documented_impact_pct: float # Reduction in R0 or transmission

    def __post_init__(self) -> None:
        if not self.intervention_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.intervention_type not in INTERVENTIONS:
            raise ValueError(f"Invalid intervention: {self.intervention_type}")

class PublicHealthIntelligence:
    def __init__(self) -> None:
        self._records: Dict[str, InterventionRecord] = {}

    def add(self, record: InterventionRecord) -> None:
        if record.intervention_id in self._records:
            raise ValueError(f"duplicate intervention_id: {record.intervention_id}")
        self._records[record.intervention_id] = record

    def by_region(self, region_id: str) -> List[InterventionRecord]:
        return [r for r in self._records.values() if r.region_id == region_id]

    def most_effective(self, min_impact: float = 50.0) -> List[InterventionRecord]:
        return [r for r in self._records.values() if r.documented_impact_pct >= min_impact]

    def by_type(self, intervention_type: str) -> List[InterventionRecord]:
        if intervention_type not in INTERVENTIONS:
            raise ValueError("Invalid type")
        return [r for r in self._records.values() if r.intervention_type == intervention_type]

def self_test() -> bool:
    intel = PublicHealthIntelligence()
    intel.add(InterventionRecord("I1", "VS_sars2", "NYC", "lockdown", 75.0))
    intel.add(InterventionRecord("I2", "VS_sars2", "NYC", "masking", 30.0))
    intel.add(InterventionRecord("I3", "VS_sars2", "LON", "vaccination", 90.0))
    
    assert len(intel.by_region("NYC")) == 2
    assert len(intel.most_effective(50.0)) == 2
    assert len(intel.by_type("vaccination")) == 1
    print("viral_public_health_intelligence: OK")
    return True

if __name__ == "__main__":
    self_test()
