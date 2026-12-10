"""DESI Infinity System - ATLAS Sports Science Engine (v6.2.0).

Calculates athletic performance, VO2 max, and training zones.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Athlete:
    age: int
    resting_heart_rate: int

class SportsScience:
    def calculate_max_heart_rate(self, athlete: Athlete) -> str:
        # Standard formula: 220 - age
        max_hr = 220 - athlete.age
        
        zone_2_min = int(max_hr * 0.6)
        zone_2_max = int(max_hr * 0.7)
        
        return (f"PERFORMANCE: Max HR is {max_hr} BPM. "
                f"For fat burning (Zone 2), keep HR between {zone_2_min} and {zone_2_max} BPM.")

def self_test() -> bool:
    engine = SportsScience()
    athlete = Athlete(25, 60)
    result = engine.calculate_max_heart_rate(athlete)
    assert "Max HR is 195" in result
    print("atlas_sports_science_engine: OK")
    return True

if __name__ == "__main__": self_test()
