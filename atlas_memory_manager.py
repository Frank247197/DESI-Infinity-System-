"""DESI Infinity System - ATLAS Memory Manager (v6.2.0)."""
from dataclasses import dataclass, field
from typing import Dict
VERSION = "6.2.0"

@dataclass
class ATLASMemory:
    working_memory: Dict[str, str] = field(default_factory=dict)
    long_term_memory: Dict[str, str] = field(default_factory=dict)

    def save_to_long_term(self, key: str) -> str:
        if key not in self.working_memory:
            return "ERROR: Data not in working memory."
            
        self.long_term_memory[key] = self.working_memory.pop(key)
        return f"SAVED: '{key}' committed to long-term memory."

    def recall(self, key: str) -> str:
        if key in self.working_memory:
            return f"WORKING: {self.working_memory[key]}"
        if key in self.long_term_memory:
            return f"LONG-TERM: {self.long_term_memory[key]}"
        return "NOT FOUND: Memory does not exist."

def self_test() -> bool:
    memory = ATLASMemory()
    memory.working_memory["patient_123"] = "Allergic to penicillin"
    
    assert "WORKING" in memory.recall("patient_123")
    assert "SAVED" in memory.save_to_long_term("patient_123")
    assert "LONG-TERM" in memory.recall("patient_123")
    print("atlas_memory_manager: OK")
    return True

if __name__ == "__main__": self_test()
