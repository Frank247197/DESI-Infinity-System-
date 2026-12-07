"""DESI Infinity System - Arterial Disease Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ABIResult:
    left_abi: float
    right_abi: float

class ArterialDiseaseResearch:
    def interpret_abi(self, result: ABIResult) -> str:
        """Ankle-Brachial Index (ABI) diagnosis for Peripheral Artery Disease."""
        if not (0.0 <= result.left_abi <= 2.0 and 0.0 <= result.right_abi <= 2.0):
            raise ValueError("ABI values must be between 0.0 and 2.0")
            
        worst_abi = min(result.left_abi, result.right_abi)
        
        if worst_abi > 1.3:
            return "ABNORMAL: Non-compressible vessels (suggests calcification/diabetes)."
        elif worst_abi >= 1.0:
            return "NORMAL: No significant arterial disease."
        elif worst_abi >= 0.9:
            return "BORDERLINE: Mild asymptomatic PAD."
        elif worst_abi >= 0.4:
            return "ABNORMAL: Moderate PAD (claudication likely)."
        else:
            return "CRITICAL: Severe PAD / Critical Limb Ischemia. Risk of amputation."

def self_test() -> bool:
    research = ArterialDiseaseResearch()
    
    normal = ABIResult(1.1, 1.0)
    assert "NORMAL" in research.interpret_abi(normal)
    
    critical = ABIResult(0.3, 0.8)
    assert "CRITICAL" in research.interpret_abi(critical)
    print("arterial_disease_research: OK")
    return True

if __name__ == "__main__":
    self_test()
