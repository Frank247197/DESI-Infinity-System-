"""ATLAS Career - Post-Exam Certification Orchestrator (v6.2.0).

Connects the Instant Grader, the Letter Generator, and the Watermarker.
"""
from dataclasses import dataclass
from atlas_career_engine.instant_grading_engine import InstantGrader, GradingResult
from atlas_career_engine.world_class_letter_generator import LetterGenerator
from atlas_career_engine.secret_code_watermarker import Watermarker, CertifiedLetter
VERSION = "6.2.0"

@dataclass
class ExamSubmission:
    candidate_id: str
    candidate_name: str
    field: str
    correct_answers: int
    total_questions: int
    time_taken: float

class PostExamOrchestrator:
    def __init__(self) -> None:
        self.grader = InstantGrader()
        self.letter_gen = LetterGenerator()
        self.watermarker = Watermarker()

    def process_submission(self, sub: ExamSubmission) -> str:
        # 1. Instant Grading
        result = self.grader.grade_immediately(
            sub.candidate_id, sub.field, sub.correct_answers, sub.total_questions, sub.time_taken
        )
        
        if not result.passed:
            return f"EXAM FAILED: Score {result.score}%. You did not meet the 80% threshold."
            
        # 2. Generate World-Class Letter
        draft_letter = self.letter_gen.generate_congratulatory_letter(result, sub.candidate_name)
        
        # 3. Stamp with Secret Code
        certified_letter = self.watermarker.stamp_letter(sub.candidate_id, draft_letter)
        
        return f"CERTIFICATION SUCCESSFUL:\n{certified_letter.letter_body}"

def self_test() -> bool:
    orch = PostExamOrchestrator()
    sub = ExamSubmission("C1", "Franklin", "physics", 11, 12, 110.0)
    
    result = orch.process_submission(sub)
    assert "CERTIFICATION SUCCESSFUL" in result
    assert "SECRET CODE" in result
    print("post_exam_certification_orchestrator: OK")
    return True

if __name__ == "__main__": self_test()
