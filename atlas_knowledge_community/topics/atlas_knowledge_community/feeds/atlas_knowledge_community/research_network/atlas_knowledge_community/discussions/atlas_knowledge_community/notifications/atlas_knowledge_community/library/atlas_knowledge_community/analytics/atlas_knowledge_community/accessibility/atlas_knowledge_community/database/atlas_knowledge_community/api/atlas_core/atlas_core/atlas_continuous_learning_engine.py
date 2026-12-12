"""DESI Infinity System - ATLAS Continuous Learning Engine (v6.2.0).

Handles the AI's ability to learn from new data without forgetting old data.
"""
from dataclasses import dataclass, field
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class KnowledgeFragment:
    source: str
    fact: str
    confidence: float

class ContinuousLearningEngine:
    def __init__(self) -> None:
        # The Long-Term Memory bank
        self.knowledge_base: Dict[str, KnowledgeFragment] = {}

    def ingest_fragment(self, frag: KnowledgeFragment) -> str:
        if frag.confidence < 0.8:
            return f"REJECTED: Confidence {frag.confidence} is too low to memorize."
            
        self.knowledge_base[frag.fact] = frag
        return f"LEARNED: '{frag.fact}' from {frag.source}."

    def recall(self, keyword: str) -> List[str]:
        matches = []
        for fact in self.knowledge_base.keys():
            if keyword.lower() in fact.lower():
                matches.append(fact)
        return matches

def self_test() -> bool:
    engine = ContinuousLearningEngine()
    
    assert "LEARNED" in engine.ingest_fragment(KnowledgeFragment("MIT_Book", "E=mc^2", 0.99))
    assert "REJECTED" in engine.ingest_fragment(KnowledgeFragment("Blog", "Aliens built pyramids", 0.2))
    
    assert len(engine.recall("mc^2")) == 1
    print("atlas_continuous_learning_engine: OK")
    return True

if __name__ == "__main__": self_test()
