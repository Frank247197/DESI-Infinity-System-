"""DESI Infinity System - Surgical Judgment Engine (v6.2.0).

This engine models the "when NOT to operate" decision. A master surgeon
knows that the best surgery is sometimes no surgery. This engine weighs
risk vs. reward.
"""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class PatientRiskProfile:
    asa_score: int # 1 (healthy) to 5 (moribund)
    frailty_index: float # 0.0 to 1.0
    surgical_urgency: str # elective, urgent, emergency
    expected_benefit_score: float # 0.0 to 1.0

class SurgicalJudgmentEngine:
    def evaluate_operative_risk(self, profile: PatientRiskProfile) -> str:
        if not (1 <= profile.asa_score <= 5):
            raise ValueError("ASA score must be 1-5")
            
        if profile.surgical_urgency == "emergency":
            return "PROCEED: Emergency life-saving intervention required."
            
        if profile.asa_score >= 4 or profile.frailty_index > 0.8:
            if profile.expected_benefit_score < 0.5:
                return "ABORT: Unacceptably high risk with low expected benefit."
            return "CAUTION: High risk, requires multidisciplinary board review."
            
        if profile.expected_benefit_score > 0.7:
            return "PROCEED: Favorable risk-to-benefit ratio."
            
        return "DEFER: Consider conservative management or further optimization."

def self_test() -> bool:
    engine = SurgicalJudgmentEngine()
    
    # Emergency patient -> Proceed
    p1 = PatientRiskProfile(4, 0.9, "emergency", 0.2)
    assert "PROCEED" in engine.evaluate_operative_risk(p1)
    
    # Elective, high frailty, low benefit -> Abort
    p2 = PatientRiskProfile(4, 0.85, "elective", 0.3)
    assert "ABORT" in engine.evaluate_operative_risk(p2)
    
    # Healthy patient -> Proceed
    p3 = PatientRiskProfile(1, 0.1, "elective", 0.9)
    assert "PROCEED" in engine.evaluate_operative_risk(p3)
    print("surgical_judgment_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
