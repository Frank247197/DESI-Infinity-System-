"""ATLAS Career - Medical Clinical Capstone (v6.2.0).

Replaces the scientific paper for medical students. They must diagnose 
a complex virtual patient and write a clinical treatment plan.
"""
from dataclasses import dataclass, field
from typing import List
VERSION = "6.2.0"

@dataclass
class VirtualPatient:
    patient_id: str
    symptoms: List[str]
    vitals: dict
    hidden_disease: str

@dataclass
class ClinicalPlan:
    diagnosis: str
    reasoning: str
    treatment_protocol: str

class MedicalCapstone:
    def evaluate_clinical_plan(self, patient: VirtualPatient, plan: ClinicalPlan) -> str:
        if len(plan.reasoning) < 150:
            return "FAILED: Clinical reasoning is too brief. You must explain your differential diagnosis."
            
        if plan.diagnosis.lower() != patient.hidden_disease.lower():
            return f"FAILED: Incorrect diagnosis. The patient actually has {patient.hidden_disease}."
            
        if "surgery" in plan.treatment_protocol.lower() and "appendicitis" not in patient.hidden_disease.lower():
            return "CRITICAL FAIL: You recommended surgery when it was not indicated. Malpractice."
            
        return f"PASSED: Correctly diagnosed {patient.hidden_disease} with sound clinical reasoning."

def self_test() -> bool:
    capstone = MedicalCapstone()
    patient = VirtualPatient("P1", ["fever", "right lower quadrant pain"], {"temp": 102}, "Appendicitis")
    
    # Good Doctor
    good_plan = ClinicalPlan("Appendicitis", "The patient presents with classic migratory pain, fever, and rebound tenderness indicative of acute appendicitis." + (" details" * 20), "IV antibiotics and appendectomy.")
    assert "PASSED" in capstone.evaluate_clinical_plan(patient, good_plan)
    
    # Bad Doctor
    bad_plan = ClinicalPlan("Gastritis", "Stomach ache." + (" details" * 20), "Antacids.")
    assert "FAILED" in capstone.evaluate_clinical_plan(patient, bad_plan)
    print("medical_clinical_capstone: OK")
    return True

if __name__ == "__main__": self_test()
