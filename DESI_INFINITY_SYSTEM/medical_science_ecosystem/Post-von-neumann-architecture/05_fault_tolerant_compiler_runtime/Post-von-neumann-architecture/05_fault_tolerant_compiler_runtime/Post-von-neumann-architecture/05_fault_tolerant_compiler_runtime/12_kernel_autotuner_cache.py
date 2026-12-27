"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

In-memory tile-configuration cache for recurring compute kernels.
"""

from dataclasses import dataclass, field
from typing import Dict, Optional, Tuple


@dataclass
class KernelCache:
    entries: Dict[str, Tuple[int, int]] = field(default_factory=dict)

    def put(self, kernel_key: str, tile: Tuple[int, int]) -> None:
        self.entries[kernel_key] = tile

    def get(self, kernel_key: str) -> Optional[Tuple[int, int]]:
        return self.entries.get(kernel_key)
