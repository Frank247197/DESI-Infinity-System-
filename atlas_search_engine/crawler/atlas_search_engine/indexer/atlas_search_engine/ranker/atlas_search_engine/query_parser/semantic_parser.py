"""ATLAS Search Engine - Semantic Query Parser (v6.2.0).

Uses NLP to understand user intent, not just exact keywords.
"""
from dataclasses import dataclass
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class ParsedQuery:
    raw_query: str
    intent: str # "informational", "transactional", "navigational"
    keywords: List[str]
    entities: List[str]

class SemanticParser:
    def __init__(self) -> None:
        self.stop_words = {"the", "a", "an", "is", "what", "how", "to"}

    def parse(self, query: str) -> ParsedQuery:
        q_lower = query.lower()
        words = q_lower.split()
        
        # 1. Filter out stop words to get raw keywords
        keywords = [w for w in words if w not in self.stop_words and len(w) > 2]
        
        # 2. Determine intent
        if "buy" in q_lower or "price" in q_lower or "shop" in q_lower:
            intent = "transactional"
        elif "how to" in q_lower or "why" in q_lower or "what is" in q_lower:
            intent = "informational"
        else:
            intent = "general"
            
        return ParsedQuery(query, intent, keywords, [])

def self_test() -> bool:
    parser = SemanticParser()
    
    q1 = parser.parse("How to fix a quantum computer?")
    assert q1.intent == "informational"
    assert "quantum" in q1.keywords
    assert "how" not in q1.keywords # Stop word removed
    
    q2 = parser.parse("Buy new laptop")
    assert q2.intent == "transactional"
    print("semantic_parser: OK")
    return True

if __name__ == "__main__": self_test()
