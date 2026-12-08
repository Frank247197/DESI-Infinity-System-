"""DESI Infinity System - Gynaecological Oncology Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class OvarianCancerStaging:
    figo_stage: int # 1 to 4

    def surgical_management(self) -> str:
        if self.figo_stage == 1:
            return "SURGERY: Comprehensive staging (hysterectomy, BSO, omentectomy)."
        elif self.figo_stage in (2, 3):
            return "SURGERY: Cytoreductive surgery (debulking) followed by chemo."
        return "BIOPSY/NEOADJUVANT: Stage 4 often gets neoadjuvant chemo first."

def self_test() -> bool:
    assert "staging" in OvarianCancerStaging(1).surgical_management()
    assert "Cytoreductive" in OvarianCancerStaging(3).surgical_management()
    print("gynaecological_oncology_research: OK")
    return True

if __name__ == "__main__": self_test()
