"""DESI Infinity System - Spinal Anatomy Intelligence (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class SpinalLevel:
    level_id: str # e.g., C1, T4, L5
    region: str # Cervical, Thoracic, Lumbar
    spinal_cord_present: bool
    safe_entry_angle_deg: float

class SpinalAnatomyIntelligence:
    def __init__(self) -> None:
        self._levels: Dict[str, SpinalLevel] = {}

    def add_level(self, level: SpinalLevel) -> None:
        self._levels[level.level_id.upper()] = level

    def get_entry_angle(self, level_id: str) -> float:
        """Provides the safe surgical trajectory to avoid the spinal cord."""
        lvl = level_id.upper()
        if lvl not in self._levels:
            raise ValueError(f"Unknown spinal level: {level_id}")
        return self._levels[lvl].safe_entry_angle_deg

    def is_cord_at_risk(self, level_id: str) -> bool:
        lvl = level_id.upper()
        if lvl not in self._levels:
            raise ValueError(f"Unknown spinal level: {level_id}")
        return self._levels[lvl].spinal_cord_present

def self_test() -> bool:
    intel = SpinalAnatomyIntelligence()
    intel.add_level(SpinalLevel("C1", "Cervical", True, 15.0))
    intel.add_level(SpinalLevel("L4", "Lumbar", False, 45.0))
    
    assert intel.get_entry_angle("c1") == 15.0
    assert intel.is_cord_at_risk("C1") is True
    assert intel.is_cord_at_risk("L4") is False
    print("spinal_anatomy_intelligence: OK")
    return True

if __name__ == "__main__":
    self_test()
