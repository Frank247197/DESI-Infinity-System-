"""ATLAS Career - Exam Time & Lockdown System (v6.2.0).

Binds the timer to the auto-submission. When time hits 0, auto-submit fires.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta
from atlas_career_engine.auto_submission_engine import AutoSubmitEngine, CandidateAnswers
VERSION = "6.2.0"

@dataclass
class ActiveExam:
    candidate: CandidateAnswers
    end_time: datetime
    is_locked: bool = False

class TimeLockdownSystem:
    def __init__(self) -> None:
        self.auto_submit = AutoSubmitEngine()

    def check_and_enforce_time(self, exam: ActiveExam) -> str:
        now = datetime.now()
        
        # Auto-Submission trigger
        if now >= exam.end_time:
            if not exam.is_locked:
                exam.is_locked = True
                return self.auto_submit.trigger_auto_submit(exam.candidate)
            return "EXAM LOCKED: The system is closed."
            
        # Time remaining
        remaining = exam.end_time - now
        return f"TIME REMAINING: {int(remaining.total_seconds())} seconds."

def self_test() -> bool:
    system = TimeLockdownSystem()
    candidate = CandidateAnswers("C1", {"Q1": "Answer"})
    
    # Exam ends in 10 seconds
    exam = ActiveExam(candidate, datetime.now() + timedelta(seconds=10))
    assert "TIME REMAINING" in system.check_and_enforce_time(exam)
    
    # Force time to be up
    exam.end_time = datetime.now() - timedelta(seconds=1)
    assert "AUTO-SUBMITTED" in system.check_and_enforce_time(exam)
    print("exam_time_and_lockdown_system: OK")
    return True

if __name__ == "__main__": self_test()
