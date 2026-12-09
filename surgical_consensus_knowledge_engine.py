"""DESI Infinity System - Surgical Consensus Knowledge Engine (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class ConsensusVote:
    votes_for: int
    votes_against: int

    def determine_consensus(self) -> str:
        total = self.votes_for + self.votes_against
        if total == 0: return "NO DATA"
        if (self.votes_for / total) >= 0.75:
            return "CONSENSUS: Adopt guideline."
        return "DISAGREEMENT: Controversial topic."

def self_test() -> bool:
    assert "CONSENSUS" in ConsensusVote(8, 2).determine_consensus()
    assert "DISAGREEMENT" in ConsensusVote(4, 6).determine_consensus()
    print("surgical_consensus_knowledge_engine: OK")
    return True

if __name__ == "__main__": self_test()
