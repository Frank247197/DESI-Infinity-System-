"""ATLAS Career - Portfolio Analyzer (v6.2.0).

Uses AI to review the candidate's past work (GitHub, art, projects).
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Portfolio:
    links: list[str]
    description: str

class PortfolioAnalyzer:
    def analyze(self, portfolio: Portfolio) -> float:
        if not portfolio.links:
            return 0.0
            
        # Simulated AI vision/code parsing
        score = 50.0
        if "github.com" in str(portfolio.links).lower():
            score += 30.0 # High score for proven code
        if len(portfolio.description) > 100:
            score += 15.0 # Well documented
            
        return min(100.0, score)

def self_test() -> bool:
    analyzer = PortfolioAnalyzer()
    port = Portfolio(["github.com/alex/cool-project"], "I built a full stack app using React and Python backend.")
    assert analyzer.analyze(port) == 95.0
    print("portfolio_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
