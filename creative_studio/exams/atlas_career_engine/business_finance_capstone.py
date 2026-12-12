"""ATLAS Career - Business Finance Capstone (v6.2.0).

Gives the student virtual capital to run a company. If they go bankrupt, they fail.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class CompanyState:
    cash_balance: float
    employees: int
    market_share: float

@dataclass
class BusinessDecision:
    marketing_spend: float
    rnd_spend: float
    hire_count: int

class BusinessSimulation:
    def __init__(self, initial_capital: float = 1000000.0) -> None:
        self.state = CompanyState(initial_capital, 5, 0.05)

    def simulate_quarter(self, decision: BusinessDecision) -> str:
        if decision.marketing_spend < 0 or decision.rnd_spend < 0:
            return "ERROR: Cannot spend negative money."
            
        total_spend = decision.marketing_spend + decision.rnd_spend + (decision.hire_count * 50000)
        self.state.cash_balance -= total_spend
        
        if self.state.cash_balance < 0:
            return "BANKRUPTCY: You ran out of cash. Exam failed."
            
        # Calculate returns based on spending
        revenue = (decision.marketing_spend * 1.5) + (decision.rnd_spend * 2.0) + (decision.hire_count * 100000)
        self.state.cash_balance += revenue
        self.state.employees += decision.hire_count
        self.state.market_share += (decision.marketing_spend / 1000000.0)
        
        return f"QUARTER END: Revenue ${revenue:,.2f}. New Balance: ${self.state.cash_balance:,.2f}. Employees: {self.state.employees}."

def self_test() -> bool:
    sim = BusinessSimulation(1000000.0)
    
    # Bad decision -> Bankruptcy
    bad_move = BusinessDecision(marketing_spend=2000000.0, rnd_spend=0, hire_count=0)
    assert "BANKRUPTCY" in sim.simulate_quarter(bad_move)
    
    # Good decision
    sim2 = BusinessSimulation(1000000.0)
    good_move = BusinessDecision(marketing_spend=100000.0, rnd_spend=200000.0, hire_count=2)
    assert "QUARTER END" in sim2.simulate_quarter(good_move)
    print("business_finance_capstone: OK")
    return True

if __name__ == "__main__": self_test()
