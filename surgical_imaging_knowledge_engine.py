"""DESI Infinity System - Surgical Imaging Knowledge Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class SurgicalMapping:
    procedure: str
    required_modality: str
    min_slice_thickness_mm: float # E.g., 1.0mm for neurosurgery, 5.0mm for general

class SurgicalImagingEngine:
    def __init__(self) -> None:
        self._mappings: Dict[str, SurgicalMapping] = {}

    def add_mapping(self, mapping: SurgicalMapping) -> None:
        self._mappings[mapping.procedure.lower()] = mapping

    def validate_scan_quality(self, procedure: str, actual_slice_thickness_mm: float) -> bool:
        """Ensures the radiologist scanned the patient with high enough resolution for the surgery."""
        proc = procedure.lower()
        if proc not in self._mappings:
            raise ValueError(f"No imaging mapping found for procedure: {procedure}")
            
        required = self._mappings[proc].min_slice_thickness_mm
        if actual_slice_thickness_mm > required:
            raise ValueError(f"Scan quality too low! {procedure} requires <= {required}mm slices, got {actual_slice_thickness_mm}mm")
        return True

def self_test() -> bool:
    engine = SurgicalImagingEngine()
    engine.add_mapping(SurgicalMapping("Craniotomy", "MRI", 1.0))
    engine.add_mapping(SurgicalMapping("Appendectomy", "CT", 5.0))
    
    assert engine.validate_scan_quality("Craniotomy", 0.8) is True
    assert engine.validate_scan_quality("Appendectomy", 3.0) is True
    
    try:
        engine.validate_scan_quality("Craniotomy", 2.5) # Too blurry for brain surgery
        raise AssertionError("Expected scan quality error")
    except ValueError:
        pass
    print("surgical_imaging_knowledge_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
