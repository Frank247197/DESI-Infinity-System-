"""ATLAS Career - Dynamic Medical Scenario (v6.2.0).

Generates a unique virtual patient for every medical student.
"""
from dataclasses import dataclass
import random
VERSION = "6.2.0"

@dataclass
class DynamicPatient:
    age: int
    blood_pressure: str
    symptoms: list[str]
    hidden_disease: str

class MedicalScenarioGenerator:
    def generate_patient(self, seed: str) -> DynamicPatient:
        random.seed(seed)
        
        diseases = {
            "Appendicitis": ["RLQ pain", "fever", "nausea"],
            "Myocardial Infarction": ["chest pain", "left arm pain", "sweating"],
            "Pulmonary Embolism": ["shortness of breath", "sharp chest pain", "cough"]
        }
        
        disease = random.choice(list(diseases.keys()))
        base_symptoms = diseases[disease]
        
        # Randomly add a distractor symptom
        distractor = random.choice(["headache", "rash", "joint pain", "fatigue"])
        symptoms = base_symptoms + [distractor]
        random.shuffle(symptoms) # Shuffle so the order is different for everyone
        
        return DynamicPatient(
            age=random.randint(18, 85),
            blood_pressure=f"{random.randint(90, 160)}/{random.randint(60, 100)}",
            symptoms=symptoms,
            hidden_disease=disease
        )

def self_test() -> bool:
    gen = MedicalScenarioGenerator()
    patient_1 = gen.generate_patient("MedStudent_01")
    patient_2 = gen.generate_patient("MedStudent_02")
    
    # The symptoms or age should be different
    assert patient_1.age != patient_2.age or patient_1.symptoms != patient_2.symptoms
    print("dynamic_medical_scenario: OK")
    return True

if __name__ == "__main__": self_test()
