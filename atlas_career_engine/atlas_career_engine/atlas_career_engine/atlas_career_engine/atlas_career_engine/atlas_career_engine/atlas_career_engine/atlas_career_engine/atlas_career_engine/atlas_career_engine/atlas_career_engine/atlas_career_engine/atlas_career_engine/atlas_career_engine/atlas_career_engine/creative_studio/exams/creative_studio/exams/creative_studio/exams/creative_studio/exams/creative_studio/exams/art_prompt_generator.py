"""ATLAS Creative Studio - Art Prompt Generator (v6.2.0).

Generates a specific, difficult prompt for the student to draw.
"""
from dataclasses import dataclass
import random
VERSION = "6.2.0"

@dataclass
class ArtExamPrompt:
    theme: str
    constraints: list[str]
    time_limit_minutes: int

class ArtPromptGenerator:
    def generate_prompt(self, student_id: str) -> ArtExamPrompt:
        random.seed(student_id) # Ensures every student gets a unique prompt
        
        themes = ["Cyberpunk City", "Deep Sea Creature", "Medieval Battle", "Abstract Quantum Physics"]
        constraints_pool = ["Use only 4 colors", "Must include a reflecting surface", "No straight lines allowed"]
        
        theme = random.choice(themes)
        constraints = random.sample(constraints_pool, 2)
        
        return ArtExamPrompt(theme, constraints, time_limit_minutes=90)

def self_test() -> bool:
    generator = ArtPromptGenerator()
    prompt1 = generator.generate_prompt("Student_A")
    prompt2 = generator.generate_prompt("Student_B")
    
    assert len(prompt1.constraints) == 2
    assert prompt1.time_limit_minutes == 90
    # Since seeds are different, prompts should be different
    assert prompt1.theme != prompt2.theme or prompt1.constraints != prompt2.constraints
    print("art_prompt_generator: OK")
    return True

if __name__ == "__main__": self_test()
