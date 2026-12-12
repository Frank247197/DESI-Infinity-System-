"""ATLAS Biotech Lab - Enzyme Kinetics (v6.2.0)."""
VERSION = "6.2.0"

class EnzymeKinetics:
    @staticmethod
    def michaelis_menten(substrate_conc: float, vmax: float, km: float) -> float:
        # v = (Vmax * [S]) / (Km + [S])
        if substrate_conc < 0 or vmax < 0 or km <= 0:
            raise ValueError("Invalid kinetic parameters.")
        return round((vmax * substrate_conc) / (km + substrate_conc), 4)

def self_test() -> bool:
    assert EnzymeKinetics.michaelis_menten(10.0, 100.0, 10.0) == 50.0
    print("enzyme_kinetics: OK")
    return True

if __name__ == "__main__": self_test()
