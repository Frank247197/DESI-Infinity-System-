"""DESI Infinity System - Robotic Force Sensing Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ForceReading:
    timestamp_ms: int
    force_x: float
    force_y: float
    force_z: float

    def magnitude(self) -> float:
        return round((self.force_x**2 + self.force_y**2 + self.force_z**2)**0.5, 4)

class ForceSensorAnalyzer:
    def __init__(self, tissue_safe_limit_n: float) -> None:
        if tissue_safe_limit_n <= 0:
            raise ValueError("Safe limit must be positive")
        self.safe_limit = tissue_safe_limit_n

    def detect_tissue_collision(self, readings: List[ForceReading]) -> bool:
        """Returns True if any reading spikes above safe tissue limits."""
        return any(r.magnitude() > self.safe_limit for r in readings)

def self_test() -> bool:
    analyzer = ForceSensorAnalyzer(tissue_safe_limit_n=5.0)
    
    safe_data = [ForceReading(1, 1.0, 1.0, 1.0), ForceReading(2, 2.0, 0.0, 0.0)]
    assert analyzer.detect_tissue_collision(safe_data) is False
    
    danger_data = [ForceReading(1, 4.0, 4.0, 4.0)] # Magnitude > 5.0
    assert analyzer.detect_tissue_collision(danger_data) is True
    print("robotic_force_sensing_research: OK")
    return True

if __name__ == "__main__":
    self_test()
