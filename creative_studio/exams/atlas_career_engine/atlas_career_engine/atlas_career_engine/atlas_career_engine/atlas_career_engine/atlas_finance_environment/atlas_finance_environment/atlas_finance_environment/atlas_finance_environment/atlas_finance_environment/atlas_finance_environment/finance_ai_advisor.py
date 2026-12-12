"""ATLAS Finance Lab - AI Advisor (v6.2.0).

The AI mentor that analyzes the student's portfolio and gives ethical advice.
"""
from dataclasses import dataclass
from atlas_finance_environment.portfolio_manager import Portfolio
VERSION = "6.2.0"

class FinanceAIAdvisor:
    def analyze_portfolio(self, portfolio: Portfolio) -> str:
        if portfolio.cash < 10000.0:
            return "AI ADVISOR: Your cash reserves are dangerously low. A good business person always keeps a safety net."
            
        if len(portfolio.holdings) == 0:
            return "AI ADVISOR: You are holding 100% cash. While safe, you are missing out on growth. Consider diversifying."
            
        if len(portfolio.holdings) == 1:
            return "AI ADVISOR: WARNING! You put all your money into one stock. This is gambling, not investing. Diversify immediately."
            
        return "AI ADVISOR: Your portfolio is well-balanced. You are thinking like a true institutional investor."

def self_test() -> bool:
    advisor = FinanceAIAdvisor()
    
    risky_portfolio = Portfolio("C1", cash=5000.0, holdings={"ATLS": 100})
    assert "safety net" in advisor.analyze_portfolio(risky_portfolio)
    
    balanced_portfolio = Portfolio("C2", cash=50000.0, holdings={"ATLS": 10, "TECH": 20, "BIO": 30})
    assert "well-balanced" in advisor.analyze_portfolio(balanced_portfolio)
    print("finance_ai_advisor: OK")
    return True

if __name__ == "__main__": self_test()
