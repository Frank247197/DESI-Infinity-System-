"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Adjusts batch sizes dynamically based on memory headroom.
"""


def compute_batch_size(base_batch: int, free_ratio: float) -> int:
    clamped = max(0.1, min(1.5, free_ratio))
    return max(1, int(round(base_batch * clamped)))
