"""DESI Infinity System - Laryngeal Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class VocalCordLesion:
    is_benign_nodule: bool
    involves_anterior_commissure: bool

    def recommend_surgery(self) -> str:
        if self.is_benign_nodule:
            return "PROCEDURE: Microflap excision or voice therapy."
        if self.involves_anterior_commissure:
            return "SURGERY: Open partial laryngectomy (laser is high risk here)."
        return "SURGERY: Transoral Laser Microsurgery (TLM)."

def self_test() -> bool:
    assert "Microflap" in VocalCordLesion(True, False).recommend_surgery()
    assert "Open partial" in VocalCordLesion(False, True).recommend_surgery()
    print("laryngeal_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
