"""DESI Infinity System - ATLAS Quantum Physics Lab (v6.2.0).

Students simulate qubit states (superposition and measurement).
"""
from dataclasses import dataclass
import random
VERSION = "6.2.0"

@dataclass
class Qubit:
    state: str = "superposition" # superposition, |0>, |1>

class QuantumPhysicsLab:
    def measure_qubit(self, qubit: Qubit) -> str:
        if qubit.state == "superposition":
            # Quantum wave function collapse
            result = random.choice(["|0>", "|1>"])
            qubit.state = result
            return f"MEASUREMENT: Qubit collapsed to state {result}."
            
        return f"MEASUREMENT: Qubit already in state {qubit.state}."

def self_test() -> bool:
    lab = QuantumPhysicsLab()
    q = Qubit()
    result = lab.measure_qubit(q)
    assert "collapsed" in result
    assert q.state in ["|0>", "|1>"]
    print("atlas_quantum_physics_lab: OK")
    return True

if __name__ == "__main__": self_test()
