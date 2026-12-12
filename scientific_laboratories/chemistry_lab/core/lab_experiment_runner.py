"""ATLAS Chemistry Lab - Experiment Runner (v6.2.0)."""
from scientific_laboratories.shared_scientific_services.calculator_api_service import CalculatorAPIService
VERSION = "6.2.0"

class ChemistryExperiment:
    def __init__(self) -> None:
        # The Chemistry Lab loads the shared calculator
        self.calculator = CalculatorAPIService()

    def run_gas_experiment(self, moles: float, temp_k: float, volume_l: float) -> str:
        """Runs an experiment and uses the shared calculator to find pressure."""
        response = self.calculator.handle_calculation_request(
            lab_name="chemistry_lab",
            formula_id="CHM_001",
            inputs={"moles": moles, "temperature_k": temp_k, "volume_liters": volume_l}
        )
        
        if response["status"] == "success":
            return f"Experiment Complete. Pressure = {response['result']} Pa"
        return f"Experiment Failed: {response['message']}"

def self_test() -> bool:
    exp = ChemistryExperiment()
    result = exp.run_gas_experiment(moles=1.0, temp_k=273.15, volume_l=22.4)
    assert "Experiment Complete" in result
    print("lab_experiment_runner: OK")
    return True

if __name__ == "__main__": self_test()
