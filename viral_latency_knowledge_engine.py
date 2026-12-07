"""DESI Infinity System - Viral Latency Knowledge Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class LatencyProfile:
    profile_id: str
    virus_id: str
    latent_genes: List[str] = field(default_factory=list)
    host_cell_type: str = ""
    maintenance_mechanism: str = ""
    known_triggers: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.profile_id or not self.virus_id:
            raise ValueError("IDs required")

class LatencyKnowledgeEngine:
    def __init__(self) -> None:
        self._profiles: Dict[str, LatencyProfile] = {}

    def add(self, profile: LatencyProfile) -> None:
        if profile.profile_id in self._profiles:
            raise ValueError(f"duplicate profile_id: {profile.profile_id}")
        self._profiles[profile.profile_id] = profile

    def by_virus(self, virus_id: str) -> List[LatencyProfile]:
        return [p for p in self._profiles.values() if p.virus_id == virus_id]

    def with_trigger(self, trigger: str) -> List[LatencyProfile]:
        return [p for p in self._profiles.values() if trigger in p.known_triggers]

    def by_latent_gene(self, gene: str) -> List[LatencyProfile]:
        return [p for p in self._profiles.values() if gene in p.latent_genes]

def self_test() -> bool:
    engine = LatencyKnowledgeEngine()
    engine.add(LatencyProfile("LP1", "VS_hsv1", ["LAT"], "neuron", "epigenetic_silencing", ["stress", "UV_light"]))
    engine.add(LatencyProfile("LP2", "VS_hiv1", ["Tat", "Nef"], "CD4_T_cell", "provirus", ["immune_activation"]))
    
    assert len(engine.by_virus("VS_hsv1")) == 1
    assert len(engine.with_trigger("stress")) == 1
    assert engine.by_latent_gene("Tat")[0].profile_id == "LP2"
    print("viral_latency_knowledge_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
