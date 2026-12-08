"""DESI Infinity System - Acute Care Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class NecrotizingFasciitis:
    lrinec_score: int # 6 to 13+
    has_crepitus: bool

    def surgical_action(self) -> str:
        if self.lrinec_score >= 6 or self.has_crepitus:
            return "EMERGENCY: Immediate radical surgical debridement required."
        return "OBSERVE: Unlikely necrotizing fasciitis. Consider antibiotics."

def self_test() -> bool:
    assert "EMERGENCY" in NecrotizingFasciitis(8, False).surgical_action()
    assert "OBSERVE" in NecrotizingFasciitis(4, False).surgical_action()
    print("acute_care_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
