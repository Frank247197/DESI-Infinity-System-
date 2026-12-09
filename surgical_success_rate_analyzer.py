"""DESI Infinity System - Surgical Success Rate Analyzer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SuccessRate:
    successful_cases: int
    total_cases: int

    def percentage(self) -> str:
        if self.total_cases == 0:
            raise ValueError("Total cases cannot be zero")
        rate = (self.successful_cases / self.total_cases) * 100
        if rate >= 95.0: return f"EXCELLENT: {rate:.1f}% success rate."
        if rate >= 80.0: return f"GOOD: {rate:.1f}% success rate."
        return f"POOR: {rate:.1f}% success rate. Review technique."

def self_test() -> bool:
    assert "EXCELLENT" in SuccessRate(98, 100).percentage()
    assert "POOR" in SuccessRate(70, 100).percentage()
    print("surgical_success_rate_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
