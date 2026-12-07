"""DESI Infinity System - Surgical Specialty Router (v6.2.0)."""
from __future__ import annotations
import logging
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

class SpecialtyRouter:
    def __init__(self) -> None:
        # Maps anatomical systems to their primary surgical specialty
        self._routing_table: Dict[str, str] = {
            "nervous": "neurosurgery",
            "cardiovascular": "cardiothoracic",
            "musculoskeletal": "orthopaedics",
            "digestive": "general_surgery",
            "urinary": "urology",
            "integumentary": "plastic_surgery"
        }

    def route(self, anatomical_system: str, is_pediatric: bool = False) -> str:
        """Determines the correct specialty module for a given anatomy."""
        system = anatomical_system.lower()
        if system not in self._routing_table:
            raise ValueError(f"No surgical specialty found for system: {anatomical_system}")
            
        base_specialty = self._routing_table[system]
        
        if is_pediatric:
            return f"paediatric_{base_specialty}"
        return base_specialty

def self_test() -> bool:
    router = SpecialtyRouter()
    
    assert router.route("Nervous") == "neurosurgery"
    assert router.route("cardiovascular", is_pediatric=True) == "paediatric_cardiothoracic"
    
    try:
        router.route("unknown_system")
        raise AssertionError("Expected routing error")
    except ValueError:
        pass
    print("surgical_specialty_router: OK")
    return True

if __name__ == "__main__":
    self_test()
