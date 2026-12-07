"""DESI Infinity System - Aortic Disease Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class AorticDissection:
    dissection_type: str # A or B
    involves_organs: bool

    def get_management(self) -> str:
        if self.dissection_type.upper() == "A":
            return "EMERGENCY: Open surgical repair."
        if self.involves_organs:
            return "URGENT: TEVAR indicated (malperfusion)."
        return "MEDICAL: Strict BP control."

def self_test() -> bool:
    assert "EMERGENCY" in AorticDissection("A", True).get_management()
    assert "MEDICAL" in AorticDissection("B", False).get_management()
    print("aortic_disease_research: OK")
    return True

if __name__ == "__main__": self_test()
