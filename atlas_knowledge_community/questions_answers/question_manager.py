"""ATLAS UKRC - Question Manager (v6.2.0).

Handles the creation, tagging, and duplicate detection of questions.
"""
from dataclasses import dataclass, field
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class Question:
    question_id: str
    title: str
    body: str
    author_id: str
    tags: List[str] = field(default_factory=list)
    is_answered: bool = False

class QuestionManager:
    def __init__(self) -> None:
        self.questions: Dict[str, Question] = {}

    def ask_question(self, question: Question) -> str:
        if question.question_id in self.questions:
            return "ERROR: Question ID already exists."
            
        if not question.title or len(question.title) < 10:
            return "ERROR: Title must be at least 10 characters."
            
        self.questions[question.question_id] = question
        return f"QUESTION POSTED: '{question.title}' by {question.author_id}."

    def find_duplicates(self, title: str) -> List[str]:
        """Simple duplicate detection based on title similarity."""
        title_words = set(title.lower().split())
        duplicates = []
        
        for q in self.questions.values():
            q_words = set(q.title.lower().split())
            # If 70% of words match, flag as potential duplicate
            match_ratio = len(title_words & q_words) / max(len(title_words), 1)
            if match_ratio >= 0.7:
                duplicates.append(q.question_id)
                
        return duplicates

def self_test() -> bool:
    manager = QuestionManager()
    q1 = Question("Q1", "How does quantum entanglement work?", "Explanation...", "User1", ["physics", "quantum"])
    
    assert "QUESTION POSTED" in manager.ask_question(q1)
    assert "Q1" in manager.find_duplicates("How does quantum entanglement actually work?")
    print("question_manager: OK")
    return True

if __name__ == "__main__": self_test()
