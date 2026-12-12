"""ATLAS Physics Lab - Equation Solver (v6.2.0).

Solves specific linear and kinematic equations.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

class KinematicSolver:
    @staticmethod
    def final_velocity(initial_v: float, acceleration: float, time: float) -> float:
        # v = u + at
        return round(initial_v + (acceleration * time), 4)

    @staticmethod
    def displacement(initial_v: float, time: float, acceleration: float) -> float:
        # s = ut + 0.5 * a * t^2
        return round((initial_v * time) + (0.5 * acceleration * (time ** 2)), 4)

def self_test() -> bool:
    solver = KinematicSolver()
    
    # A car accelerates from 0 to 60m/s over 10 seconds at 6m/s^2
    assert solver.final_velocity(0.0, 6.0, 10.0) == 60.0
    
    # Displacement over that time
    assert solver.displacement(0.0, 10.0, 6.0) == 300.0
    
    print("equation_solver: OK")
    return True

if __name__ == "__main__": self_test()
