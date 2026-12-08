"""DESI Infinity System - ENT Surgery Knowledge (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Tonsillectomy:
    infections_per_year: int
    has_sleep_apnea: bool

    def surgical_indication(self) -> str:
        if self.has_sleep_apnea:
            return "SURGERY: Tonsillectomy indicated for OSA."
        if self.infections_per_year >= 7:
            return "SURGERY: Meets Paradise criteria for recurrent tonsillitis."
        return "CONSERVATIVE: Medical management."

def self_test() -> bool:
    assert "OSA" in Tonsillectomy(2, True).surgical_indication()
    assert "Paradise" in Tonsillectomy(8, False).surgical_indication()
    print("ent_surgery_knowledge: OK")
    return True

if __name__ == "__main__": self_test()
