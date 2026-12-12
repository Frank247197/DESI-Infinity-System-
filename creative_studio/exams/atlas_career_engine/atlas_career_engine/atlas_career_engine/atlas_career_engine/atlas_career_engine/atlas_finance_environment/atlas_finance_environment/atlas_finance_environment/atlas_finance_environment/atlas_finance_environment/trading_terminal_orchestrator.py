"""ATLAS Finance Lab - Trading Terminal Orchestrator (v6.2.0).

The master environment. Connects the market, portfolio, and events.
"""
from dataclasses import dataclass
from atlas_finance_environment.market_simulation_core import MarketSimulation
from atlas_finance_environment.portfolio_manager import PortfolioManager, Portfolio
from atlas_finance_environment.order_execution_engine import Order
from atlas_finance_environment.economic_event_injector import EventInjector, EconomicEvent
VERSION = "6.2.0"

class TradingTerminal:
    def __init__(self) -> None:
        self.market = MarketSimulation()
        self.manager = PortfolioManager(self.market)
        self.injector = EventInjector()

    def run_simulation_step(self, portfolio: Portfolio, order: Order, event: EconomicEvent = None) -> str:
        logs = []
        
        # 1. Market moves
        logs.append(f"MARKET TICK: {self.market.tick()}")
        
        # 2. Event happens
        if event:
            logs.append(self.injector.inject_event(self.market, event))
            
        # 3. Execute student trade
        logs.append(self.manager.execute_trade(portfolio, order))
        
        # 4. Check net worth
        logs.append(f"NET WORTH: ${self.manager.get_net_worth(portfolio):,.2f}")
        
        return " | ".join(logs)

def self_test() -> bool:
    terminal = TradingTerminal()
    portfolio = Portfolio("Student1")
    order = Order("ATLS", "BUY", 10)
    event = EconomicEvent("Fed Rate Hike", -0.05, ["ATLS"])
    
    result = terminal.run_simulation_step(portfolio, order, event)
    assert "BREAKING NEWS" in result
    assert "BOUGHT" in result
    assert "NET WORTH" in result
    print("trading_terminal_orchestrator: OK")
    return True

if __name__ == "__main__": self_test()
