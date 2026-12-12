"""ATLAS Career - Humanities Debate Engine (v6.2.0).

The candidate must debate an ATLAS AI agent in real-time.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class DebateArgument:
    candidate_id: str
    argument_text: str
    evidence_provided: bool

class DebateEngine:
    def respond_to_argument(self, argument: DebateArgument) -> str:
        if not argument.evidence_provided:
            return "ATLAS AI COUNTER-ARGUMENT: You provided no evidence. Your argument collapses under scrutiny. Next question."
            
        if len(argument.argument_text) < 100:
            return "ATLAS AI COUNTER-ARGUMENT: Too brief. Expand your philosophical reasoning."
            
        return "ATLAS AI: I concede that point. You have won this round."

def self_test() -> bool:
    debate = DebateEngine()
    
    weak_arg = DebateArgument("C1", "I am right because I said so.", False)
    assert "collapses under scrutiny" in debate.respond_to_argument(weak_arg)
    
    strong_arg = DebateArgument("C2", "According to Kant's categorical imperative..." + " logic"*20, True)
    assert "concede" in debate.respond_to_argument(strong_arg)
    print("humanities_debate_engine: OK")
    return True
