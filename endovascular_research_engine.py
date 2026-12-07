"""DESI Infinity System - Endovascular Research Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class StentGraftPlan:
    landing_zone_diameter_mm: float
    stent_diameter_mm: float
    oversizing_target_pct: float = 15.0

class EndovascularResearch:
    def validate_oversizing(self, plan: StentGraftPlan) -> str:
        """Endovascular stents must be oversized by 10-20% to prevent migration."""
        if plan.landing_zone_diameter_mm <= 0:
            raise ValueError("Landing zone must be positive")
            
        actual_oversizing = ((plan.stent_diameter_mm - plan.landing_zone_diameter_mm) / plan.landing_zone_diameter_mm) * 100.0
        
        if actual_oversizing < 10.0:
            return "DANGER: Under-sized stent. High risk of endoleak or migration."
        elif actual_oversizing > 20.0:
            return "DANGER: Over-sized stent. High risk of vessel rupture or infolding."
            
        return f"APPROVED: {round(actual_oversizing, 1)}% oversizing is within safe limits."

def self_test() -> bool:
    research = EndovascularResearch()
    
    safe = StentGraftPlan(20.0, 23.0) # 15% oversizing
    assert "APPROVED" in research.validate_oversizing(safe)
    
    unsafe = StentGraftPlan(20.0, 20.5) # 2.5% oversizing
    assert "DANGER: Under-sized" in research.validate_oversizing(unsafe)
    print("endovascular_research_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
