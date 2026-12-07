"""DESI Infinity System - Small Bowel Surgery Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class BowelObstruction:
    has_peritonitis: bool
    has_free_air: bool

    def urgency_level(self) -> str:
        if self.has_peritonitis or self.has_free_air:
            return "CRITICAL: Perforation or ischemia suspected. Immediate laparotomy."
        return "URGENT: Trial of conservative management (NG tube, IV fluids)."

def self_test() -> bool:
    assert "CRITICAL" in BowelObstruction(True, False).urgency_level()
    assert "URGENT" in BowelObstruction(False, False).urgency_level()
    print("small_bowel_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
