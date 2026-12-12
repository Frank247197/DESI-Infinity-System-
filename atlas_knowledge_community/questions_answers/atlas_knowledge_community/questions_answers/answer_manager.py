"""ATLAS UKRC - Answer Manager (v6.2.0).

Handles answers, edits, and accepted solution logic.
"""
from dataclasses import dataclass, field
from typing import List
VERSION = "6.2.0"

@dataclass
class Answer:
    answer_id: str
    question_id: str
    author_id: str
    body: str
    is_ai_generated: bool = False
    upvotes: int = 0
    is_accepted: bool = False

class AnswerManager:
    def __init__(self) -> None:
        self.answers: List[Answer] = []

    def post_answer(self, answer: Answer) -> str:
        self.answers.append(answer)
        source = "AI" if answer.is_ai_generated else "Human"
        return f"ANSWER POSTED: {source} answer by {answer.author_id} on Q{answer.question_id}."

    def accept_answer(self, answer_id: str) -> str:
        for ans in self.answers:
            if ans.answer_id == answer_id:
                ans.is_accepted = True
                return f"ACCEPTED: Answer {answer_id} is now the verified solution."
        return "ERROR: Answer not found."

    def get_top_answers(self, question_id: str) -> List[Answer]:
        q_answers = [a for a in self.answers if a.question_id == question_id]
        # Sort by accepted first, then upvotes
        return sorted(q_answers, key=lambda a: (a.is_accepted, a.upvotes), reverse=True)

def self_test() -> bool:
    manager = AnswerManager()
    manager.post_answer(Answer("A1", "Q1", "User2", "Quantum entanglement is...", False, 10))
    manager.post_answer(Answer("A2", "Q1", "ATLAS", "Entanglement occurs when...", True, 5))
    
    assert "ACCEPTED" in manager.accept_answer("A1")
    assert manager.get_top_answers("Q1")[0].answer_id == "A1" # Accepted answer wins
    print("answer_manager: OK")
    return True

if __name__ == "__main__": self_test()
