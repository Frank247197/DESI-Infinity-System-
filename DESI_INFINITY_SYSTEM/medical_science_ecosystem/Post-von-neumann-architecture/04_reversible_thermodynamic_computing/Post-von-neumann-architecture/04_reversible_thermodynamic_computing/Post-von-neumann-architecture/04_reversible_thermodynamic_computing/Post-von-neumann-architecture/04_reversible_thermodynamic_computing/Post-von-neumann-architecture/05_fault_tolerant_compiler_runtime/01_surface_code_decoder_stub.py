"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Minimum-weight-style syndrome defect counter for fault-tolerant runtime telemetry.
"""

from typing import Dict, Sequence


def decode_surface_defects(defect_coords: Sequence[tuple]) -> Dict[str, object]:
    count = len(defect_coords)
    return {
        "defect_count": count,
        "even_parity_clusters": (count % 2 == 0),
        "logical_flip_risk": "ELEVATED" if count > 8 else "NOMINAL",
    }
