"""ATLAS Finance Lab - Portfolio Manager (v6.2.0).

Tracks the student's cash, shares, and profit/loss.
"""
from dataclasses import dataclass, field
from typing import Dict
from atlas_finance_environment.market_simulation_core import MarketSimulation
from atlas_finance_environment.order_execution_engine import Order, OrderEngine
VERSION = "6.2.0"

@dataclass
class Portfolio:
    student_id: str
    cash: float = 100000.0
    holdings: Dict[str, int] = field(default_factory=dict)
    total_trades: int = 0

class PortfolioManager:
    def __init__(self, market: MarketSimulation) -> None:
        self.market = market
        self.order_engine = OrderEngine(market)

    def execute_trade(self, portfolio: Portfolio, order: Order) -> str:
        stock = self.market.stocks.get(order.ticker)
        if not stock: return "ERROR: Invalid stock."
        
        cost = stock.price * order.quantity
        
        if order.order_type == "BUY":
            if portfolio.cash < cost:
                return "REJECTED: Insufficient funds."
            portfolio.cash -= cost
            portfolio.holdings[order.ticker] = portfolio.holdings.get(order.ticker, 0) + order.quantity
            portfolio.total_trades += 1
            return f"BOUGHT: {order.quantity} {order.ticker} for ${cost:.2f}. Cash left: ${portfolio.cash:.2f}."
            
        elif order.order_type == "SELL":
            if portfolio.holdings.get(order.ticker, 0) < order.quantity:
                return "REJECTED: Not enough shares to sell."
            portfolio.cash += cost
            portfolio.holdings[order.ticker] -= order.quantity
            portfolio.total_trades += 1
            return f"SOLD: {order.quantity} {order.ticker} for ${cost:.2f}. Cash left: ${portfolio.cash:.2f}."
            
        return "ERROR: Invalid order type."

    def get_net_worth(self, portfolio: Portfolio) -> float:
        total_value = portfolio.cash
        for ticker, qty in portfolio.holdings.items():
            if ticker in self.market.stocks:
                total_value += self.market.stocks[ticker].price * qty
        return round(total_value, 2)

def self_test() -> bool:
    market = MarketSimulation()
    manager = PortfolioManager(market)
    portfolio = Portfolio("Student1")
    
    buy_order = Order("ATLS", "BUY", 100)
    assert "BOUGHT" in manager.execute_trade(portfolio, buy_order)
    
    # Net worth should be 100k (cash started at 100k, spent 15k, holds 100 shares worth 15k)
    net_worth = manager.get_net_worth(portfolio)
    assert net_worth == 100000.0
    print("portfolio_manager: OK")
    return True

if __name__ == "__main__": self_test()
