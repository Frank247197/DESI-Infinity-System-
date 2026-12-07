"""DESI Infinity System - Viral Protein Function Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

FUNCTIONAL_CLASSES = ("polymerase", "protease", "structural", "immune_evasion", "entry", "unknown")

@dataclass
class ProteinFunction:
    protein_id: str
    function_class: str
    target_molecule: str = ""

    def __post_init__(self) -> None:
        if not self.protein_id:
            raise ValueError("protein_id required")
        if self.function_class not in FUNCTIONAL_CLASSES:
            raise ValueError(f"Invalid function class: {self.function_class}")

class FunctionAnalyzer:
    def __init__(self) -> None:
        self._functions: Dict[str, ProteinFunction] = {}

    def add(self, func: ProteinFunction) -> None:
        self._functions[func.protein_id] = func

    def get_class(self, protein_id: str) -> str:
        return self._functions[protein_id].function_class if protein_id in self._functions else "unknown"

    def by_class(self, func_class: str) -> List[str]:
        if func_class not in FUNCTIONAL_CLASSES:
            raise ValueError("Invalid class")
        return [pid for pid, f in self._functions.items() if f.function_class == func_class]

def self_test() -> bool:
    analyzer = FunctionAnalyzer()
    analyzer.add(ProteinFunction("P1", "polymerase", "RNA"))
    analyzer.add(ProteinFunction("P2", "protease", "viral_polyprotein"))
    analyzer.add(ProteinFunction("P3", "structural", "host_receptor"))
    
    assert analyzer.get_class("P1") == "polymerase"
    assert len(analyzer.by_class("structural")) == 1
    assert analyzer.by_class("structural")[0] == "P3"
    print("viral_protein_function_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
