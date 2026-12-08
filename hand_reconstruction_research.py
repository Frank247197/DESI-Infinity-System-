"""DESI Infinity System - Hand Reconstruction Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class DigitalAmputation:
    level: str # Distal phalanx, Proximal phalanx, Metacarpal

    def replantation_criteria(self) -> str:
        if self.level.lower() == "distal phalanx":
            return "REPLANT: Strongly indicated (thumb/finger function)."
        if self.level.lower() == "proximal phalanx":
            return "REPLANT: Indicated if clean cut and minimal crush."
        return "REPLANT: Highly complex. Consider amputation and prosthesis."

def self_test() -> bool:
    assert "Strongly indicated" in DigitalAmputation("Distal phalanx").replantation_criteria()
    assert "prosthesis" in DigitalAmputation("Metacarpal").replantation_criteria()
    print("hand_reconstruction_research: OK")
    return True

if __name__ == "__main__": self_test()
