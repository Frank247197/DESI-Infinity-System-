"""DESI Infinity System - General Surgery Case Library (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict, List

VERSION = "6.2.0"

@dataclass
class SurgicalCase:
    case_id: str
    diagnosis: str
    procedure_performed: str

class CaseLibrary:
    def __init__(self) -> None:
        self._cases: Dict[str, SurgicalCase] = {}

    def add_case(self, case: SurgicalCase) -> None:
        if case.case_id in self._cases:
            raise ValueError("Duplicate case_id")
        self._cases[case.case_id] = case

    def get_cases_by_procedure(self, procedure: str) -> List[SurgicalCase]:
        return [c for c in self._cases.values() if procedure.lower() in c.procedure_performed.lower()]

def self_test() -> bool:
    lib = CaseLibrary()
    lib.add_case(SurgicalCase("C1", "Cholecystitis", "Lap Cholecystectomy"))
    lib.add_case(SurgicalCase("C2", "Appendicitis", "Lap Appendectomy"))
    assert len(lib.get_cases_by_procedure("Lap")) == 2
    print("general_surgery_case_library: OK")
    return True

if __name__ == "__main__": self_test()
