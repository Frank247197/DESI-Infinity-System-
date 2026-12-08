"""DESI Infinity System - Ultrasound Guided Surgery (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class UltrasoundProbe:
    depth_mm: float
    target_visibility: str # clear, obscured

    def evaluate(self) -> str:
        if self.target_visibility.lower() == "obscured":
            return "WARNING: Target obscured. Consider contrast or alternative imaging."
        if self.depth_mm > 100.0:
            return "WARNING: Deep target. High frequency probe may not penetrate."
        return "CLEAR: Proceed with needle guidance."

def self_test() -> bool:
    assert "WARNING" in UltrasoundProbe(50, "obscured").evaluate()
    assert "CLEAR" in UltrasoundProbe(40, "clear").evaluate()
    print("ultrasound_guided_surgery: OK")
    return True

if __name__ == "__main__": self_test()
