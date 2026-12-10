"""DESI Infinity System - ATLAS Lab Grading Engine (v6.2.0).

Grades the student's virtual lab performance based on accuracy,
safety, and report quality.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class StudentPerformance:
    accuracy_score: float # 0 to 100
    safety_violations: int
    submitted_on_time: bool

class LabGradingEngine:
    def calculate_final_grade(self, perf: StudentPerformance) -> str:
        score = perf.accuracy_score
        
        # Penalty for safety violations
        score -= (perf.safety_violations * 10)
        
        # Penalty for late submission
        if not perf.submitted_on_time:
            score -= 15
            
        final_score = max(0.0, score)
        
        if final_score >= 90:
            return f"GRADE A ({final_score}%): Excellent lab technique."
        elif final_score >= 80:
            return f"GRADE B ({final_score}%): Good work, review minor errors."
        elif final_score >= 70:
            return f"GRADE C ({final_score}%): Satisfactory, but safety needs work."
        return f"GRADE F ({final_score}%): Failed. Please retake the virtual lab."

def self_test() -> bool:
    engine = LabGradingEngine()
    good_student = StudentPerformance(95.0, 0, True)
    assert "GRADE A" in engine.calculate_final_grade(good_student)
    
    bad_student = StudentPerformance(80.0, 2, False) # 80 - 20 - 15 = 45
    assert "GRADE F" in engine.calculate_final_grade(bad_student)
    print("atlas_lab_grading_engine: OK")
    return True

if __name__ == "__main__": self_test()
