"""DESI Infinity System - Surgical Publication Analyzer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SurgicalPaper:
    title: str
    abstract: str
    keywords: list[str]

    def extract_relevance_score(self, target_keyword: str) -> int:
        score = 0
        if target_keyword.lower() in self.title.lower(): score += 10
        if target_keyword.lower() in self.abstract.lower(): score += 5
        if target_keyword.lower() in [k.lower() for k in self.keywords]: score += 3
        return score

def self_test() -> bool:
    paper = SurgicalPaper("Robotic Prostatectomy", "We performed 100 robotic surgeries.", ["robotic", "urology"])
    assert paper.extract_relevance_score("robotic") == 18
    print("surgical_publication_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
