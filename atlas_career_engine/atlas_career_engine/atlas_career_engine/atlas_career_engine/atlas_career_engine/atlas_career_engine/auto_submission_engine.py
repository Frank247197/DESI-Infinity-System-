"""ATLAS Career - Auto Submission Engine (v6.2.0).

Forces the exam to submit exactly when the timer hits zero.
"""
from dataclasses import dataclass, field
from typing import Dict
VERSION = "6.2.0"

@dataclass
class CandidateAnswers:
    candidate_id: str
    answers: Dict[str, str] = field(default_factory=dict)
    is_submitted: bool = False
    submitted_automatically: bool = False

class AutoSubmitEngine:
    def trigger_auto_submit(self, candidate: CandidateAnswers) -> str:
        if candidate.is_submitted:
            return "ALREADY SUBMITTED: Exam is locked."
            
        candidate.is_submitted = True
        candidate.submitted_automatically = True
        
        # The system takes whatever is in the dictionary and grades it.
        answered_count = len(candidate.answers)
        return f"AUTO-SUBMITTED: Time expired. {answered_count} answers have been locked and sent to the grader. You are now locked out."

def self_test() -> bool:
    engine = AutoSubmitEngine()
    candidate = CandidateAnswers("C1", {"Q1": "A", "Q2": "B"})
    
    assert "AUTO-SUBMITTED" in engine.trigger_auto_submit(candidate)
    assert candidate.is_submitted is True
    assert candidate.submitted_automatically is True
    
    # Try to submit again
    assert "ALREADY SUBMITTED" in engine.trigger_auto_submit(candidate)
    print("auto_submission_engine: OK")
    return True

if __name__ == "__main__": self_test()
