"""DESI Infinity System - ATLAS Devil's Advocate Engine (v6.2.0).

Section 10.2 of the ACSI blueprint. Forces ATLAS to challenge the user's 
proposal to find flaws before implementation.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class Proposal:
    title: str
    budget: float
    claims: List[str]

class DevilsAdvocate:
    def critique_proposal(self, proposal: Proposal) -> str:
        critiques = []
        if proposal.budget < 1000.0 and "large scale" in " ".join(proposal.claims).lower():
            critiques.append("CRITIQUE: Budget is too low for a large-scale project.")
            
        if "guaranteed" in " ".join(proposal.claims).lower():
            critiques.append("CRITIQUE: Science does not guarantee outcomes. Remove guarantee claims.")
            
        if not critiques:
            return "ADVOCATE: Proposal appears logically sound based on current data."
            
        return " | ".join(critiques)

def self_test() -> bool:
    advocate = DevilsAdvocate()
    p1 = Proposal("AI Factory", 500.0, ["We will build a large scale factory", "It is guaranteed to work"])
    
    critique = advocate.critique_proposal(p1)
    assert "Budget is too low" in critique
    assert "guarantee" in critique
    print("atlas_devils_advocate_engine: OK")
    return True

if __name__ == "__main__": self_test()
