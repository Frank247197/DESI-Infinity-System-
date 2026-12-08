"""DESI Infinity System - Paediatric Surgery Knowledge (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class PaediatricPatient:
    weight_kg: float
    
    def calculate_blood_volume(self) -> float:
        """Pediatric blood volume is approx 80 mL/kg."""
        if self.weight_kg <= 0: raise ValueError("Weight must be > 0")
        return self.weight_kg * 80.0

    def max_allowable_blood_loss(self) -> float:
        """Usually 15% of total blood volume for neonates/infants."""
        return round(self.calculate_blood_volume() * 0.15, 2)

def self_test() -> bool:
    patient = PaediatricPatient(10.0) # 10 kg child
    assert patient.calculate_blood_volume() == 800.0
    assert patient.max_allowable_blood_loss() == 120.0
    print("paediatric_surgery_knowledge: OK")
    return True

if __name__ == "__main__": self_test()
