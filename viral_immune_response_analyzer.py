"""DESI Infinity System - Viral Immune Response Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

RESPONSE_TYPES = ("innate", "adaptive_humoral", "adaptive_cellular", "mixed")

@dataclass
class ImmuneResponseProfile:
    profile_id: str
    virus_id: str
    response_type: str
    key_cytokines: List[str] = field(default_factory=list)
    peak_days: float = 0.0
    severity_correlation: str = "unknown" # e.g., high, low, inverse

    def __post_init__(self) -> None:
        if not self.profile_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.response_type not in RESPONSE_TYPES:
            raise ValueError(f"Invalid response_type: {self.response_type}")
        if self.peak_days < 0:
            raise ValueError("peak_days cannot be negative")

class ImmuneResponseAnalyzer:
    def __init__(self) -> None:
        self._profiles: Dict[str, ImmuneResponseProfile] = {}

    def add(self, profile: ImmuneResponseProfile) -> None:
        if profile.profile_id in self._profiles:
            raise ValueError(f"duplicate profile_id: {profile.profile_id}")
        self._profiles[profile.profile_id] = profile

    def by_type(self, response_type: str) -> List[ImmuneResponseProfile]:
        if response_type not in RESPONSE_TYPES:
            raise ValueError(f"Invalid type: {response_type}")
        return [p for p in self._profiles.values() if p.response_type == response_type]

    def cytokine_storm_profiles(self) -> List[ImmuneResponseProfile]:
        # Heuristic: profiles with IL-6/TNF and high severity correlation
        return [p for p in self._profiles.values() 
                if "IL-6" in p.key_cytokines and p.severity_correlation == "high"]

def self_test() -> bool:
    analyzer = ImmuneResponseAnalyzer()
    analyzer.add(ImmuneResponseProfile("IR1", "VS_sars2", "innate", ["IL-6", "TNF-alpha"], 7.0, "high"))
    analyzer.add(ImmuneResponseProfile("IR2", "VS_sars2", "adaptive_humoral", ["IgG"], 14.0, "low"))
    
    assert len(analyzer.by_type("innate")) == 1
    assert len(analyzer.cytokine_storm_profiles()) == 1
    assert analyzer.cytokine_storm_profiles()[0].profile_id == "IR1"
    print("viral_immune_response_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
