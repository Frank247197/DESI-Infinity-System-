"""ATLAS UKRC - Recommendation Engine (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class ContentItem:
    content_id: str
    topics: List[str]
    score: float = 0.0

class RecommendationEngine:
    def recommend(self, user_interests: List[str], available_content: List[ContentItem]) -> List[ContentItem]:
        # Simple matching algorithm: score content based on how many user interests match
        for item in available_content:
            matches = len(set(user_interests) & set(item.topics))
            item.score = matches * 10.0
            
        # Return sorted by highest score
        return sorted(available_content, key=lambda x: x.score, reverse=True)

def self_test() -> bool:
    engine = RecommendationEngine()
    content = [
        ContentItem("C1", ["physics", "quantum"]),
        ContentItem("C2", ["biology", "genetics"]),
        ContentItem("C3", ["physics", "math"])
    ]
    
    recommended = engine.recommend(["physics"], content)
    assert recommended[0].content_id == "C1" or recommended[0].content_id == "C3"
    assert recommended[0].score == 10.0
    assert recommended[2].score == 0.0
    print("recommendation_engine: OK")
    return True

if __name__ == "__main__": self_test()
