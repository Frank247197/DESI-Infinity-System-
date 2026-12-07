"""DESI Infinity System - Vascular Anatomy Database (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class Vessel:
    vessel_id: str
    name: str
    diameter_mm: float
    is_critical_branch: bool # e.g., carotid, renal

class VascularAnatomyDB:
    def __init__(self) -> None:
        self._vessels: Dict[str, Vessel] = {}

    def add_vessel(self, vessel: Vessel) -> None:
        if vessel.diameter_mm <= 0:
            raise ValueError("Vessel diameter must be positive")
        self._vessels[vessel.vessel_id] = vessel

    def get_critical_vessels(self) -> List[Vessel]:
        return [v for v in self._vessels.values() if v.is_critical_branch]

    def get_by_min_diameter(self, min_mm: float) -> List[Vessel]:
        """Finds vessels large enough for a specific catheter or graft."""
        return [v for v in self._vessels.values() if v.diameter_mm >= min_mm]

def self_test() -> bool:
    db = VascularAnatomyDB()
    db.add_vessel(Vessel("A1", "Aorta", 25.0, True))
    db.add_vessel(Vessel("A2", "Common Carotid", 6.0, True))
    db.add_vessel(Vessel("A3", "Radial Artery", 2.5, False))
    
    assert len(db.get_critical_vessels()) == 2
    assert len(db.get_by_min_diameter(5.0)) == 2
    print("vascular_anatomy_database: OK")
    return True

if __name__ == "__main__":
    self_test()
