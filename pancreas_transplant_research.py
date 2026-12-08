"""DESI Infinity System - Pancreas Transplant Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class PancreasCandidate:
    has_type_1_diabetes: bool
    has_end_stage_renal_disease: bool
    has_uncontrolled_coronary_artery_disease: bool

    def indication(self) -> str:
        if self.has_uncontrolled_coronary_artery_disease:
            return "CONTRAINDICATED: Severe CAD increases surgical mortality."
        if self.has_type_1_diabetes and self.has_end_stage_renal_disease:
            return "ELIGIBLE: Simultaneous Pancreas-Kidney (SPK) transplant indicated."
        return "NOT INDICATED: Does not meet SPK criteria."

def self_test() -> bool:
    assert "ELIGIBLE" in PancreasCandidate(True, True, False).indication()
    assert "CONTRAINDICATED" in PancreasCandidate(True, True, True).indication()
    print("pancreas_transplant_research: OK")
    return True

if __name__ == "__main__": self_test()
