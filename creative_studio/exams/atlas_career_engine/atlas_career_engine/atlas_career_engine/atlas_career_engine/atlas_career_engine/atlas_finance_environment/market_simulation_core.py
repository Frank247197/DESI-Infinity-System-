"""ATLAS Finance Lab - Market Simulation Core (v6.2.0).

Simulates live stock market ticks and price movements.
"""
from dataclasses import dataclass
import random
VERSION = "6.2.0"

@dataclass
class Stock:
    ticker: str
    price: float
    volatility: float # How much the price jumps per tick

class MarketSimulation:
    def __init__(self) -> None:
        self.stocks = {
            "ATLS": Stock("ATLS", 150.0, 0.05),
            "TECH": Stock("TECH", 300.0, 0.03),
            "BIO": Stock("BIO", 80.0, 0.08)
        }

    def tick(self) -> str:
        """Simulates one time step of market movement."""
        movements = []
        for ticker, stock in self.stocks.items():
            # Random walk simulation
            change_pct = random.uniform(-stock.volatility, stock.volatility)
            stock.price = round(stock.price * (1 + change_pct), 2)
            movements.append(f"{ticker}: ${stock.price}")
            
        return " | ".join(movements)

def self_test() -> bool:
    market = MarketSimulation()
    # Test that tick changes prices
    initial_price = market.stocks["ATLS"].price
    market.tick()
    # Price might go up or down, but it should change
    assert market.stocks["ATLS"].price != initial_price or market.stocks["TECH"].price != 300.0
    print("market_simulation_core: OK")
    return True

if __name__ == "__main__": self_test()
