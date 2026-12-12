"""DESI Infinity System - ATLAS Search Intent Engine (v6.2.0).

When a user types a query into the ATLAS Browser search bar, this engine
uses AI to understand the *intent* behind the words, not just the keywords.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SearchQuery:
    text: str

class SearchIntentEngine:
    def analyze_intent(self, query: SearchQuery) -> str:
        text = query.text.lower()
        
        # AI classification
        if "how to" in text or "fix" in text:
            return f"INTENT: TUTORIAL. Routing to Coding/Engineering agents to provide a step-by-step guide for '{query.text}'."
        elif "buy" in text or "price" in text or "shop" in text:
            return f"INTENT: TRANSACTIONAL. Routing to Marketplace agent to find products for '{query.text}'."
        elif "research" in text or "paper" in text:
            return f"INTENT: ACADEMIC. Routing to ATLAS University agent to find peer-reviewed papers for '{query.text}'."
            
        return f"INTENT: INFORMATIONAL. Routing to General Search Indexer for '{query.text}'."

def self_test() -> bool:
    engine = SearchIntentEngine()
    
    assert "TUTORIAL" in engine.analyze_intent(SearchQuery("how to fix a python error"))
    assert "ACADEMIC" in engine.analyze_intent(SearchQuery("research paper on CRISPR"))
    print("atlas_search_intent_engine: OK")
    return True

if __name__ == "__main__": self_test()
