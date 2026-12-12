"""ATLAS UKRC - Learning Assistant (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class StudentQuery:
    student_id: str
    topic: str
    level: str # "primary", "undergraduate", "phd"

class LearningAssistant:
    def generate_explanation(self, query: StudentQuery) -> str:
        if query.level == "primary":
            return f"EXPLANATION (Simple): Think of {query.topic} like building blocks..."
        elif query.level == "undergraduate":
            return f"EXPLANATION (Undergrad): The mathematics behind {query.topic} involves..."
        elif query.level == "phd":
            return f"EXPLANATION (PhD): The advanced theoretical framework of {query.topic} is..."
        return "ERROR: Unknown level."

def self_test() -> bool:
    assistant = LearningAssistant()
    assert "Simple" in assistant.generate_explanation(StudentQuery("S1", "Gravity", "primary"))
    assert "PhD" in assistant.generate_explanation(StudentQuery("S2", "Quantum Field Theory", "phd"))
    print("learning_assistant: OK")
    return True

if __name__ == "__main__": self_test()
