"""DESI Infinity System - ATLAS Agent Council V2 (v6.2.0).

The multi-agent debate system. Before ATLAS answers a complex question,
the agents debate it to ensure accuracy.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class AgentVote:
    agent_name: str
    vote: bool # True = Approve, False = Reject
    reason: str

class AgentCouncilV2:
    def debate(self, topic: str, votes: List[AgentVote]) -> str:
        if not votes:
            return "ERROR: No agents voted."
            
        approvals = sum(1 for v in votes if v.vote)
        rejections = len(votes) - approvals
        
        # Security veto: If the Security Agent rejects, it's blocked.
        for v in votes:
            if v.agent_name == "Security_Agent" and not v.vote:
                return f"VETOED: Security Agent blocked the action. Reason: {v.reason}"
                
        if approvals > rejections:
            return f"CONSENSUS REACHED: The council approves {topic}."
        return f"DENIED: The council rejects {topic}."

def self_test() -> bool:
    council = AgentCouncilV2()
    votes = [
        AgentVote("Medical_Agent", True, "Safe procedure."),
        AgentVote("Security_Agent", True, "No violations."),
        AgentVote("Ethics_Agent", False, "Needs review.")
    ]
    assert "CONSENSUS" in council.debate("Surgery Plan", votes)
    print("atlas_agent_council_v2: OK")
    return True

if __name__ == "__main__": self_test()
