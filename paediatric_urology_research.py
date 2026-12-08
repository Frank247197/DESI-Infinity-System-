"""DESI Infinity System - Paediatric Urology Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class VURGrade:
    grade: int # 1 to 5 (Vesicoureteral reflux)

    def management(self) -> str:
        if self.grade <= 2:
            return "CONSERVATIVE: Prophylactic antibiotics (often resolves)."
        elif self.grade == 3:
            return "MEDICAL: Antibiotics, consider endoscopic injection (Deflux)."
        return "SURGICAL: Ureteral reimplantation indicated."

def self_test() -> bool:
    assert "CONSERVATIVE" in VURGrade(2).management()
    assert "SURGICAL" in VURGrade(4).management()
    print("paediatric_urology_research: OK")
    return True

if __name__ == "__main__": self_test()
