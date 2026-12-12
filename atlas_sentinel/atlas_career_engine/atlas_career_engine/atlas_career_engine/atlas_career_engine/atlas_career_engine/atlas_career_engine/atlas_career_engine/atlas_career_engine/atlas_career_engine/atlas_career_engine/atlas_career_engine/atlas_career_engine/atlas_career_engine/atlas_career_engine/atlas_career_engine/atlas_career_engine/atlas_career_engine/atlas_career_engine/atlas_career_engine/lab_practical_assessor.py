"""ATLAS Career - Lab Practical Assessor (v6.2.0).

Forces candidates to complete practical lab work to verify their skills.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class LabSubmission:
    candidate_id: str
    lab_type: str # "chemistry", "physics", "computational"
    experiment_log: str
    result_data: float
    expected_result_range: tuple[float, float]

class LabPracticalAssessor:
    def grade_lab_work(self, submission: LabSubmission) -> str:
        if not submission.experiment_log:
            return "FAILED: Missing experiment log. Lab work cannot be verified."
            
        min_val, max_val = submission.expected_result_range
        
        if min_val <= submission.result_data <= max_val:
            return f"LAB PASSED: {submission.lab_type.capitalize()} experiment yielded accurate results ({submission.result_data})."
            
        return f"LAB FAILED: Result {submission.result_data} is outside the expected range {min_val}-{max_val}. Practical skills not verified."

def self_test() -> bool:
    assessor = LabPracticalAssessor()
    
    # Candidate did the lab correctly
    good_lab = LabSubmission("C1", "chemistry", "Titration log...", 7.0, (6.8, 7.2))
    assert "LAB PASSED" in assessor.grade_lab_work(good_lab)
    
    # Candidate faked the data
    bad_lab = LabSubmission("C2", "chemistry", "", 7.0, (6.8, 7.2))
    assert "FAILED" in assessor.grade_lab_work(bad_lab)
    
    print("lab_practical_assessor: OK")
    return True

if __name__ == "__main__": self_test()
