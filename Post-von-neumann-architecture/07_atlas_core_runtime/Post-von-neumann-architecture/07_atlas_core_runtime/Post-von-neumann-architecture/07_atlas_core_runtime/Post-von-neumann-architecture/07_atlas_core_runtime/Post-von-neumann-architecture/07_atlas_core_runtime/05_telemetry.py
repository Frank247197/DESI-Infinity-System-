"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS.

Collects throughput, queue depth, and error counters for ATLAS runs.
"""

from dataclasses import dataclass, field
from typing import Dict


@dataclass
class AtlasTelemetry:
    counters: Dict[str, float] = field(default_factory=dict)

    def add(self, metric: str, delta: float) -> float:
        self.counters[metric] = round(self.counters.get(metric, 0.0) + delta, 4)
        return self.counters[metric]
