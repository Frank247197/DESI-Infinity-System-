"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Structured Ishikawa/fishbone root-cause record for laboratory error reviews.
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class FishboneAnalysis:
    incident_id: str
    categories: Dict[str, List[str]] = field(default_factory=lambda: {
        "PreAnalytical": [],
        "Analytical": [],
        "PostAnalytical": [],
        "Equipment": [],
        "Personnel": [],
    })

    def add_factor(self, category: str, note: str) -> None:
        if category not in self.categories:
            self.categories[category] = []
        self.categories[category].append(note)

    def to_dict(self) -> Dict[str, object]:
        return {
            "incident_id": self.incident_id,
            "categories": self.categories,
            "bridge_id": "ATLAS_MED_LAB_V6_2_0",
        }
