"""DESI Infinity System - Retinal Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class RetinalDetachment:
    is_macular_off: bool
    has_proliferative_vitreoretinopathy: bool

    def urgency(self) -> str:
        if self.is_macular_off:
            return "EMERGENCY: Macula is detached. Immediate surgery (vitrectomy) to save vision."
        if self.has_proliferative_vitreoretinopathy:
            return "URGENT: Complex detachment. Requires vitrectomy and possible buckle."
        return "PROMPT: Macula-on detachment. Schedule surgery within 24 hours."

def self_test() -> bool:
    assert "EMERGENCY" in RetinalDetachment(True, False).urgency()
    assert "PROMPT" in RetinalDetachment(False, False).urgency()
    print("retinal_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
