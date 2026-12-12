"""ATLAS Environmental Lab - Carbon Footprint Calculator (v6.2.0)."""
VERSION = "6.2.0"

class CarbonFootprint:
    @staticmethod
    def calculate_transport_emissions(distance_km: float, mode: str) -> float:
        # kg CO2 per km
        factors = {"car": 0.2, "bus": 0.08, "train": 0.04, "plane": 0.25}
        factor = factors.get(mode.lower(), 0.0)
        return round(distance_km * factor, 2)

def self_test() -> bool:
    assert CarbonFootprint.calculate_transport_emissions(100.0, "car") == 20.0
    assert CarbonFootprint.calculate_transport_emissions(100.0, "train") == 4.0
    print("carbon_footprint_calculator: OK")
    return True

if __name__ == "__main__": self_test()
