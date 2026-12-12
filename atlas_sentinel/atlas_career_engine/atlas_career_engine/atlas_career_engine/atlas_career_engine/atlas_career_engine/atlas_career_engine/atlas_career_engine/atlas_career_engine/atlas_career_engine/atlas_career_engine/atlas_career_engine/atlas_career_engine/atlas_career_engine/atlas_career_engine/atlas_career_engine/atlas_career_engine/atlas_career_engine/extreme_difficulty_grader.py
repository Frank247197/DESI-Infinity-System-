"""ATLAS Career - Extreme Difficulty Grader (v6.2.0).

Shifts the passing threshold to 90% for top-tier companies.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

class ExtremeGrader:
    def get_tier_threshold(self, tier: str) -> float:
        tiers = {
            "entry_level": 80.0,
            "professional": 85.0,
            "top_tech_company": 90.0,
            "world_class_genius": 95.0
        }
        return tiers.get(tier.lower(), 90.0)

    def evaluate(self, score: float, tier: str) -> str:
        threshold = self.get_tier_threshold(tier)
        if score >= threshold:
            return f"PASS: Score {score}% meets the {threshold}% threshold for {tier}."
        return f"FAIL: Score {score}% is below the {threshold}% threshold for {tier}."

def self_test() -> bool:
    grader = ExtremeGrader()
    assert "FAIL" in grader.evaluate(88.0, "top_tech_company")
    assert "PASS" in grader.evaluate(96.0, "world_class_genius")
    print("extreme_difficulty_grader: OK")
    return True

if __name__ == "__main__": self_test()
