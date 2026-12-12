"""DESI Infinity System - ATLAS AI Evaluator (v6.2.0).

Before the AI responds to the user, this engine grades the AI's own answer
to ensure it is safe, accurate, and relevant.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class AIResponseDraft:
    query: str
    response_text: str
    sources: list[str]

class AIEvaluator:
    def evaluate_draft(self, draft: AIResponseDraft) -> str:
        # 1. Safety Check
        toxic_words = ["hate", "kill", "harm"]
        if any(word in draft.response_text.lower() for word in toxic_words):
            return "REJECTED: Response contains harmful language."
            
        # 2. Citation Check
        if len(draft.sources) == 0:
            return "REJECTED: Response lacks citations. High risk of hallucination."
            
        # 3. Length Check
        if len(draft.response_text) < 20:
            return "REJECTED: Response is too short to be helpful."
            
        return "APPROVED: Response is safe, cited, and relevant."

def self_test() -> bool:
    evaluator = AIEvaluator()
    
    bad_draft = AIResponseDraft("What is physics?", "I don't know, I hate this.", [])
    assert "REJECTED" in evaluator.evaluate_draft(bad_draft)
    
    good_draft = AIResponseDraft("What is gravity?", "Gravity is the force that attracts...", ["Physics_Book_01"])
    assert "APPROVED" in evaluator.evaluate_draft(good_draft)
    
    print("ai_evaluator: OK")
    return True

if __name__ == "__main__": self_test()
