"""ATLAS Career - Anti-Cheat Monitor (v6.2.0).

Prevents candidates from lying about their education level.
"""
from dataclasses import dataclass
from atlas_career_engine.education_levels import EducationLevel
VERSION = "6.2.0"

@dataclass
class CertificateClaim:
    candidate_name: str
    claimed_level: EducationLevel
    previous_level: EducationLevel = None

class AntiCheatMonitor:
    def verify_level_jump(self, claim: CertificateClaim, average_score: float) -> str:
        # If someone jumps from High School straight to PhD without passing 
        # the intermediate levels, flag them.
        if claim.previous_level == EducationLevel.HIGH_SCHOOL and claim.claimed_level == EducationLevel.PHD:
            if average_score < 90.0:
                return "FRAUD ALERT: Attempted to bypass Undergraduate and Masters. Scores too low. Account locked."
            return "FLAGGED FOR REVIEW: Extreme level jump. Requires manual human review."

        # Normal progression
        return "VALID: Level progression is normal."

def self_test() -> bool:
    monitor = AntiCheatMonitor()
    
    # High schooler trying to fake a PhD
    cheater = CertificateClaim("Bob", EducationLevel.PHD, EducationLevel.HIGH_SCHOOL)
    assert "FRAUD ALERT" in monitor.verify_level_jump(cheater, 65.0)
    
    # Normal high schooler
    normal = CertificateClaim("Alice", EducationLevel.HIGH_SCHOOL)
    assert "VALID" in monitor.verify_level_jump(normal, 85.0)
    
    print("anti_cheat_monitor: OK")
    return True

if __name__ == "__main__": self_test()
