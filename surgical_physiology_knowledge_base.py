"""DESI Infinity System - Surgical Physiology Knowledge Base (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class VitalSignRange:
    parameter: str # e.g., "Mean Arterial Pressure"
    min_normal: float
    max_normal: float
    unit: str

class PhysiologyKnowledgeBase:
    def __init__(self) -> None:
        self._ranges: Dict[str, VitalSignRange] = {}

    def add_range(self, vital: VitalSignRange) -> None:
        if vital.min_normal >= vital.max_normal:
            raise ValueError("Min normal must be less than max normal")
        self._ranges[vital.parameter] = vital

    def is_critical(self, parameter: str, value: float) -> bool:
        """Determines if a vital sign requires immediate surgical attention."""
        if parameter not in self._ranges:
            raise ValueError(f"Unknown parameter: {parameter}")
        
        v = self._ranges[parameter]
        # If it's 20% outside the normal bounds, it's critical
        critical_min = v.min_normal * 0.8
        critical_max = v.max_normal * 1.2
        
        return value < critical_min or value > critical_max

def self_test() -> bool:
    physio = PhysiologyKnowledgeBase()
    physio.add_range(VitalSignRange("MAP", 70.0, 100.0, "mmHg"))
    
    assert physio.is_critical("MAP", 85.0) is False
    assert physio.is_critical("MAP", 50.0) is True # 50 < (70 * 0.8)
    assert physio.is_critical("MAP", 130.0) is True # 130 > (100 * 1.2)
    print("surgical_physiology_knowledge_base: OK")
    return True

if __name__ == "__main__":
    self_test()
