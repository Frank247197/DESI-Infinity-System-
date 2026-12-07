"""DESI Infinity System - Radiology Knowledge Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ImagingModality:
    modality_id: str
    name: str
    uses_ionizing_radiation: bool
    soft_tissue_resolution: str # high, medium, low
    requires_contrast: bool

class RadiologyKnowledgeEngine:
    def __init__(self) -> None:
        self._modalities: Dict[str, ImagingModality] = {}

    def add_modality(self, modality: ImagingModality) -> None:
        if modality.modality_id in self._modalities:
            raise ValueError(f"duplicate modality_id: {modality.modality_id}")
        self._modalities[modality.modality_id] = modality

    def safe_modalities_for_pregnancy(self) -> list[ImagingModality]:
        """Returns modalities that do not use ionizing radiation (safe for fetus)."""
        return [m for m in self._modalities.values() if not m.uses_ionizing_radiation]

    def best_for_soft_tissue(self) -> list[ImagingModality]:
        return [m for m in self._modalities.values() if m.soft_tissue_resolution == "high"]

def self_test() -> bool:
    engine = RadiologyKnowledgeEngine()
    engine.add_modality(ImagingModality("CT", "Computed Tomography", True, "medium", True))
    engine.add_modality(ImagingModality("MRI", "Magnetic Resonance Imaging", False, "high", False))
    engine.add_modality(ImagingModality("US", "Ultrasound", False, "medium", False))
    
    assert len(engine.safe_modalities_for_pregnancy()) == 2
    assert engine.best_for_soft_tissue()[0].name == "Magnetic Resonance Imaging"
    print("radiology_knowledge_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
