"""ATLAS Career - Irreversible Exam Navigator (v6.2.0).

Disables the 'Back' button. The candidate can only move forward.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ExamProgress:
    current_question: int = 1
    total_questions: int = 12

class IrreversibleNavigator:
    def go_to_next_question(self, progress: ExamProgress) -> str:
        if progress.current_question >= progress.total_questions:
            return "EXAM COMPLETE: You have reached the end."
            
        progress.current_question += 1
        return f"MOVED FORWARD: You are now on Question {progress.current_question} of {progress.total_questions}."

    def attempt_go_back(self) -> str:
        return "ACCESS DENIED: The Back button is disabled. You cannot revisit previous questions."

def self_test() -> bool:
    nav = IrreversibleNavigator()
    progress = ExamProgress()
    
    assert "MOVED FORWARD" in nav.go_to_next_question(progress)
    assert progress.current_question == 2
    assert "ACCESS DENIED" in nav.attempt_go_back()
    print("irreversible_exam_navigator: OK")
    return True

if __name__ == "__main__": self_test()
