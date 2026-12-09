"""DESI Infinity System - ATLAS Multi-Agent Council (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class AgentOpinion:
    agent_name: str
    recommendation: str
    agrees_with_surgery: bool

class AgentCouncil:
    def vote(self, opinions: List[AgentOpinion]) -> str:
        if not opinions:
            return "ERROR: No agents reported."
            
        for op in opinions:
            if op.agent_name == "Safety_Agent" and not op.agrees_with_surgery:
                return "VETO: Safety Agent blocked the surgery."
                
        yes_votes = sum(1 for op in opinions if op.agrees_with_surgery)
        if yes_votes > len(opinions) / 2:
            return "CONSENSUS: Council approves surgical plan."
        return "REJECTED: Majority of agents disagree."

def self_test() -> bool:
    council = AgentCouncil()
    ops1 = [
        AgentOpinion("Neuro", "Proceed", True),
        AgentOpinion("Pharma", "Proceed", True),
        AgentOpinion("Safety", "Proceed", True)
    ]
    assert "CONSENSUS" in council.vote(ops1)
    
    ops2 = [
        AgentOpinion("Neuro", "Proceed", True),
        AgentOpinion("Safety", "Too risky", False)
    ]
    assert "VETO" in council.vote(ops2)
    print("atlas_multi_agent_council: OK")
    return True

if __name__ == "__main__": self_test()
