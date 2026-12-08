"""DESI Infinity System - Robotic Instrument Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class RoboticInstrument:
    name: str
    degrees_of_freedom: int
    uses_energy: bool

    def evaluate_capability(self) -> str:
        if self.degrees_of_freedom > 6:
            return "ADVANCED: High dexterity for microsurgery."
        if self.uses_energy:
            return "STANDARD: Cautery/monopolar capable."
        return "BASIC: Grasping/dissection only."

def self_test() -> bool:
    assert "ADVANCED" in RoboticInstrument("Wristed Grasper", 7, False).evaluate_capability()
    assert "STANDARD" in RoboticInstrument("Hook Cautery", 4, True).evaluate_capability()
    print("robotic_instrument_research: OK")
    return True

if __name__ == "__main__": self_test()
