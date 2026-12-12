"""ATLAS Career - Time-Based Question Generator (v6.2.0).

Generates the exam instantly (fast), but the questions are brutal (impactful).
"""
from dataclasses import dataclass
import random
VERSION = "6.2.0"

@dataclass
class GeneratedExam:
    questions: list[str]
    generated_in_seconds: float

class FastGenerator:
    def generate_exam(self, field: str, seed: str) -> GeneratedExam:
        import time
        start = time.perf_counter()
        
        random.seed(seed)
        
        # Instant generation logic
        if field.lower() == "physics":
            qs = [f"Calculate the trajectory of a {random.randint(1,100)}kg object in a {random.randint(1,10)}g environment." for _ in range(12)]
        elif field.lower() == "medical":
            qs = [f"Patient presents with BP {random.randint(90,180)}/{random.randint(60,110)}. Diagnose." for _ in range(12)]
        else:
            qs = [f"Solve breaking problem {i+1} in {field}." for i in range(12)]
            
        elapsed = time.perf_counter() - start
        
        return GeneratedExam(qs, round(elapsed, 4))

def self_test() -> bool:
    gen = FastGenerator()
    exam = gen.generate_exam("physics", "Student_A")
    
    assert len(exam.questions) == 12
    assert exam.generated_in_seconds < 1.0 # Generation must be instant
    print("time_based_question_generator: OK")
    return True

if __name__ == "__main__": self_test()
