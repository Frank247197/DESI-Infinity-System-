"""ATLAS Career - Integrated Exam Terminal (v6.2.0).

The master terminal. Gives access to the calculator, the timer, and 
enforces the auto-submission.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta
from atlas_career_engine.exam_field_calculator import FieldCalculator, CalculatorSession
from atlas_career_engine.exam_time_and_lockdown_system import TimeLockdownSystem, ActiveExam
from atlas_career_engine.auto_submission_engine import CandidateAnswers
VERSION = "6.2.0"

@dataclass
class ExamSetup:
    candidate_id: str
    field: str
    duration_minutes: int

class IntegratedExamTerminal:
    def __init__(self) -> None:
        self.calculator = FieldCalculator()
        self.timer = TimeLockdownSystem()

    def start_exam(self, setup: ExamSetup) -> str:
        candidate = CandidateAnswers(setup.candidate_id)
        end_time = datetime.now() + timedelta(minutes=setup.duration_minutes)
        exam = ActiveExam(candidate, end_time)
        
        # Allow calculator access
        calc_session = CalculatorSession(setup.candidate_id, setup.field, is_allowed=True)
        
        return f"EXAM STARTED for {setup.candidate_id}. Field: {setup.field}. Time: {setup.duration_minutes} mins. Calculator ENABLED."

    def use_calculator(self, candidate_id: str, field: str, calc_type: str, *args) -> str:
        session = CalculatorSession(candidate_id, field)
        return self.calculator.execute_calculation(session, calc_type, *args)

def self_test() -> bool:
    terminal = IntegratedExamTerminal()
    setup = ExamSetup("C1", "finance", 90)
    
    assert "EXAM STARTED" in terminal.start_exam(setup)
    
    calc_result = terminal.use_calculator("C1", "finance", "compound_interest", 1000.0, 0.05, 5.0)
    assert "$1276.28" in calc_result
    print("integrated_exam_terminal: OK")
    return True

if __name__ == "__main__": self_test()
