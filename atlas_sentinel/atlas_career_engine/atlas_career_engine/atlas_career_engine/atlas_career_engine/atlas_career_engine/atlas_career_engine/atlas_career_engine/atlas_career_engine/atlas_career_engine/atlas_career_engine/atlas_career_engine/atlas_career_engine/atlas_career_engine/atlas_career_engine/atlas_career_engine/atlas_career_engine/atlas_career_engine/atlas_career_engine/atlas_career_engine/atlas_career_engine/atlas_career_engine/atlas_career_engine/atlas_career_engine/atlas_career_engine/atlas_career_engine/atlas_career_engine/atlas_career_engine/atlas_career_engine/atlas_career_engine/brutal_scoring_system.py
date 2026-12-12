"""ATLAS Career - Brutal Scoring System (v6.2.0).

No partial credit. One mistake and you lose massive points.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ExamResult:
    candidate_id: str
    correct_answers: int
    total_questions: int
    fatal_errors: int

class BrutalScorer:
    def calculate_score(self, result: ExamResult) -> str:
        # Start with base percentage
        base_score = (result.correct_answers / result.total_questions) * 100
        
        # Brutal penalty: Lose 10 points for every fatal error
        penalty = result.fatal_errors * 10.0
        final_score = max(0.0, base_score - penalty)
        
        if final_score >= 80.0:
            return f"BRUTAL PASS: Score {final_score}%. You survived."
            
        return f"BRUTAL FAIL: Score {final_score}% (Penalties applied: -{penalty}). You are not ready."

def self_test() -> bool:
    scorer = BrutalScorer()
    
    # 10/12 correct = 83.3%. But 2 fatal errors (-20) = 63.3% -> FAIL
    result = ExamResult("C1", 10, 12, 2)
    assert "BRUTAL FAIL" in scorer.calculate_score(result)
    
    # Perfect score with no errors
    perfect = ExamResult("C2", 12, 12, 0)
    assert "BRUTAL PASS" in scorer.calculate_score(perfect)
    
    print("brutal_scoring_system: OK")
    return True

if __name__ == "__main__": self_test()
