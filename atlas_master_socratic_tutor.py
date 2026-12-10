"""DESI Infinity System - ATLAS Master Socratic Tutor (v6.2.0).

Instead of just giving answers, ATLAS discusses ideas with the student, 
challenging them to think deeper, just like a Master's professor.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class StudentThought:
    topic: str
    student_statement: str

class SocraticTutor:
    def challenge_student(self, thought: StudentThought) -> str:
        topic = thought.topic.lower()
        
        if "math" in topic:
            return "SOCRATIC PROMPT: You stated your theorem. Can you prove it works for all prime numbers, not just the first ten?"
            
        if "physics" in topic:
            return "SOCRATIC PROMPT: If your theory is true, how does it behave at the speed of light?"
            
        if "chemistry" in topic:
            return "SOCRATIC PROMPT: What happens to the reaction rate if we double the pressure?"
            
        return "SOCRATIC PROMPT: Why do you believe that is true? What evidence supports it?"

def self_test() -> bool:
    tutor = SocraticTutor()
    
    math_thought = StudentThought("Math", "I think this equation is always true.")
    assert "all prime numbers" in tutor.challenge_student(math_thought)
    
    print("atlas_master_socratic_tutor: OK")
    return True

if __name__ == "__main__": self_test()
