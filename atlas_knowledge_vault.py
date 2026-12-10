"""DESI Infinity System - ATLAS Knowledge Vault (v6.2.0).

This engine gives ATLAS a persistent memory. It stores research data 
and acquired knowledge in a JSON file, separate from the hardcoded Python scripts.
"""
import json
import os
from dataclasses import dataclass
from typing import Dict, Any
VERSION = "6.2.0"

@dataclass
class MemoryRecord:
    topic: str
    fact: str
    source: str

class KnowledgeVault:
    def __init__(self, vault_file: str = "atlas_memory_bank.json") -> None:
        self.vault_file = vault_file
        self.memory: Dict[str, Dict[str, str]] = {}
        self._load_vault()

    def _load_vault(self) -> None:
        """Loads the memory from disk when ATLAS boots up."""
        if os.path.exists(self.vault_file):
            with open(self.vault_file, "r") as f:
                try:
                    self.memory = json.load(f)
                except json.JSONDecodeError:
                    self.memory = {}

    def _save_vault(self) -> None:
        """Saves the memory to disk so it persists after a crash."""
        with open(self.vault_file, "w") as f:
            json.dump(self.memory, f, indent=4)

    def store_knowledge(self, record: MemoryRecord) -> str:
        """Stores a new fact ATLAS learned from an API."""
        if record.topic not in self.memory:
            self.memory[record.topic] = {}
            
        self.memory[record.topic][record.fact] = record.source
        self._save_vault()
        return f"MEMORY SAVED: ATLAS now knows '{record.fact}' about {record.topic}."

    def recall_knowledge(self, topic: str) -> str:
        """Retrieves what ATLAS has learned about a specific topic."""
        if topic in self.memory:
            facts = [f"{fact} (Source: {src})" for fact, src in self.memory[topic].items()]
            return " | ".join(facts)
        return "UNKNOWN: ATLAS has no stored memory on this topic yet."

def self_test() -> bool:
    # Use a test file so we don't clutter the main memory bank during testing
    test_vault = KnowledgeVault("test_memory.json")
    
    # 1. Store new knowledge acquired from an API
    record = MemoryRecord("Robotic Surgery", "Reduces blood loss by 40%", "PubMed_API")
    assert "MEMORY SAVED" in test_vault.store_knowledge(record)
    
    # 2. Recall the knowledge
    assert "Reduces blood loss by 40%" in test_vault.recall_knowledge("Robotic Surgery")
    
    # 3. Clean up the test file
    if os.path.exists("test_memory.json"):
        os.remove("test_memory.json")
        
    print("atlas_knowledge_vault: OK")
    return True

if __name__ == "__main__": self_test()
