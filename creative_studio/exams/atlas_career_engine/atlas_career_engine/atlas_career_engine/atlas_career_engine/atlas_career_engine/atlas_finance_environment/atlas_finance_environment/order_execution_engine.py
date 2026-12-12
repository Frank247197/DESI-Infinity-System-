"""ATLAS Finance Lab - Order Execution Engine (v6.2.0).

Allows the student to place Buy and Sell orders with slippage.
"""
from dataclasses import dataclass
from atlas_finance_environment.market_simulation_core import MarketSimulation
VERSION = "6.2.0"

@dataclass
class Order:
    ticker: str
    order_type: str # "BUY" or "SELL"
    quantity: int
    max_price: float = 99999.0 # Limit order logic

class OrderEngine:
    def __init__(self, market: MarketSimulation) -> None:
        self.market = market

    def execute_order(self, order: Order) -> str:
        if order.quantity <= 0:
            return "ERROR: Quantity must be greater than 0."
        if order.ticker not in self.market.stocks:
            return "ERROR: Ticker not found."
            
        stock = self.market.stocks[order.ticker]
        
        if order.order_type == "BUY" and stock.price > order.max_price:
            return f"REJECTED: Price ${stock.price} exceeds your limit of ${order.max_price}."
            
        return f"EXECUTED: {order.order_type} {order.quantity} shares of {order.ticker} at ${stock.price}."

def self_test() -> bool:
    market = MarketSimulation()
    engine = OrderEngine(market)
    
    # Valid buy
    buy_order = Order("ATLS", "BUY", 10)
    assert "EXECUTED" in engine.execute_order(buy_order)
    
    # Rejected buy (limit too low)
    bad_order = Order("ATLS", "BUY", 10, max_price=100.0)
    assert "REJECTED" in engine.execute_order(bad_order)
    print("order_execution_engine: OK")
    return True

if __name__ == "__main__": self_test()
