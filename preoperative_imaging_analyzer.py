"""DESI Infinity System - Preoperative Imaging Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ImageFeature:
    feature_name: str
    coordinates_mm: tuple[float, float, float]
    is_critical_structure: bool

class PreoperativeAnalyzer:
    def __init__(self) -> None:
        self._patient_scans: Dict[str, List[ImageFeature]] = {}

    def load_scan(self, patient_id: str, features: List[ImageFeature]) -> None:
        self._patient_scans[patient_id] = features

    def find_critical_structures(self, patient_id: str) -> List[ImageFeature]:
        if patient_id not in self._patient_scans:
            raise ValueError("No scan loaded for patient")
        return [f for f in self._patient_scans[patient_id] if f.is_critical_structure]

    def is_trajectory_safe(self, patient_id: str, tool_x: float, tool_y: float, tool_z: float, tolerance_mm: float) -> bool:
        """Checks if the surgical tool path collides with a critical structure."""
        criticals = self.find_critical_structures(patient_id)
        for c in criticals:
            dist = ((tool_x - c.coordinates_mm[0])**2 + (tool_y - c.coordinates_mm[1])**2 + (tool_z - c.coordinates_mm[2])**2)**0.5
            if dist < tolerance_mm:
                return False # Collision detected
        return True

def self_test() -> bool:
    analyzer = PreoperativeAnalyzer()
    features = [
        ImageFeature("Tumor", (10.0, 10.0, 10.0), False),
        ImageFeature("Artery", (15.0, 15.0, 15.0), True)
    ]
    analyzer.load_scan("P1", features)
    
    assert len(analyzer.find_critical_structures("P1")) == 1
    # Tool is right on the tumor (safe)
    assert analyzer.is_trajectory_safe("P1", 10.0, 10.0, 10.0, 2.0) is True
    # Tool is near the artery (unsafe)
    assert analyzer.is_trajectory_safe("P1", 14.0, 14.0, 14.0, 2.0) is False
    print("preoperative_imaging_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
