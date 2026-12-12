"""ATLAS Energy Lab - Solar Panel Efficiency (v6.2.0)."""
VERSION = "6.2.0"

class SolarPanel:
    @staticmethod
    def calculate_power_output(area_m2: float, irradiance_w_m2: float, efficiency_pct: float) -> float:
        # P = Area * Irradiance * Efficiency
        if not (0 <= efficiency_pct <= 100): raise ValueError("Efficiency must be 0-100%.")
        return round(area_m2 * irradiance_w_m2 * (efficiency_pct / 100.0), 2)

def self_test() -> bool:
    # 2m^2, 1000 W/m^2, 20% eff -> 400W
    assert SolarPanel.calculate_power_output(2.0, 1000.0, 20.0) == 400.0
    print("solar_panel_efficiency: OK")
    return True

if __name__ == "__main__": self_test()
