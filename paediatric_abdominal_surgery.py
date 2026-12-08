"""DESI Infinity System - Paediatric Abdominal Surgery (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Intussusception:
    hours_since_onset: int
    has_peritonitis: bool

    def management(self) -> str:
        if self.has_peritonitis or self.hours_since_onset > 48:
            return "SURGERY: Open reduction required."
        return "RADIOLOGY: Air or contrast enema reduction."

def self_test() -> bool:
    assert "SURGERY" in Intussusception(50, False).management()
    assert "RADIOLOGY" in Intussusception(12, False).management()
    print("paediatric_abdominal_surgery: OK")
    return True

if __name__ == "__main__": self_test()
