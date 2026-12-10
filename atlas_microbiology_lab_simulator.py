"""DESI Infinity System - ATLAS Microbiology Lab Simulator (v6.2.0).

Simulates bacterial growth and antibiotic resistance.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class BacteriaCulture:
    strain: str
    is_resistant_to_penicillin: bool
    incubation_hours: int

class MicrobiologyLab:
    def observe_growth(self, culture: BacteriaCulture, treatment: str) -> str:
        if culture.incubation_hours < 24:
            return "OBSERVATION: Incubation incomplete. No clear results yet."
            
        if treatment.lower() == "penicillin" and culture.is_resistant_to_penicillin:
            return f"RESULT: {culture.strain} is resistant to Penicillin. Bacterial growth continued."
            
        if treatment.lower() == "penicillin":
            return f"RESULT: {culture.strain} is susceptible. Penicillin successfully inhibited growth."
            
        return "RESULT: No treatment applied. Culture grew exponentially."

def self_test() -> bool:
    lab = MicrobiologyLab()
    mrsa = BacteriaCulture("MRSA", True, 48)
    assert "resistant" in lab.observe_growth(mrsa, "penicillin")
    
    strep = BacteriaCulture("Strep", False, 48)
    assert "susceptible" in lab.observe_growth(strep, "penicillin")
    print("atlas_microbiology_lab_simulator: OK")
    return True

if __name__ == "__main__": self_test()
