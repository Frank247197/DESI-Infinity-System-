"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Tracks thermal-noise budget allocation for non-deterministic ATLAS workers.
"""

from dataclasses import dataclass


@dataclass
class EntropyBuffer:
    capacity_bits: int = 4096
    available_bits: int = 4096

    def consume(self, requested: int) -> int:
        granted = min(max(0, requested), self.available_bits)
        self.available_bits -= granted
        return granted

    def replenish(self, added: int) -> int:
        self.available_bits = min(self.capacity_bits, self.available_bits + max(0, added))
        return self.available_bits
