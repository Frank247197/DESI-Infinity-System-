"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Append-only seed and digest log for reproducible multi-backend runs.
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class ReplayLedger:
    entries: List[Dict[str, object]] = field(default_factory=list)

    def record(self, run_id: str, seed: int, digest: str) -> None:
        self.entries.append({"run_id": run_id, "seed": seed, "digest": digest})
