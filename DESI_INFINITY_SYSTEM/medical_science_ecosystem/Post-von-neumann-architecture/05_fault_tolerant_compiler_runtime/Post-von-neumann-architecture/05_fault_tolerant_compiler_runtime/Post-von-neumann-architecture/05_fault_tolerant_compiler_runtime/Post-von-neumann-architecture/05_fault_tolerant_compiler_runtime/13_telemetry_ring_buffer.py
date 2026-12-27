"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Bounded ring buffer for high-frequency hardware counter samples.
"""

from collections import deque
from typing import Deque, List


class TelemetryRingBuffer:
    def __init__(self, capacity: int = 256) -> None:
        self._buf: Deque[float] = deque(maxlen=max(1, capacity))

    def push(self, sample: float) -> None:
        self._buf.append(float(sample))

    def snapshot(self) -> List[float]:
        return list(self._buf)
