"""DESI Infinity System - Suture Technique Analyzer (v6.2.0).

Tissue handling is an art. This engine validates if the chosen suture
material and needle are appropriate for the specific tissue being closed.
"""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class SutureMaterial:
    name: str # e.g., Vicryl, Monocryl, Silk
    is_absorbable: bool
    tensile_strength_days: int
    suitable_tissues: List[str]

class SutureAnalyzer:
    def __init__(self) -> None:
        self._materials: Dict[str, SutureMaterial] = {}

    def register_material(self, material: SutureMaterial) -> None:
        self._materials[material.name.lower()] = material

    def validate_suture(self, tissue_type: str, material_name: str) -> bool:
        mat_name = material_name.lower()
        if mat_name not in self._materials:
            raise ValueError("Unknown suture material")
            
        material = self._materials[mat_name]
        if tissue_type.lower() not in material.suitable_tissues:
            raise ValueError(f"Suture {material_name} is NOT recommended for {tissue_type}!")
            
        return True

def self_test() -> bool:
    analyzer = SutureAnalyzer()
    analyzer.register_material(SutureMaterial("Vicryl", True, 30, ["fascia", "bowel"]))
    analyzer.register_material(SutureMaterial("Prolene", False, 9999, ["vascular", "skin"]))
    
    assert analyzer.validate_suture("fascia", "Vicryl") is True
    assert analyzer.validate_suture("vascular", "Prolene") is True
    
    try:
        analyzer.validate_suture("vascular", "Vicryl") # Vicryl dissolves, bad for arteries!
        raise AssertionError("Expected suture mismatch error")
    except ValueError:
        pass
    print("suture_technique_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
