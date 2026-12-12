"""ATLAS Career - Lab Equipment Failure Injector (v6.2.0).

Simulates broken machines or failed sensors during the exam to see 
how the candidate reacts without AI help.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class LabEquipment:
    equipment_id: str
    is_malfunctioning: bool = False

class FailureInjector:
    def inject_failure(self, equipment: LabEquipment) -> str:
        equipment.is_malfunctioning = True
        return f"BRUTAL TEST: {equipment.equipment_id} has just broken down. You must fix it manually or find a workaround."

    def evaluate_candidate_fix(self, equipment: LabEquipment, fixed_by_candidate: bool) -> str:
        if fixed_by_candidate:
            equipment.is_malfunctioning = False
            return "PASSED: Candidate successfully repaired the equipment under pressure."
        return "FAILED: Candidate could not fix the broken equipment. Time penalty applied."

def self_test() -> bool:
    injector = FailureInjector()
    equip = LabEquipment("Spectrophotometer")
    
    assert "BRUTAL TEST" in injector.inject_failure(equip)
    assert "PASSED" in injector.evaluate_candidate_fix(equip, True)
    print("lab_equipment_failure_injector: OK")
    return True

if __name__ == "__main__": self_test()
