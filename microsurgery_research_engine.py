"""DESI Infinity System - Microsurgery Research Engine (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class MicrovascularAnastomosis:
    vessel_diameter_mm: float
    is_vein_graft_needed: bool

    def recommend_suture(self) -> str:
        if self.vessel_diameter_mm < 1.0:
            return "TECHNIQUE: Supermicrosurgery. 50-micron nylon or coupler device."
        if self.vessel_diameter_mm <= 3.0:
            return "TECHNIQUE: Standard microsurgery. 8-0 or 9-0 nylon interrupted sutures."
        return "TECHNIQUE: 7-0 nylon. (If > 4mm, consider 6-0)."

def self_test() -> bool:
    assert "Supermicrosurgery" in MicrovascularAnastomosis(0.8, False).recommend_suture()
    assert "9-0 nylon" in MicrovascularAnastomosis(2.5, True).recommend_suture()
    print("microsurgery_research_engine: OK")
    return True

if __name__ == "__main__": self_test()
