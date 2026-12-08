"""DESI Infinity System - Obstetric Outcome Analyzer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class PostpartumHemorrhage:
    blood_loss_ml: float
    is_uterine_atony: bool

    def protocol(self) -> str:
        if self.blood_loss_ml > 1500.0:
            return "MASSIVE TRANSFUSION PROTOCOL: Prepare OR for hysterectomy."
        if self.is_uterine_atony:
            return "MEDICAL: Uterine massage, oxytocin, TXA."
        return "SURGICAL: Explore for lacerations or retained placenta."

def self_test() -> bool:
    assert "MASSIVE" in PostpartumHemorrhage(2000, True).protocol()
    assert "MEDICAL" in PostpartumHemorrhage(800, True).protocol()
    print("obstetric_outcome_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
