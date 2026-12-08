"""DESI Infinity System - Sinus Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ChronicSinusitis:
    lund_mackay_score: int # 0 to 24
    failed_medical_therapy: bool

    def recommend_fess(self) -> str:
        if self.failed_medical_therapy and self.lund_mackay_score > 10:
            return "SURGERY: Functional Endoscopic Sinus Surgery (FESS) indicated."
        return "MEDICAL: Continue antibiotics/steroids."

def self_test() -> bool:
    assert "FESS" in ChronicSinusitis(15, True).recommend_fess()
    assert "MEDICAL" in ChronicSinusitis(5, True).recommend_fess()
    print("sinus_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
