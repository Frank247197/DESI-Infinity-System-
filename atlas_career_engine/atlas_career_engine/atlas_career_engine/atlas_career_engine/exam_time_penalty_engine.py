"""ATLAS Career - Exam Time Penalty Engine (v6.2.0).

Deducts points if the candidate rushes and fails, or takes too long.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class TimedSubmission:
    candidate_id: str
    time_taken_minutes: float
    total_time_allowed: int
    base_score: float

class PenaltyEngine:
    def calculate_final_score(self, sub: TimedSubmission) -> str:
        if sub.time_taken_minutes > sub.total_time_allowed:
            return "SCORE: 0. You exceeded the time limit."
            
        time_ratio = sub.time_taken_minutes / sub.total_time_allowed
        
        # Brutal rule: If they finished in under 20% of the time, they probably guessed.
        if time_ratio < 0.20:
            return f"SCORE: {sub.base_score * 0.5}. Penalty applied for rushing without verifying."
            
        # Normal completion
        return f"SCORE: {sub.base_score}. Completed in {sub.time_taken_minutes} mins."

def self_test() -> bool:
    engine = PenaltyEngine()
    
    # Too fast (rushed)
    rushed = TimedSubmission("C1", 10.0, 90, 100.0)
    assert "Penalty applied" in engine.calculate_final_score(rushed)
    
    # Over time
    late = TimedSubmission("C2", 95.0, 90, 100.0)
    assert "SCORE: 0" in engine.calculate_final_score(late)
    
    # Perfect
    perfect = TimedSubmission("C3", 45.0, 90, 100.0)
    assert "SCORE: 100.0" in engine.calculate_final_score(perfect)
    print("exam_time_penalty_engine: OK")
    return True

if __name__ == "__main__": self_test()
