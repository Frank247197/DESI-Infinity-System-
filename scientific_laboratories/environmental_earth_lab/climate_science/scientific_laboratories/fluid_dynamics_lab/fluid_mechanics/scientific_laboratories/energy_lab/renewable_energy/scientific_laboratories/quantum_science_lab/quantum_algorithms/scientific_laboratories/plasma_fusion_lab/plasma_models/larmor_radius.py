"""ATLAS Plasma/Fusion Lab - Larmor Radius (v6.2.0)."""
VERSION = "6.2.0"

class PlasmaPhysics:
    @staticmethod
    def calculate_larmor_radius(mass_kg: float, velocity_perp: float, charge_c: float, magnetic_field_t: float) -> float:
        # r_L = (m * v_perp) / (|q| * B)
        if charge_c == 0 or magnetic_field_t <= 0:
            raise ValueError("Charge cannot be zero, B-field must be positive.")
        return round((mass_kg * velocity_perp) / (abs(charge_c) * magnetic_field_t), 6)

def self_test() -> bool:
    # Electron in 1 Tesla field
    r = PlasmaPhysics.calculate_larmor_radius(9.11e-31, 1e6, -1.6e-19, 1.0)
    assert r == 5.7e-06
    print("larmor_radius: OK")
    return True

if __name__ == "__main__": self_test()
