"""ATLAS Career - Dynamic Finance Market Crash (v6.2.0).

Every finance student faces a different economic crisis.
"""
from dataclasses import dataclass
import random
VERSION = "6.2.0"

@dataclass
class MarketCrisis:
    crash_cause: str
    severity_pct: float
    affected_sector: str

class FinanceScenarioGenerator:
    def generate_crisis(self, seed: str) -> MarketCrisis:
        random.seed(seed)
        
        causes = ["Inflation Spike", "Housing Bubble Burst", "Tech Sector Collapse", "Oil Supply Shock"]
        sectors = ["Technology", "Real Estate", "Energy", "Healthcare"]
        
        return MarketCrisis(
            crash_cause=random.choice(causes),
            severity_pct=round(random.uniform(-10.0, -35.0), 1),
            affected_sector=random.choice(sectors)
        )

def self_test() -> bool:
    gen = FinanceScenarioGenerator()
    crisis_1 = gen.generate_crisis("FinStudent_A")
    crisis_2 = gen.generate_crisis("FinStudent_B")
    
    assert crisis_1.severity_pct != crisis_2.severity_pct
    print("dynamic_finance_market_crash: OK")
    return True

if __name__ == "__main__": self_test()
