"""ATLAS UKRC - Community Analytics (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

class CommunityAnalytics:
    def calculate_growth_rate(self, current_members: int, previous_members: int) -> str:
        if previous_members == 0:
            return "N/A (New Community)"
            
        growth = ((current_members - previous_members) / previous_members) * 100
        return f"{round(growth, 1)}% Growth"

def self_test() -> bool:
    analytics = CommunityAnalytics()
    assert analytics.calculate_growth_rate(120, 100) == "20.0% Growth"
    assert analytics.calculate_growth_rate(100, 0) == "N/A (New Community)"
    print("community_analytics: OK")
    return True

if __name__ == "__main__": self_test()
