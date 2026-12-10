"""DESI Infinity System - ATLAS Botany Lab (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Plant:
    species: str
    sunlight_hours: float
    water_ml: float

    def calculate_photosynthesis_rate(self) -> str:
        if self.water_ml < 50:
            return "DANGER: Severe wilting. Stomata closed. Photosynthesis halted."
        if self.sunlight_hours < 4:
            return "STUNTED: Insufficient light. Plant is etiolating (stretching)."
        if self.sunlight_hours > 12:
            return "OPTIMAL: Maximum photosynthetic rate achieved."
        return "NORMAL: Plant is healthy."

def self_test() -> bool:
    fern = Plant("Fern", 2.0, 100.0)
    assert "STUNTED" in fern.calculate_photosynthesis_rate()
    print("atlas_botany_lab: OK")
    return True

if __name__ == "__main__": self_test()
