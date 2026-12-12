"""ATLAS Finance Lab - Economic Event Injector (v6.2.0).

Injects breaking news (e.g., rate hikes, crashes) that force the student to react.
"""
from dataclasses import dataclass
from atlas_finance_environment.market_simulation_core import MarketSimulation
VERSION = "6.2.0"

@dataclass
class EconomicEvent:
    event_name: str
    impact_pct: float # e.g., -0.20 for a 20% crash
    affected_tickers: list[str]

class EventInjector:
    def inject_event(self, market: MarketSimulation, event: EconomicEvent) -> str:
        for ticker in event.affected_tickers:
            if ticker in market.stocks:
                stock = market.stocks[ticker]
                stock.price = round(stock.price * (1 + event.impact_pct), 2)
                
        return f"BREAKING NEWS: {event.event_name}! Affected stocks moved by {event.impact_pct*100}%."

def self_test() -> bool:
    market = MarketSimulation()
    injector = EventInjector()
    
    initial_price = market.stocks["TECH"].price
    crash = EconomicEvent("Tech Sector Crash", -0.20, ["TECH"])
    
    assert "BREAKING NEWS" in injector.inject_event(market, crash)
    assert market.stocks["TECH"].price == initial_price * 0.8
    print("economic_event_injector: OK")
    return True

if __name__ == "__main__": self_test()
