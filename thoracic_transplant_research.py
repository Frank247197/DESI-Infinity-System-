"""DESI Infinity System - Thoracic Transplant Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class HeartDonor:
    age: int
    has_hepatitis_c: bool

    def suitability(self) -> str:
        if self.age > 45:
            return "CAUTION: Older donor heart. Higher risk of primary graft dysfunction."
        if self.has_hepatitis_c:
            return "CONDITIONAL: HCV positive. Can be used if recipient consents (HCV+ to HCV+ or with DAA prophylaxis)."
        return "OPTIMAL: Donor heart suitable."

def self_test() -> bool:
    assert "CAUTION" in HeartDonor(50, False).suitability()
    assert "CONDITIONAL" in HeartDonor(30, True).suitability()
    print("thoracic_transplant_research: OK")
    return True

if __name__ == "__main__": self_test()
