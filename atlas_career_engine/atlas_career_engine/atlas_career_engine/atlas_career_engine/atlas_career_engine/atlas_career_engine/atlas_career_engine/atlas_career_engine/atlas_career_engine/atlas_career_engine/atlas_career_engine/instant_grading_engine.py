"""ATLAS Career - Instant Grading Engine (v6.2.0).

Grades the exam the exact second the timer hits zero or the candidate submits.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class GradingResult:
    candidate_id: str
    field: str
    score: float
    passed: bool
    time_taken_minutes: float

class InstantGrader:
    def grade_immediately(self, candidate_id: str, field: str, correct_answers: int, total_questions: int, time_taken: float) -> GradingResult:
        if total_questions == 0:
            return GradingResult(candidate_id, field, 0.0, False, time_taken)
            
        score = (correct_answers / total_questions) * 100.0
        passed = score >= 80.0
        
        return GradingResult(
            candidate_id=candidate_id,
            field=field,
            score=round(score, 1),
            passed=passed,
            time_taken_minutes=time_taken
        )

def self_test() -> bool:
    grader = InstantGrader()
    
    # Passed exam
    result = grader.grade_immediately("C1", "medical", 11, 12, 85.0)
    assert result.score == 91.7
    assert result.passed is True
    
    # Failed exam
    result2 = grader.grade_immediately("C2", "medical", 5, 12, 90.0)
    assert result2.score == 41.7
    assert result2.passed is False
    print("instant_grading_engine: OK")
    return True

if __name__ == "__main__": self_test()
