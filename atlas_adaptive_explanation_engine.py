"""DESI Infinity System - ATLAS Adaptive Explanation Engine (v6.2.0).

If a user (even a Master's student) doesn't understand, ATLAS uses the
Feynman technique to break the concept down into simpler analogies.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ExplanationRequest:
    concept: str
    user_level: str # "master", "undergrad", "child"
    still_confused: bool

class AdaptiveExplanationEngine:
    def explain(self, req: ExplanationRequest) -> str:
        if req.still_confused:
            # Break it down to the absolute basics
            return f"BREAKDOWN (Level 1 - Simple Analogy): Think of {req.concept} like building blocks. It's just..."
            
        if req.user_level == "master":
            return f"EXPLANATION (Master Level): {req.concept} is defined by the following complex variables..."
        elif req.user_level == "undergrad":
            return f"EXPLANATION (Undergrad Level): {req.concept} works by applying this specific theorem..."
            
        return f"EXPLANATION (Child Level): {req.concept} is like magic, but with rules!"

def self_test() -> bool:
    engine = AdaptiveExplanationEngine()
    
    # Master is confused -> Breaks down
    master = ExplanationRequest("Quantum Entanglement", "master", still_confused=True)
    assert "Simple Analogy" in engine.explain(master)
    
    # Undergrad understands the first time
    undergrad = ExplanationRequest("Newton's Laws", "undergrad", still_confused=False)
    assert "Undergrad Level" in engine.explain(undergrad)
    
    print("atlas_adaptive_explanation_engine: OK")
    return True

if __name__ == "__main__": self_test()
