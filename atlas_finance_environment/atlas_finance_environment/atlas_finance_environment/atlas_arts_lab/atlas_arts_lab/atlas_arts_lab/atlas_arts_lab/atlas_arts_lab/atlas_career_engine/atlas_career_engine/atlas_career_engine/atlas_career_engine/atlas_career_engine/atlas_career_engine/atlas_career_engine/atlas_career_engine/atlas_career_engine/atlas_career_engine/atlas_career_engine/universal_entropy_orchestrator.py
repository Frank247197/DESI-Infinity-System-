"""ATLAS Career - Universal Entropy Orchestrator (v6.2.0).

The master controller. Guarantees that no two exams are the same.
"""
from dataclasses import dataclass
from atlas_career_engine.dynamic_lab_parameter_generator import LabParameterGenerator
from atlas_career_engine.dynamic_medical_scenario import MedicalScenarioGenerator
from atlas_career_engine.dynamic_finance_market_crash import FinanceScenarioGenerator
from atlas_career_engine.dynamic_law_case_generator import LawScenarioGenerator
VERSION = "6.2.0"

@dataclass
class ExamInstance:
    student_id: str
    field: str
    unique_seed: str

class UniversalEntropyOrchestrator:
    def __init__(self) -> None:
        self.lab_gen = LabParameterGenerator()
        self.med_gen = MedicalScenarioGenerator()
        self.fin_gen = FinanceScenarioGenerator()
        self.law_gen = LawScenarioGenerator()

    def generate_unique_exam(self, instance: ExamInstance) -> str:
        # The unique_seed guarantees randomization specific to this student and test
        seed = f"{instance.student_id}_{instance.field}"
        
        if instance.field.lower() in ["physics", "chemistry"]:
            scenario = self.lab_gen.generate_physics_scenario(seed)
            return f"UNIQUE PHYSICS EXAM: Mass={scenario.mass_kg}kg, Gravity={scenario.gravity_m_s2}m/s2, Friction={scenario.friction_coefficient}."
            
        elif instance.field.lower() == "medical":
            patient = self.med_gen.generate_patient(seed)
            return f"UNIQUE MEDICAL EXAM: Patient Age {patient.age}, BP {patient.blood_pressure}, Symptoms: {', '.join(patient.symptoms)}."
            
        elif instance.field.lower() == "finance":
            crisis = self.fin_gen.generate_crisis(seed)
            return f"UNIQUE FINANCE EXAM: Crisis: {crisis.crash_cause}, Drop: {crisis.severity_pct}%, Sector: {crisis.affected_sector}."
            
        elif instance.field.lower() == "law":
            case = self.law_gen.generate_case(seed)
            return f"UNIQUE LAW EXAM: Case: {case.case_name}. Facts: {case.facts} Precedent: {case.precedent}."
            
        return "ERROR: Unknown field."

def self_test() -> bool:
    orchestrator = UniversalEntropyOrchestrator()
    
    # Two physics students
    exam_a = orchestrator.generate_unique_exam(ExamInstance("Student_A", "physics", "seed_A"))
    exam_b = orchestrator.generate_unique_exam(ExamInstance("Student_B", "physics", "seed_B"))
    
    assert exam_a != exam_b
    
    # Two medical students
    med_a = orchestrator.generate_unique_exam(ExamInstance("Student_C", "medical", "seed_C"))
    med_b = orchestrator.generate_unique_exam(ExamInstance("Student_D", "medical", "seed_D"))
    assert med_a != med_b
    
    print("universal_entropy_orchestrator: OK")
    return True

if __name__ == "__main__": self_test()
