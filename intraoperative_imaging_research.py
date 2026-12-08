"""DESI Infinity System - Intraoperative Imaging Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class IntraopScan:
    modality: str # MRI, CT, Fluorescence
    reveals_residual_tumor: bool

    def surgical_decision(self) -> str:
        if self.reveals_residual_tumor:
            return "RESECT MORE: Residual disease detected. Update navigation."
        return "PROCEED: Complete resection confirmed."

def self_test() -> bool:
    assert "RESECT MORE" in IntraopScan("MRI", True).surgical_decision()
    assert "PROCEED" in IntraopScan("Fluorescence", False).surgical_decision()
    print("intraoperative_imaging_research: OK")
    return True

if __name__ == "__main__": self_test()
