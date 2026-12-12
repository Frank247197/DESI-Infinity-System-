"""ATLAS Career - Final Degree Assessment Orchestrator (v6.2.0).

Combines the Degree Registry, Brutal Questions, Math Validation, and Router 
into the final, ultimate university exam.
"""
from atlas_career_engine.universal_degree_registry import DegreeRegistry
from atlas_career_engine.breaking_problem_question_bank import QuestionBank
from atlas_career_engine.math_integration_validator import MathValidator
from atlas_career_engine.contextual_degree_router import DegreeRouter
VERSION = "6.2.0"

class FinalAssessment:
    def __init__(self) -> None:
        self.registry = DegreeRegistry()
        self.q_bank = QuestionBank()
        self.validator = MathValidator()
        self.router = DegreeRouter()

    def generate_final_exam(self, student_id: str, degree_name: str) -> str:
        try:
            program = self.registry.get_program(degree_name)
        except ValueError as e:
            return f"ERROR: {e}"
            
        # 1. Validate Math Rule
        math_check = self.validator.validate_curriculum(program)
        if "ERROR" in math_check:
            return math_check
            
        # 2. Route Environment
        environment = self.router.route_exam_environment(degree_name)
        
        # 3. Generate Brutal Question
        question = self.q_bank.generate_question(program)
        
        # 4. Format Report
        report = (
            f"=== FINAL EXAM: {degree_name.upper()} ===\n"
            f"Student: {student_id}\n"
            f"Subjects: {', '.join(program.subjects)}\n"
            f"Main Field: {program.main_field}\n"
            f"Environment: {environment}\n"
            f"TASK: {question.question_text}\n"
            f"TIME LIMIT: {question.time_limit_minutes} minutes\n"
            f"MATH REQUIRED: {question.requires_math}"
        )
        return report

def self_test() -> bool:
    assessment = FinalAssessment()
    
    # Test Physics Student
    exam = assessment.generate_final_exam("Student_99", "Physics")
    assert "FINAL EXAM: PHYSICS" in exam
    assert "Telescope" in exam
    assert "black hole" in exam
    
    # Test Business Student
    exam2 = assessment.generate_final_exam("Student_100", "Business")
    assert "Wall Street" in exam2
    assert "Federal Reserve" in exam2
    
    print("final_degree_assessment_orchestrator: OK")
    return True

if __name__ == "__main__": self_test()
