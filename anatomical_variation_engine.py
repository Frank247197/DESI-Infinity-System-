"""DESI Infinity System - Anatomical Variation Engine (v6.2.0).

Mastery requires adapting to anomalies. This engine alerts the surgeon 
when they encounter a known anatomical variant that deviates from the norm.
"""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class Variation:
    structure_id: str
    variant_name: str
    prevalence_pct: float
    surgical_implication: str
    danger_level: str # low, moderate, high

class AnatomicalVariationEngine:
    def __init__(self) -> None:
        self._variations: Dict[str, List[Variation]] = {}

    def register_variation(self, variation: Variation) -> None:
        self._variations.setdefault(variation.structure_id, []).append(variation)

    def get_high_danger_variations(self, structure_id: str) -> List[Variation]:
        return [v for v in self._variations.get(structure_id, []) if v.danger_level == "high"]

    def alert_surgeon(self, structure_id: str) -> str:
        high_danger = self.get_high_danger_variations(structure_id)
        if high_danger:
            return f"ALERT: High-risk variants exist for {structure_id}. Review preoperative imaging carefully."
        return "No high-risk variants known for this structure."

def self_test() -> bool:
    engine = AnatomicalVariationEngine()
    engine.register_variation(Variation("A1", "Circumflex aorta", 5.0, "Risk of catastrophic bleed", "high"))
    engine.register_variation(Variation("A2", "Bicuspid valve", 1.0, "Requires replacement instead of repair", "moderate"))
    
    assert len(engine.get_high_danger_variations("A1")) == 1
    assert "ALERT" in engine.alert_surgeon("A1")
    assert "No high-risk" in engine.alert_surgeon("A2")
    print("anatomical_variation_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
