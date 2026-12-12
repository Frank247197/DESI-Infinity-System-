"""ATLAS Nanotech Lab - Nanoparticle Dynamics (v6.2.0)."""
VERSION = "6.2.0"

class Nanoparticle:
    @staticmethod
    def calculate_diffusion_coefficient(temperature_k: float, viscosity_pa_s: float, radius_m: float) -> float:
        # Stokes-Einstein equation: D = (k_B * T) / (6 * pi * eta * r)
        k_b = 1.380649e-23
        import math
        if viscosity_pa_s <= 0 or radius_m <= 0:
            raise ValueError("Viscosity and radius must be positive.")
        return (k_b * temperature_k) / (6 * math.pi * viscosity_pa_s * radius_m)

def self_test() -> bool:
    d = Nanoparticle.calculate_diffusion_coefficient(298.0, 0.001, 1e-9)
    assert d > 0
    print("nanoparticle_dynamics: OK")
    return True

if __name__ == "__main__": self_test()
