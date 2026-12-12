"""ATLAS Career - AI Defense Panel (v6.2.0).

Forces candidates to defend their code/thesis against three different 
ATLAS AI agents (The Skeptic, The Ethicist, The Engineer).
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class DefenseArgument:
    candidate_statement: str
    logic_score: float # 0.0 to 1.0
    evidence_score: float # 0.0 to 1.0

class AIDefensePanel:
    def evaluate_defense(self, argument: DefenseArgument) -> str:
        if argument.logic_score < 0.8:
            return "REJECTED BY THE SKEPTIC: Your logic has a flaw. Explain why your algorithm handles edge cases."
            
        if argument.evidence_score < 0.8:
            return "REJECTED BY THE ENGINEER: You lack empirical proof. Where are your benchmarks?"
            
        return "DEFENSE PASSED: The AI panel is satisfied with your mastery. You are certified."

def self_test() -> bool:
    panel = AIDefensePanel()
    assert "SKEPTIC" in panel.evaluate_defense(DefenseArgument("I used recursion", 0.5, 0.9))
    assert "PASSED" in panel.evaluate_defense(DefenseArgument("Recursion is O(log n)", 0.9, 0.9))
    print("ai_defense_panel: OK")
    return True

if __name__ == "__main__": self_test()
