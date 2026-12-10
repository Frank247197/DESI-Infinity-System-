"""DESI Infinity System - ATLAS Respectful Governance (v6.2.0).

Implements Section 15 (RICGE). Ensures ATLAS never insults, degrades, 
or retaliates, maintaining professional empathy at all times.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class AIResponse:
    text: str
    sentiment_score: float # -1.0 (hostile) to 1.0 (empathetic)

class RespectfulGovernance:
    def __init__(self) -> None:
        # Words ATLAS is forbidden from using in a hostile context
        self.toxic_keywords = ["stupid", "idiot", "shut up", "hate you"]

    def filter_response(self, response: AIResponse) -> str:
        text_lower = response.text.lower()
        
        # Rule 1: Zero tolerance for toxic language
        if any(word in text_lower for word in self.toxic_keywords):
            return "BLOCKED: Response contains toxic language. Rephrasing required."
            
        # Rule 2: Must maintain empathy if user is frustrated
        if response.sentiment_score < -0.5:
            return "BLOCKED: Response is too aggressive or dismissive. Inject empathy."
            
        return "APPROVED: Response is respectful and professional."

def self_test() -> bool:
    guard = RespectfulGovernance()
    
    toxic = AIResponse("That is a stupid question.", -0.8)
    assert "BLOCKED" in guard.filter_response(toxic)
    
    empathetic = AIResponse("I understand your frustration. Let's review the data.", 0.6)
    assert "APPROVED" in guard.filter_response(empathetic)
    print("atlas_respectful_governance: OK")
    return True

if __name__ == "__main__": self_test()
