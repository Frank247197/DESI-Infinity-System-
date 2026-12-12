"""ATLAS Career - Verified Skills Registry (v6.2.0).

The final database that stores hyper-skilled candidates and matches them 
with companies based on extreme testing results.
"""
from dataclasses import dataclass, field
from typing import Dict, List
VERSION = "6.2.0"

@dataclass
class VerifiedGenius:
    candidate_id: str
    name: str
    skills: List[str]
    percentile: float
    is_hyper_skilled: bool

class SkillsRegistry:
    def __init__(self) -> None:
        self.registry: Dict[str, VerifiedGenius] = {}

    def register_candidate(self, genius: VerifiedGenius) -> str:
        if genius.percentile < 95.0:
            return "REJECTED: Only the top 5% can enter the Verified Skills Registry."
            
        self.registry[genius.candidate_id] = genius
        return f"REGISTERED: {genius.name} is now globally visible to elite tech companies."

def self_test() -> bool:
    registry = SkillsRegistry()
    assert "REJECTED" in registry.register_candidate(VerifiedGenius("C1", "Alice", ["Python"], 90.0, True))
    assert "REGISTERED" in registry.register_candidate(VerifiedGenius("C2", "Bob", ["Rust"], 98.0, True))
    print("verified_skills_registry: OK")
    return True

if __name__ == "__main__": self_test()
