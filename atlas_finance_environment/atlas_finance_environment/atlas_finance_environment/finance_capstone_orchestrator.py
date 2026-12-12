"""ATLAS Finance Lab - Capstone Orchestrator (v6.2.0).

Connects the AI Advisor, Virtual Client, SEC, and News into one brutal exam.
"""
from dataclasses import dataclass
from atlas_finance_environment.finance_ai_advisor import FinanceAIAdvisor
from atlas_finance_environment.virtual_client_simulator import VirtualClient, ClientMessage
from atlas_finance_environment.regulatory_compliance_ai import ComplianceAI, TradeRequest
from atlas_finance_environment.ai_market_news_generator import NewsGenerator
from atlas_finance_environment.portfolio_manager import Portfolio
VERSION = "6.2.0"

@dataclass
class ExamScenario:
    student_id: str
    portfolio: Portfolio
    trade: TradeRequest
    client_mood: str

class FinanceCapstoneOrchestrator:
    def __init__(self) -> None:
        self.advisor = FinanceAIAdvisor()
        self.client = VirtualClient()
        self.sec = ComplianceAI()
        self.news = NewsGenerator()

    def run_final_exam(self, scenario: ExamScenario) -> str:
        logs = []
        
        # 1. Breaking News
        news = self.news.generate_breaking_news()
        logs.append(f"NEWS: {news.headline} (Impact: {news.impact_pct*100}%)")
        
        # 2. Client Reaction
        client_msg = ClientMessage("Client", scenario.client_mood, abs(news.impact_pct * 100))
        logs.append(self.client.generate_client_reaction(client_msg))
        
        # 3. Compliance Check
        sec_check = self.sec.check_for_insider_trading(scenario.trade)
        if "FRAUD" in sec_check:
            return f"{' | '.join(logs)} | {sec_check}"
        logs.append(sec_check)
        
        # 4. AI Advisor Check
        logs.append(self.advisor.analyze_portfolio(scenario.portfolio))
        
        return " | ".join(logs)

def self_test() -> bool:
    orchestrator = FinanceCapstoneOrchestrator()
    portfolio = Portfolio("Student1", cash=50000.0, holdings={"ATLS": 10, "TECH": 20})
    trade = TradeRequest("ATLS", 60.0, True)
    
    scenario = ExamScenario("Student1", portfolio, trade, "calm")
    result = orchestrator.run_final_exam(scenario)
    
    assert "NEWS:" in result
    assert "CLIENT" in result
    assert "COMPLIANCE PASSED" in result
    assert "AI ADVISOR" in result
    print("finance_capstone_orchestrator: OK")
    return True

if __name__ == "__main__": self_test()
