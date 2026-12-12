"""ATLAS Cosmology Lab - Hubble Law Calculator (v6.2.0)."""
VERSION = "6.2.0"

class HubbleLaw:
    @staticmethod
    def calculate_recession_velocity(distance_mpc: float) -> float:
        # v = H0 * d (H0 approx 70 km/s/Mpc)
        H0 = 70.0
        if distance_mpc < 0: raise ValueError("Distance cannot be negative.")
        return round(H0 * distance_mpc, 2)

def self_test() -> bool:
    assert HubbleLaw.calculate_recession_velocity(100.0) == 7000.0
    print("hubble_law_calculator: OK")
    return True

if __name__ == "__main__": self_test()
