"""ATLAS Career - Auto Submit Grader (v6.2.0).

Grades the auto-submitted answers immediately so the candidate
gets a score the second the timer expires.
"""
from dataclasses import dataclass
from atlas_career_engine.auto_submission_engine import CandidateAnswers
VERSION = "6.2.0"

@dataclass
class AutoGradeResult:
    candidate_id: str
    score_pct: float
    status: str

class AutoSubmitGrader:
    def grade_auto_submission(self, candidate: CandidateAnswers) -> AutoGradeResult:
        if not candidate.submitted_automatically:
            return AutoGradeResult(candidate.candidate_id, 0.0, "ERROR: Was not auto-submitted.")
            
        total_questions = 12
        answered = len(candidate.answers)
        
        # Brutal rule: Unanswered questions are wrong.
        score = (answered / total_questions) * 100.0
        
        status = "PASSED" if score >= 80.0 else "FAILED"
        
        return AutoGradeResult(candidate.candidate_id, round(score, 1), status)

def self_test() -> bool:
    grader = AutoSubmitGrader()
    candidate = CandidateAnswers("C1", {"Q1": "A", "Q2": "B"})
    candidate.submitted_automatically = True
    
    result = grader.grade_auto_submission(candidate)
    assert result.score_pct == 16.7 # 2 out of 12
    assert result.status == "FAILED"
    print("auto_submit_grader: OK")
    return True

if __name__ == "__main__": self_test()
