"""DESI Infinity System - Viral Population Dynamics Model (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class PopulationCompartment:
    region_id: str
    susceptible: int
    infected: int
    recovered: int
    vaccinated: int = 0

    def __post_init__(self) -> None:
        if self.susceptible < 0 or self.infected < 0 or self.recovered < 0 or self.vaccinated < 0:
            raise ValueError("Compartment counts cannot be negative")

    def total(self) -> int:
        return self.susceptible + self.infected + self.recovered + self.vaccinated

class PopulationDynamics:
    def __init__(self) -> None:
        self._regions: Dict[str, PopulationCompartment] = {}

    def add(self, comp: PopulationCompartment) -> None:
        if comp.region_id in self._regions:
            raise ValueError(f"duplicate region_id: {comp.region_id}")
        self._regions[comp.region_id] = comp

    def vaccinate(self, region_id: str, count: int) -> None:
        comp = self._regions[region_id]
        if count > comp.susceptible:
            raise ValueError("Not enough susceptible individuals to vaccinate")
        comp.susceptible -= count
        comp.vaccinated += count

    def infect(self, region_id: str, count: int) -> None:
        comp = self._regions[region_id]
        if count > comp.susceptible:
            raise ValueError("Not enough susceptible individuals to infect")
        comp.susceptible -= count
        comp.infected += count

    def get_herd_immunity_pct(self, region_id: str) -> float:
        comp = self._regions[region_id]
        if comp.total() == 0: return 0.0
        return round((comp.recovered + comp.vaccinated) / comp.total() * 100, 2)

def self_test() -> bool:
    dynamics = PopulationDynamics()
    dynamics.add(PopulationCompartment("NYC", susceptible=8000000, infected=100, recovered=50000))
    
    dynamics.vaccinate("NYC", 1000000)
    dynamics.infect("NYC", 1000)
    
    comp = dynamics._regions["NYC"]
    assert comp.vaccinated == 1000000
    assert comp.infected == 1100
    assert dynamics.get_herd_immunity_pct("NYC") > 12.0
    print("viral_population_dynamics_model: OK")
    return True

if __name__ == "__main__":
    self_test()
