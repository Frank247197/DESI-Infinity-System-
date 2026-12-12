"""ATLAS Career - Humanities Critical Analysis Capstone (v6.2.0).

Tests Liberal Arts students by forcing them to write a thesis and 
defend it against logical fallacies.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class HumanitiesEssay:
    candidate_id: str
    thesis_statement: str
    body_paragraphs: str
    citations: list[str]

class HumanitiesCapstone:
    def __init__(self) -> None:
        self.logical_fallacies = ["strawman", "ad hominem", "slippery slope", "appeal to emotion"]

    def evaluate_essay(self, essay: HumanitiesEssay) -> str:
        if len(essay.body_paragraphs) < 300:
            return "FAILED: Essay lacks depth. A humanities thesis requires extensive argumentation."
            
        if len(essay.citations) < 3:
            return "FAILED: Insufficient citations. You must reference established texts."
            
        for fallacy in self.logical_fallacies:
            if fallacy in essay.body_paragraphs.lower():
                return f"FAILED: You used the logical fallacy '{fallacy}' in your argument."
                
        return "PASSED: Essay is logically sound and well-cited."

def self_test() -> bool:
    capstone = HumanitiesCapstone()
    
    bad_essay = HumanitiesEssay("C1", "Capitalism is bad.", "People who like it are evil (ad hominem).", ["1"])
    assert "FAILED" in capstone.evaluate_essay(bad_essay)
    
    good_essay = HumanitiesEssay("C2", "The industrial revolution changed society.", "According to Smith, the shift caused..." + " argument"*50, ["Smith_1776", "Marx_1867", "Keynes_1936"])
    assert "PASSED" in capstone.evaluate_essay(good_essay)
    print("humanities_critical_analysis_capstone: OK")
    return True

if __name__ == "__main__": self_test()
