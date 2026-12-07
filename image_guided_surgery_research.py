"""DESI Infinity System - Image Guided Surgery Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Tuple

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class TumorTarget:
    target_id: str
    x: float
    y: float
    z: float
    safety_margin_mm: float

class ImageGuidedSurgery:
    def __init__(self) -> None:
        self._targets: dict[str, TumorTarget] = {}

    def register_target(self, target: TumorTarget) -> None:
        if target.safety_margin_mm <= 0:
            raise ValueError("Safety margin must be > 0")
        self._targets[target.target_id] = target

    def is_safe_to_resect(self, target_id: str, tool_x: float, tool_y: float, tool_z: float) -> bool:
        """Verifies if the surgical tool is within the safe resection margin."""
        if target_id not in self._targets:
            raise ValueError("Target not found")
            
        t = self._targets[target_id]
        distance = ((tool_x - t.x)**2 + (tool_y - t.y)**2 + (tool_z - t.z)**2)**0.5
        
        # Tool must be strictly within the safety margin
        return distance <= t.safety_margin_mm

def self_test() -> bool:
    igs = ImageGuidedSurgery()
    igs.register_target(TumorTarget("T1", 10.0, 10.0, 10.0, 5.0))
    
    # Tool is 3mm away (safe)
    assert igs.is_safe_to_resect("T1", 12.0, 12.0, 12.0) is True
    # Tool is 8.6mm away (unsafe)
    assert igs.is_safe_to_resect("T1", 15.0, 15.0, 15.0) is False
    
    print("image_guided_surgery_research: OK")
    return True

if __name__ == "__main__":
    self_test()
