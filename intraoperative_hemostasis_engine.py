"""DESI Infinity System - Intraoperative Hemostasis Engine (v6.2.0).

The master surgeon knows how to stop bleeding. This engine maps 
bleeding severity to the correct surgical hemostatic intervention.
"""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class BleedEvent:
    vessel_type: str # capillary, venous, arterial
    flow_rate_ml_min: float
    is_pulsatile: bool

class HemostasisEngine:
    def recommend_action(self, bleed: BleedEvent) -> str:
        if bleed.is_pulsatile or bleed.vessel_type == "arterial":
            if bleed.flow_rate_ml_min > 50:
                return "CRITICAL: Apply direct pressure and prepare for vascular clamp/suture."
            return "WARNING: Cauterize or apply ligating clip immediately."
            
        if bleed.vessel_type == "venous" and bleed.flow_rate_ml_min > 20:
            return "CAUTION: Apply hemostatic agent (Surgicel) and pressure."
            
        return "ROUTINE: Minor cauterization required."

def self_test() -> bool:
    engine = HemostasisEngine()
    
    arterial_bleed = BleedEvent("arterial", 100.0, True)
    assert "CRITICAL" in engine.recommend_action(arterial_bleed)
    
    venous_bleed = BleedEvent("venous", 30.0, False)
    assert "CAUTION" in engine.recommend_action(venous_bleed)
    
    capillary = BleedEvent("capillary", 2.0, False)
    assert "ROUTINE" in engine.recommend_action(capillary)
    print("intraoperative_hemostasis_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
