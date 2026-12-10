"""DESI Infinity System - ATLAS ACSI Business & Finance (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class CompanyHealth:
    revenue: float
    expenses: float
    cash_reserves: float

    def calculate_runway(self) -> str:
        monthly_burn = self.expenses - self.revenue
        if monthly_burn <= 0:
            return "PROFITABLE: Company is cash-flow positive."
            
        runway_months = self.cash_reserves / monthly_burn
        return f"RUNWAY: Company has {round(runway_months, 1)} months of cash left."

def self_test() -> bool:
    company = CompanyHealth(revenue=5000.0, expenses=15000.0, cash_reserves=100000.0)
    assert "10.0 months" in company.calculate_runway()
    print("atlas_acsi_business_finance: OK")
    return True

if __name__ == "__main__": self_test()
