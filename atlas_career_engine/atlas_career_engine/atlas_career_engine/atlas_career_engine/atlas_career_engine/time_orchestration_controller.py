"""ATLAS Career - Time Orchestration Controller (v6.2.0).

The master engine that coordinates the clock, generation, and grading.
"""
from dataclasses import dataclass
from atlas_career_engine.universal_time_calculator import TimeCalculator
from atlas_career_engine.strict_exam_timer import StrictTimer, ExamClock
from atlas_career_engine.time_based_question_generator import FastGenerator
from atlas_career_engine.exam_time_penalty_engine import PenaltyEngine, TimedSubmission
from atlas_career_engine.education_levels import EducationLevel
VERSION = "6.2.0"

@dataclass
class ExamSession:
    candidate_id: str
    field: str
    level: EducationLevel
    clock: ExamClock

class TimeOrchestrator:
    def __init__(self) -> None:
        self.calc = TimeCalculator()
        self.timer = StrictTimer()
        self.gen = FastGenerator()
        self.penalty = PenaltyEngine()

    def launch_exam(self, candidate_id: str, field: str, level: EducationLevel, seed: str) -> str:
        # 1. Calculate Time
        limit = self.calc.calculate_limit(field, level)
        
        # 2. Generate Exam Instantly
        exam = self.gen.generate_exam(field, seed)
        
        # 3. Start Clock
        clock = ExamClock(candidate_id)
        timer_msg = self.timer.start_clock(clock, limit.total_minutes)
        
        return f"EXAM LAUNCHED: {len(exam.questions)} questions generated in {exam.generated_in_seconds}s. {timer_msg}"

    def submit_exam(self, candidate_id: str, time_taken: float, total_time: int, score: float) -> str:
        sub = TimedSubmission(candidate_id, time_taken, total_time, score)
        return self.penalty.calculate_final_score(sub)

def self_test() -> bool:
    orch = TimeOrchestrator()
    
    # Launch exam
    result = orch.launch_exam("Student_1", "physics", EducationLevel.UNDERGRADUATE, "seed_1")
    assert "EXAM LAUNCHED" in result
    assert "120 minutes" in result
    
    # Submit exam
    score = orch.submit_exam("Student_1", 60.0, 120, 95.0)
    assert "SCORE: 95.0" in score
    
    print("time_orchestration_controller: OK")
    return True

if __name__ == "__main__": self_test()
