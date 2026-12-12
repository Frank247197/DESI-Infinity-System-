"""DESI Infinity System - ATLAS Vector Memory (v6.2.0).

Stores long-term AI memories as mathematical vectors so the AI can 
remember context from past conversations and books.
"""
from dataclasses import dataclass
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class MemoryFragment:
    memory_id: str
    text: str
    embedding: List[float]

class VectorMemory:
    def __init__(self) -> None:
        self.memories: List[MemoryFragment] = []

    def save_memory(self, memory_id: str, text: str, embedding: List[float]) -> str:
        if not embedding:
            return "ERROR: Cannot save memory without embedding."
        self.memories.append(MemoryFragment(memory_id, text, embedding))
        return f"MEMORY SAVED: Fragment {memory_id} ({len(embedding)} dimensions)."

    def semantic_recall(self, query_embedding: List[float], top_k: int = 3) -> List[str]:
        """Finds the most relevant memories based on vector similarity."""
        if not self.memories:
            return []
            
        # Simple cosine similarity simulation
        scored_memories = []
        for mem in self.memories:
            # In a real system, this uses numpy or PyTorch for dot product
            score = sum(a * b for a, b in zip(query_embedding, mem.embedding))
            scored_memories.append((score, mem.text))
            
        scored_memories.sort(key=lambda x: x[0], reverse=True)
        return [text for score, text in scored_memories[:top_k]]

def self_test() -> bool:
    memory = VectorMemory()
    memory.save_memory("M1", "Patient has a penicillin allergy.", [0.9, 0.1, 0.2])
    memory.save_memory("M2", "Patient loves classical music.", [0.1, 0.9, 0.3])
    
    assert len(memory.memories) == 2
    # Query matches the allergy memory
    recalled = memory.semantic_recall([0.8, 0.0, 0.1], top_k=1)
    assert "allergy" in recalled[0]
    
    print("vector_memory: OK")
    return True

if __name__ == "__main__": self_test()
