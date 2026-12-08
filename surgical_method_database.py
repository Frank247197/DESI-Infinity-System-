"""DESI Infinity System - Surgical Method Database (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict
VERSION = "6.2.0"

@dataclass
class SurgicalMethod:
    method_id: str
    name: str
    is_minimally_invasive: bool

class MethodDatabase:
    def __init__(self) -> None:
        self._methods: Dict[str, SurgicalMethod] = {}

    def add(self, method: SurgicalMethod) -> None:
        self._methods[method.method_id] = method

    def get_mis_methods(self) -> list[SurgicalMethod]:
        return [m for m in self._methods.values() if m.is_minimally_invasive]

def self_test() -> bool:
    db = MethodDatabase()
    db.add(SurgicalMethod("M1", "Open Appendectomy", False))
    db.add(SurgicalMethod("M2", "Lap Appendectomy", True))
    assert len(db.get_mis_methods()) == 1
    print("surgical_method_database: OK")
    return True

if __name__ == "__main__": self_test()
