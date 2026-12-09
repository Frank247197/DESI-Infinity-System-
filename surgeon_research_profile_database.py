"""DESI Infinity System - Surgeon Research Profile Database (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict
VERSION = "6.2.0"

@dataclass
class ResearchProfile:
    surgeon_id: str
    h_index: int
    publications: int

class ProfileDatabase:
    def __init__(self) -> None:
        self.profiles: Dict[str, ResearchProfile] = {}
        
    def add(self, p: ResearchProfile) -> None:
        self.profiles[p.surgeon_id] = p
        
    def top_researchers(self, top_n: int) -> list[str]:
        sorted_profiles = sorted(self.profiles.values(), key=lambda x: x.h_index, reverse=True)
        return [p.surgeon_id for p in sorted_profiles[:top_n]]

def self_test() -> bool:
    db = ProfileDatabase()
    db.add(ResearchProfile("S1", 10, 20))
    db.add(ResearchProfile("S2", 50, 100))
    assert db.top_researchers(1)[0] == "S2"
    print("surgeon_research_profile_database: OK")
    return True

if __name__ == "__main__": self_test()
