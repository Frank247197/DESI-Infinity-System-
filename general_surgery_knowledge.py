"""DESI Infinity System - General Surgery Knowledge (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class SurgicalWound:
    class_type: int # 1 (clean) to 4 (dirty)

    def get_infection_risk(self) -> str:
        risks = {1: "< 2%", 2: "< 10%", 3: "15-20%", 4: "> 30%"}
        if self.class_type not in risks:
            raise ValueError("Invalid wound class")
        return f"INFECTION RISK: {risks[self.class_type]}"

def self_test() -> bool:
    assert "> 30%" in SurgicalWound(4).get_infection_risk()
    assert "< 2%" in SurgicalWound(1).get_infection_risk()
    print("general_surgery_knowledge: OK")
    return True

if __name__ == "__main__": self_test()
