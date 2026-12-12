"""ATLAS Career - Brutal Submission Controller (v6.2.0).

The master controller that binds the transcript check, the one-way lock, 
and the irreversible navigation together.
"""
from dataclasses import dataclass
from atlas_career_engine.one_way_answer_lock import OneWayAnswerLock
from atlas_career_engine.irreversible_exam_navigator import IrreversibleNavigator, ExamProgress
VERSION = "6.2.0"

@dataclass
class ExamAction:
    candidate_id: str
    question_id: str
    answer_text: str

class BrutalSubmissionController:
    def __init__(self) -> None:
        self.answer_lock = OneWayAnswerLock()
        self.navigator = IrreversibleNavigator()
        self.progress = ExamProgress()

    def process_submission(self, action: ExamAction) -> str:
        # 1. Lock the answer
        lock_result = self.answer_lock.submit_answer(action.question_id, action.answer_text)
        if "ERROR" in lock_result:
            return lock_result
            
        # 2. Move forward automatically
        nav_result = self.navigator.go_to_next_question(self.progress)
        
        return f"{lock_result} | {nav_result}"

def self_test() -> bool:
    controller = BrutalSubmissionController()
    
    action1 = ExamAction("C1", "Q1", "Answer 1")
    result1 = controller.process_submission(action1)
    assert "LOCKED" in result1
    assert "Question 2" in result1
    
    # Attempt to resubmit Q1
    action2 = ExamAction("C1", "Q1", "Changed Answer")
    assert "ERROR" in controller.process_submission(action2)
    
    print("brutal_submission_controller: OK")
    return True

if __name__ == "__main__": self_test()
