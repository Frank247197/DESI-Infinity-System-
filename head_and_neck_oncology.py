"""DESI Infinity System - Head and Neck Oncology (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class NeckDissection:
    has_nodal_disease: bool
    is_radical_indicated: bool

    def choose_dissection(self) -> str:
        if self.is_radical_indicated:
            return "SURGERY: Radical Neck Dissection (removes SCM, IJV, CN XI)."
        if self.has_nodal_disease:
            return "SURGERY: Modified Radical Neck Dissection (preserves nerve/vessels)."
        return "SURGERY: Selective Neck Dissection (for staging)."

def self_test() -> bool:
    assert "Radical" in NeckDissection(True, True).choose_dissection()
    assert "Selective" in NeckDissection(False, False).choose_dissection()
    print("head_and_neck_oncology: OK")
    return True

if __name__ == "__main__": self_test()
