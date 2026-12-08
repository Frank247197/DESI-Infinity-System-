"""DESI Infinity System - Burn Surgery Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class BurnInjury:
    tbsa_pct: float # Total Body Surface Area
    has_inhalation_injury: bool

    def transfer_criteria(self) -> str:
        if self.has_inhalation_injury:
            return "CRITICAL: Transfer to burn center immediately (airway risk)."
        if self.tbsa_pct >= 20.0:
            return "URGENT: Transfer to burn center (fluid resuscitation required)."
        return "LOCAL: Manage at local facility."

def self_test() -> bool:
    assert "CRITICAL" in BurnInjury(10.0, True).transfer_criteria()
    assert "LOCAL" in BurnInjury(5.0, False).transfer_criteria()
    print("burn_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
