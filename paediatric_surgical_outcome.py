"""DESI Infinity System - Paediatric Surgical Outcome (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class NeonatalOutcome:
    apgar_5min: int
    birth_weight_kg: float

    def predict_surgical_risk(self) -> str:
        if self.birth_weight_kg < 1.5 or self.apgar_5min < 5:
            return "HIGH RISK: Extremely low birth weight or low Apgar. Delay non-emergency surgery."
        return "STANDARD RISK: Proceed with standard neonatal protocols."

def self_test() -> bool:
    assert "HIGH RISK" in NeonatalOutcome(4, 1.2).predict_surgical_risk()
    assert "STANDARD" in NeonatalOutcome(8, 3.0).predict_surgical_risk()
    print("paediatric_surgical_outcome: OK")
    return True

if __name__ == "__main__": self_test()
