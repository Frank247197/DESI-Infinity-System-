"""ATLAS Physics Lab - Circuit Solver (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

class CircuitSolver:
    def solve_series_resistance(self, resistors: list[float]) -> float:
        if not resistors: raise ValueError("No resistors provided.")
        return round(sum(resistors), 4)

    def solve_parallel_resistance(self, resistors: list[float]) -> float:
        if not resistors: raise ValueError("No resistors provided.")
        if 0 in resistors: return 0.0
        inv_sum = sum(1/r for r in resistors)
        return round(1/inv_sum, 4)

def self_test() -> bool:
    solver = CircuitSolver()
    assert solver.solve_series_resistance([10.0, 20.0, 30.0]) == 60.0
    assert solver.solve_parallel_resistance([10.0, 10.0]) == 5.0
    print("circuit_solver: OK")
    return True

if __name__ == "__main__": self_test()
