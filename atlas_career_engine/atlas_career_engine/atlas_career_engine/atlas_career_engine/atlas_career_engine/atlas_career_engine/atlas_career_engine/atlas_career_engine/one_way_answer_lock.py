"""ATLAS Career - One-Way Answer Lock (v6.2.0).

Once an answer is submitted, it cannot be changed.
"""
from dataclasses import dataclass, field
from typing import Dict
VERSION = "6.2.0"

@dataclass
class ExamAnswer:
    question_id: str
    answer_text: str
    is_locked: bool = False

class OneWayAnswerLock:
    def __init__(self) -> None:
        self.answers: Dict[str, ExamAnswer] = {}

    def submit_answer(self, question_id: str, text: str) -> str:
        if question_id in self.answers and self.answers[question_id].is_locked:
            return "ERROR: This answer is permanently locked. You cannot change it."
            
        self.answers[question_id] = ExamAnswer(question_id, text, is_locked=True)
        return f"LOCKED: Answer for {question_id} submitted. There is no going back."

def self_test() -> bool:
    lock = OneWayAnswerLock()
    assert "LOCKED" in lock.submit_answer("Q1", "My final answer is A")
    
    # Attempt to change it
    assert "ERROR" in lock.submit_answer("Q1", "Wait, I meant B")
    print("one_way_answer_lock: OK")
    return True

if __name__ == "__main__": self_test()
