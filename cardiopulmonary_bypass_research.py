"""DESI Infinity System - Cardiopulmonary Bypass Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class CPBParameters:
    patient_weight_kg: float
    target_flow_index: float # L/min/m2 (usually 2.2 - 2.4)
    cross_clamp_time_min: float

class CPBResearch:
    def calculate_pump_flow(self, params: CPBParameters) -> float:
        """Calculates the required pump flow rate based on body surface area."""
        if params.patient_weight_kg <= 0:
            raise ValueError("Weight must be positive")
            
        # Rough BSA estimation (Mosteller formula: sqrt(height*weight/3600), assuming height 170cm here)
        bsa = ((170.0 * params.patient_weight_kg) / 3600) ** 0.5
        required_flow = bsa * params.target_flow_index
        return round(required_flow, 2)

    def check_safe_cross_clamp(self, params: CPBParameters) -> str:
        if params.cross_clamp_time_min > 120.0:
            return "WARNING: Cross-clamp time > 120 mins. High risk of myocardial ischemia."
        return "SAFE: Cross-clamp time acceptable."

def self_test() -> bool:
    research = CPBResearch()
    params = CPBParameters(patient_weight_kg=70.0, target_flow_index=2.4, cross_clamp_time_min=90.0)
    
    flow = research.calculate_pump_flow(params)
    assert flow > 4.0
    
    assert "SAFE" in research.check_safe_cross_clamp(params)
    print("cardiopulmonary_bypass_research: OK")
    return True

if __name__ == "__main__":
    self_test()
