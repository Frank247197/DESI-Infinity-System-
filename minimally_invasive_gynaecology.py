"""DESI Infinity System - Minimally Invasive Gynaecology (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class LaparoscopicApproach:
    bmi: float
    has_prior_surgery: bool

    def evaluate_risk(self) -> str:
        if self.bmi > 40.0:
            return "HIGH RISK: Morbid obesity increases trocar injury risk. Consider open or robotic."
        if self.has_prior_surgery:
            return "CAUTION: High risk of adhesions. Use open Hasson entry."
        return "LOW RISK: Standard umbilical entry is safe."

def self_test() -> bool:
    assert "HIGH RISK" in LaparoscopicApproach(45.0, False).evaluate_risk()
    assert "Hasson" in LaparoscopicApproach(25.0, True).evaluate_risk()
    print("minimally_invasive_gynaecology: OK")
    return True

if __name__ == "__main__": self_test()
