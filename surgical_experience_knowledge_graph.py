"""DESI Infinity System - Surgical Experience Knowledge Graph (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict, List
VERSION = "6.2.0"

class ExperienceGraph:
    def __init__(self) -> None:
        # Maps Surgeon -> Procedure -> Count
        self.graph: Dict[str, Dict[str, int]] = {}
        
    def add_experience(self, surgeon: str, procedure: str) -> None:
        if surgeon not in self.graph: self.graph[surgeon] = {}
        self.graph[surgeon][procedure] = self.graph[surgeon].get(procedure, 0) + 1
        
    def get_expertise(self, surgeon: str) -> str:
        if surgeon not in self.graph: return "No data."
        procs = self.graph[surgeon]
        top_proc = max(procs, key=procs.get)
        return f"TOP EXPERTISE: {top_proc} ({procs[top_proc]} cases)"

def self_test() -> bool:
    eg = ExperienceGraph()
    eg.add_experience("S1", "Appendectomy")
    eg.add_experience("S1", "Appendectomy")
    eg.add_experience("S1", "Cholecystectomy")
    assert "Appendectomy (2" in eg.get_expertise("S1")
    print("surgical_experience_knowledge_graph: OK")
    return True

if __name__ == "__main__": self_test()
