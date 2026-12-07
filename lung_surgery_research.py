"""DESI Infinity System - Lung Surgery Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class PulmonaryFunction:
    fev1_pct_predicted: float
    dlco_pct_predicted: float

class LungSurgeryResearch:
    def calculate_postop_risk(self, pft: PulmonaryFunction, planned_resection: str) -> str:
        if not (0 <= pft.fev1_pct_predicted <= 100 and 0 <= pft.dlco_pct_predicted <= 100):
            raise ValueError("PFT values must be 0-100%")
            
        if planned_resection.lower() == "pneumonectomy":
            # ppoFEV1 (predicted postoperative FEV1) must be > 30% for pneumonectomy, and ppoDLCO > 30%
            # For simplicity, assuming ppoFEV1 is approx 45% of preop FEV1 if right lung removed
            ppo_fev1 = pft.fev1_pct_predicted * 0.45
            ppo_dlco = pft.dlco_pct_predicted * 0.45
            
            if ppo_fev1 < 30.0 or ppo_dlco < 30.0:
                return "UNACCEPTABLE RISK: Postoperative lung function would be < 30%. Inoperable."
            return "HIGH RISK: Pneumonectomy is feasible but requires optimization."
            
        if pft.fev1_pct_predicted < 40.0 or pft.dlco_pct_predicted < 40.0:
            return "HIGH RISK: Lobectomy carries significant risk. Consider sublobar resection."
            
        return "LOW RISK: Patient can tolerate lobectomy."

def self_test() -> bool:
    research = LungSurgeryResearch()
    
    healthy = PulmonaryFunction(80.0, 75.0)
    assert "LOW RISK" in research.calculate_postop_risk(healthy, "Lobectomy")
    
    compromised = PulmonaryFunction(40.0, 45.0)
    assert "UNACCEPTABLE RISK" in research.calculate_postop_risk(compromised, "Pneumonectomy")
    print("lung_surgery_research: OK")
    return True

if __name__ == "__main__":
    self_test()
