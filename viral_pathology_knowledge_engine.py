"""DESI Infinity System - Viral Pathology Knowledge Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class PathologyFeature:
    feature_id: str
    virus_id: str
    tissue: str
    cellular_observation: str # e.g., syncytia, inclusion bodies
    severity: str # mild, moderate, severe

    def __post_init__(self) -> None:
        if not self.feature_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.severity not in ("mild", "moderate", "severe"):
            raise ValueError("Invalid severity")

class PathologyEngine:
    def __init__(self) -> None:
        self._features: Dict[str, PathologyFeature] = {}

    def add(self, feature: PathologyFeature) -> None:
        if feature.feature_id in self._features:
            raise ValueError(f"duplicate feature_id: {feature.feature_id}")
        self._features[feature.feature_id] = feature

    def by_tissue(self, virus_id: str, tissue: str) -> List[PathologyFeature]:
        return [f for f in self._features.values() if f.virus_id == virus_id and f.tissue == tissue]

    def severe_pathology(self, virus_id: str) -> List[PathologyFeature]:
        return [f for f in self._features.values() if f.virus_id == virus_id and f.severity == "severe"]

def self_test() -> bool:
    engine = PathologyEngine()
    engine.add(PathologyFeature("P1", "VS_sars2", "lung", "Diffuse alveolar damage", "severe"))
    engine.add(PathologyFeature("P2", "VS_sars2", "lung", "Microthrombi", "severe"))
    engine.add(PathologyFeature("P3", "VS_hsv1", "brain", "Cowdry A inclusions", "moderate"))
    
    assert len(engine.by_tissue("VS_sars2", "lung")) == 2
    assert len(engine.severe_pathology("VS_sars2")) == 2
    assert len(engine.by_tissue("VS_hsv1", "brain")) == 1
    print("viral_pathology_knowledge_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
