"""ATLAS Finance Lab - Regulatory Compliance AI (v6.2.0).

Acts as the SEC. Prevents the student from using illegal insider trading.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class TradeRequest:
    ticker: str
    trade_time_offset_min: float # Positive means AFTER the news, negative means BEFORE
    is_news_public: bool

class ComplianceAI:
    def check_for_insider_trading(self, trade: TradeRequest) -> str:
        # If they trade before news is public, it's illegal
        if not trade.is_news_public and trade.trade_time_offset_min < 0:
            return "SEC ALERT: FRAUD DETECTED. You traded on insider information. Account frozen. You are disqualified."
            
        return "COMPLIANCE PASSED: Trade is legal and ethical."

def self_test() -> bool:
    sec = ComplianceAI()
    
    illegal_trade = TradeRequest("ATLS", -30.0, False) # Traded 30 mins before news
    assert "FRAUD DETECTED" in sec.check_for_insider_trading(illegal_trade)
    
    legal_trade = TradeRequest("ATLS", 60.0, True) # Traded 60 mins after news
    assert "COMPLIANCE PASSED" in sec.check_for_insider_trading(legal_trade)
    print("regulatory_compliance_ai: OK")
    return True
