"""ATLAS Physics Lab - DC Analysis (v6.2.0).

Calculates total resistance, current, and voltage drops for basic 
DC circuits (Series and Parallel).
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class DCResistor:
    name: str
    resistance_ohms: float

class DCCircuit:
    def __init__(self, voltage_source: float) -> None:
        self.voltage_source = voltage_source
        self.components: List[DCResistor] = []

    def add_resistor(self, res: DCResistor) -> None:
        if res.resistance_ohms <= 0:
            raise ValueError("Resistance must be greater than 0.")
        self.components.append(res)

    def analyze_series(self) -> dict:
        if not self.components: return {}
        total_r = sum(r.resistance_ohms for r in self.components)
        current = self.voltage_source / total_r
        
        voltage_drops = {r.name: round(current * r.resistance_ohms, 4) for r in self.components}
        
        return {"Total Resistance": round(total_r, 4), "Current (A)": round(current, 4), "Voltage Drops": voltage_drops}

    def analyze_parallel(self) -> dict:
        if not self.components: return {}
        total_r = 1.0 / sum(1.0 / r.resistance_ohms for r in self.components)
        total_current = self.voltage_source / total_r
        
        branch_currents = {r.name: round(self.voltage_source / r.resistance_ohms, 4) for r in self.components}
        
        return {"Total Resistance": round(total_r, 4), "Total Current (A)": round(total_current, 4), "Branch Currents": branch_currents}

def self_test() -> bool:
    # Series Circuit: 10V source, two 5 ohm resistors
    circuit = DCCircuit(10.0)
    circuit.add_resistor(DCResistor("R1", 5.0))
    circuit.add_resistor(DCResistor("R2", 5.0))
    
    series = circuit.analyze_series()
    assert series["Total Resistance"] == 10.0
    assert series["Current (A)"] == 1.0
    assert series["Voltage Drops"]["R1"] == 5.0
    
    # Parallel Circuit: 10V source, two 5 ohm resistors
    parallel = circuit.analyze_parallel()
    assert parallel["Total Resistance"] == 2.5
    assert parallel["Total Current (A)"] == 4.0
    assert parallel["Branch Currents"]["R1"] == 2.0
    
    print("dc_analysis: OK")
    return True

if __name__ == "__main__": self_test()
