"""DESI Infinity System - Viral Spread Statistics Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class SpreadData:
    region_id: str
    total_cases: int
    total_deaths: int
    total_population: int
    days_since_first_case: int

    def __post_init__(self) -> None:
        if self.total_cases < 0 or self.total_deaths < 0 or self.total_population <= 0:
            raise ValueError("Invalid case/population counts")
        if self.total_deaths > self.total_cases:
            raise ValueError("Deaths cannot exceed total cases")

class SpreadStatistics:
    @staticmethod
    def calculate_cfr(data: SpreadData) -> float:
        """Case Fatality Rate (deaths / cases)."""
        if data.total_cases == 0: return 0.0
        return round(data.total_deaths / data.total_cases, 4)

    @staticmethod
    def calculate_attack_rate(data: SpreadData) -> float:
        """Percentage of population infected."""
        return round(data.total_cases / data.total_population, 4)

    @staticmethod
    def calculate_doubling_time(data: SpreadData) -> float:
        """Rough estimate of doubling time in days (assuming exponential growth)."""
        if data.total_cases < 2 or data.days_since_first_case <= 0:
            return 0.0
        # t_d = t * ln(2) / ln(cases)
        import math
        return round(data.days_since_first_case * math.log(2) / math.log(data.total_cases), 2)

def self_test() -> bool:
    data = SpreadData("RegionA", total_cases=10000, total_deaths=200, total_population=1000000, days_since_first_case=30)
    
    assert SpreadStatistics.calculate_cfr(data) == 0.02
    assert SpreadStatistics.calculate_attack_rate(data) == 0.01
    assert SpreadStatistics.calculate_doubling_time(data) > 0
    print("viral_spread_statistics_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
