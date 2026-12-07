"""DESI Infinity System - Viral Simulation Framework (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import List, Dict

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class SimConfig:
    sim_id: str
    population: int
    initial_infected: int
    r0: float
    recovery_days: float

    def __post_init__(self) -> None:
        if self.population <= 0 or self.initial_infected <= 0:
            raise ValueError("Population and initial infected must be > 0")
        if self.r0 < 0 or self.recovery_days <= 0:
            raise ValueError("Invalid R0 or recovery days")

class SimulationFramework:
    def run_sir(self, config: SimConfig, days: int = 100) -> List[Dict[str, float]]:
        S = config.population - config.initial_infected
        I = config.initial_infected
        R = 0.0
        N = config.population
        
        # beta = R0 * gamma
        gamma = 1.0 / config.recovery_days
        beta = config.r0 * gamma
        
        history = []
        for day in range(days):
            new_infections = beta * S * I / N
            new_recoveries = gamma * I
            
            S -= new_infections
            I += new_infections - new_recoveries
            R += new_recoveries
            
            history.append({"day": day, "S": round(max(0, S), 2), "I": round(max(0, I), 2), "R": round(max(0, R), 2)})
            
        return history

def self_test() -> bool:
    framework = SimulationFramework()
    config = SimConfig("SIM1", population=1000, initial_infected=10, r0=2.5, recovery_days=10)
    history = framework.run_sir(config, days=30)
    
    assert len(history) == 30
    assert history[-1]["I"] > 0
    assert history[-1]["R"] > 0
    # Total population conservation (S + I + R) should be approx 1000
    assert abs(history[-1]["S"] + history[-1]["I"] + history[-1]["R"] - 1000) < 1.0
    print("viral_simulation_framework: OK")
    return True

if __name__ == "__main__":
    self_test()
