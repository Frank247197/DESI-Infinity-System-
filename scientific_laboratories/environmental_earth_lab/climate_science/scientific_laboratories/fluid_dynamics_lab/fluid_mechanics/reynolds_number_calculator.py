"""ATLAS Fluid Dynamics Lab - Reynolds Number Calculator (v6.2.0)."""
VERSION = "6.2.0"

class ReynoldsCalculator:
    @staticmethod
    def calculate(density: float, velocity: float, length: float, viscosity: float) -> float:
        # Re = (rho * v * L) / mu
        if viscosity <= 0: raise ValueError("Viscosity must be > 0.")
        return round((density * velocity * length) / viscosity, 2)

    @staticmethod
    def classify_flow(re: float) -> str:
        if re < 2300: return "Laminar"
        if re > 4000: return "Turbulent"
        return "Transitional"

def self_test() -> bool:
    re = ReynoldsCalculator.calculate(1000, 2.0, 1.0, 0.001)
    assert re == 2000000.0
    assert ReynoldsCalculator.classify_flow(re) == "Turbulent"
    print("reynolds_number_calculator: OK")
    return True

if __name__ == "__main__": self_test()
