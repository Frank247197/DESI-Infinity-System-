"""ATLAS Career - Exam Termination Handler (v6.2.0).

Locks the screen and fails the candidate if any rule is broken.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class TerminationReason:
    candidate_id: str
    reason: str # "camera_off", "time_expired", "cheating_detected"

class TerminationHandler:
    def trigger_shutdown(self, term: TerminationReason) -> str:
        # In a real app, this would revoke database access, lock the frontend UI, 
        # and flag the candidate's account permanently.
        return f"HARD SHUTDOWN: Candidate {term.candidate_id} failed the exam. Reason: {term.reason}. Account flagged. No certification issued."

def self_test() -> bool:
    handler = TerminationHandler()
    term = TerminationReason("C1", "camera_off")
    result = handler.trigger_shutdown(term)
    
    assert "HARD SHUTDOWN" in result
    assert "camera_off" in result
    print("exam_termination_handler: OK")
    return True

if __name__ == "__main__": self_test()
