"""ATLAS Career - World-Class Letter Generator (v6.2.0).

Writes the highly professional, personalized congratulatory letter 
for candidates who survive the brutal exam.
"""
from dataclasses import dataclass
from atlas_career_engine.instant_grading_engine import GradingResult
VERSION = "6.2.0"

class LetterGenerator:
    def generate_congratulatory_letter(self, result: GradingResult, candidate_name: str) -> str:
        if not result.passed:
            return "ERROR: Candidate did not pass. No congratulatory letter generated."
            
        letter = (
            f"Subject: OFFICIAL ATLAS CERTIFICATION - {result.field.upper()} SPECIALIST\n\n"
            f"Dear {candidate_name},\n\n"
            f"On behalf of the ATLAS Universal Intelligence Ecosystem, it is with immense pleasure "
            f"that we inform you that you have successfully passed the rigorous {result.field} certification exam.\n\n"
            f"Your final score was an outstanding {result.score}%, completed in {result.time_taken_minutes} minutes. "
            f"You have demonstrated a level of mastery, composure, and intelligence that places you in the top tier of your field. "
            f"You are now officially a certified ATLAS {result.field.capitalize()} Specialist.\n\n"
            f"This certificate will be broadcasted to our global network of elite companies. "
            f"Expect recruitment offers in the coming days.\n\n"
            f"Sincerely,\n"
            f"ATLAS Intelligence Core"
        )
        return letter

def self_test() -> bool:
    gen = LetterGenerator()
    from atlas_career_engine.instant_grading_engine import GradingResult
    
    passed = GradingResult("C1", "medical", 95.0, True, 85.0)
    letter = gen.generate_congratulatory_letter(passed, "Dr. Franklin")
    
    assert "OFFICIAL ATLAS CERTIFICATION" in letter
    assert "outstanding 95.0%" in letter
    assert "Dr. Franklin" in letter
    print("world_class_letter_generator: OK")
    return True

if __name__ == "__main__": self_test()
