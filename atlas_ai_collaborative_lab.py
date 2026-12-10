"""DESI Infinity System - ATLAS AI Collaborative Lab (v6.2.0).

Allows students to co-author experiments with the AI. The AI acts as
a senior researcher, checking the student's proposed methodology.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ExperimentStep:
    step_number: int
    action: str

class AICollaborativeLab:
    def evaluate_student_step(self, step: ExperimentStep) -> str:
        action = step.action.lower()
        
        if "mix" in action and "acid" in action and "water" not in action:
            return "AI CO-PILOT WARNING: Never add water to acid. It causes an exothermic explosion. Add acid to water."
            
        if "centrifuge" in action and not "balance" in action:
            return "AI CO-PILOT WARNING: Ensure the centrifuge is balanced to prevent mechanical failure."
            
        return f"AI CO-PILOT: Step {step.step_number} validated. Proceed."

def self_test() -> bool:
    lab = AICollaborativeLab()
    assert "WARNING" in lab.evaluate_student_step(ExperimentStep(1, "Add water to acid"))
    assert "WARNING" in lab.evaluate_student_step(ExperimentStep(2, "Start centrifuge without balance"))
    assert "validated" in lab.evaluate_student_step(ExperimentStep(3, "Measure 10mL of water"))
    print("atlas_ai_collaborative_lab: OK")
    return True

if __name__ == "__main__": self_test()
