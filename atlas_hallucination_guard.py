"""DESI Infinity System - ATLAS Hallucination Guard (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class AIResponse:
    generated_text: str
    cited_sources: List[str]

class HallucinationGuard:
    def __init__(self, valid_sources: List[str]) -> None:
        self.valid_sources = valid_sources

    def validate_response(self, response: AIResponse) -> str:
        if not response.cited_sources:
            return "BLOCKED: No citations provided. High risk of hallucination."
            
        for source in response.cited_sources:
            if source not in self.valid_sources:
                return f"BLOCKED: Fabricated source '{source}' detected."
                
        return "VERIFIED: All sources exist in the database."

def self_test() -> bool:
    guard = HallucinationGuard(valid_sources=["PubMed_123", "GISAID_456"])
    
    bad_resp = AIResponse("Drug X cures Y.", ["FakeJournal_999"])
    assert "BLOCKED" in guard.validate_response(bad_resp)
    
    good_resp = AIResponse("Drug X cures Y.", ["PubMed_123"])
    assert "VERIFIED" in guard.validate_response(good_resp)
    print("atlas_hallucination_guard: OK")
    return True

if __name__ == "__main__": self_test()
