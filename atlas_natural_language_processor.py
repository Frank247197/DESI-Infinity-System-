"""DESI Infinity System - ATLAS Natural Language Processor (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class NLPResult:
    intent: str
    entities: List[str]

class NLPProcessor:
    def parse_query(self, text: str) -> NLPResult:
        text_lower = text.lower()
        
        # Simple rule-based intent extraction
        if "diagnose" in text_lower or "what is wrong" in text_lower:
            intent = "DIAGNOSTIC_QUERY"
        elif "plan" in text_lower or "surgery" in text_lower:
            intent = "SURGICAL_PLANNING"
        elif "research" in text_lower or "paper" in text_lower:
            intent = "RESEARCH_QUERY"
        else:
            intent = "GENERAL_QUERY"
            
        # Simple entity extraction (e.g., finding body parts or diseases)
        entities = []
        known_entities = ["brain", "heart", "liver", "cancer", "diabetes", "fracture"]
        for entity in known_entities:
            if entity in text_lower:
                entities.append(entity)
                
        return NLPResult(intent, entities)

def self_test() -> bool:
    nlp = NLPProcessor()
    res1 = nlp.parse_query("What is wrong with the patient's heart?")
    assert res1.intent == "DIAGNOSTIC_QUERY"
    assert "heart" in res1.entities
    
    res2 = nlp.parse_query("Find the latest research on liver cancer")
    assert res2.intent == "RESEARCH_QUERY"
    assert "liver" in res2.entities and "cancer" in res2.entities
    
    print("atlas_natural_language_processor: OK")
    return True

if __name__ == "__main__": self_test()
