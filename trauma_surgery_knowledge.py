"""DESI Infinity System - Trauma Surgery Knowledge (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class TraumaBayActivation:
    systolic_bp: float
    heart_rate: float
    gcs_score: int

    def activate_massive_transfusion(self) -> str:
        # ABC Score (Assessment of Blood Consumption)
        score = 0
        if self.systolic_bp <= 90.0: score += 1
        if self.heart_rate >= 120.0: score += 1
        if self.gcs_score <= 8: score += 1
        
        if score >= 2:
            return "CRITICAL: Activate Massive Transfusion Protocol (MTP)."
        return "STABLE: Standard trauma resuscitation."

def self_test() -> bool:
    assert "CRITICAL" in TraumaBayActivation(80.0, 130.0, 15).activate_massive_transfusion()
    assert "STABLE" in TraumaBayActivation(120.0, 80.0, 15).activate_massive_transfusion()
    print("trauma_surgery_knowledge: OK")
    return True

if __name__ == "__main__": self_test()
