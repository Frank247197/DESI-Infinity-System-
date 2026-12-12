"""ATLAS Quantum Lab - Grover's Search (v6.2.0)."""
import math
VERSION = "6.2.0"

class GroverSearch:
    @staticmethod
    def calculate_optimal_iterations(search_space_size: int) -> int:
        # Grover's requires ~ (pi/4) * sqrt(N) iterations
        if search_space_size <= 0: raise ValueError("Size must be > 0.")
        return round((math.pi / 4) * math.sqrt(search_space_size))

def self_test() -> bool:
    # For 100 items, optimal is ~8 iterations
    assert GroverSearch.calculate_optimal_iterations(100) == 8
    print("grover_search: OK")
    return True

if __name__ == "__main__": self_test()
