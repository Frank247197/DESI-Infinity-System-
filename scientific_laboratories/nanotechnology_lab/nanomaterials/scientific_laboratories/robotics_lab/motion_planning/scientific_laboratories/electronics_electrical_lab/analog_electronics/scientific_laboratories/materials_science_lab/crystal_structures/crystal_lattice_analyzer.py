"""ATLAS Materials Lab - Crystal Lattice Analyzer (v6.2.0)."""
import math
VERSION = "6.2.0"

class CrystalLattice:
    @staticmethod
    def calculate_d_spacing_cubic(miller_h: int, miller_k: int, miller_l: int, lattice_constant_a: float) -> float:
        # d = a / sqrt(h^2 + k^2 + l^2)
        if lattice_constant_a <= 0: raise ValueError("Lattice constant must be > 0.")
        denominator = math.sqrt(miller_h**2 + miller_k**2 + miller_l**2)
        if denominator == 0: raise ValueError("Miller indices cannot be all zero.")
        return round(lattice_constant_a / denominator, 4)

def self_test() -> bool:
    # a = 4.0, Miller indices (1,1,1) -> d = 4 / sqrt(3) = 2.3094
    assert CrystalLattice.calculate_d_spacing_cubic(1, 1, 1, 4.0) == 2.3094
    print("crystal_lattice_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
