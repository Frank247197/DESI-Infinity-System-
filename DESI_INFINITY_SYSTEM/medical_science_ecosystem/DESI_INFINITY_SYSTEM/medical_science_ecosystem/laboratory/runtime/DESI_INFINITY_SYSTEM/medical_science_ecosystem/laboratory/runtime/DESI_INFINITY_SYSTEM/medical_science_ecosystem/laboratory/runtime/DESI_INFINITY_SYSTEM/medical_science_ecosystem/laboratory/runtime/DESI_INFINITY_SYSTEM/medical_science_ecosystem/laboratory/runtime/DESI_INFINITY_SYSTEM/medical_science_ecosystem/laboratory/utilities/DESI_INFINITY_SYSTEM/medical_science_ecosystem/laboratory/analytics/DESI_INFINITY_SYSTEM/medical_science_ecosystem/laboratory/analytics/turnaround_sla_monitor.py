"""DESI∞ INFINITY SYSTEM V6.2.0 — Lab turnaround-time (TAT) simulator."""

from typing import Dict


def evaluate_tat(elapsed_min: float, target_min: float) -> Dict[str, object]:
    return {
        "elapsed_min": elapsed_min,
        "target_min": target_min,
        "within_sla": elapsed_min <= target_min,
        "variance_min": round(elapsed_min - target_min, 2),
    }
