"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Generates deterministic time-series descriptors for simulated hemodynamic/lab plots.
"""

from typing import Dict, List


def build_waveform_series(
    label: str,
    samples: int,
    baseline: float,
    dip_amplitude: float = 0.0,
) -> Dict[str, object]:
    count = max(1, samples)
    points: List[float] = []
    for idx in range(count):
        progress = idx / max(1, count - 1)
        # Smooth dip peaking mid-window for educational review
        envelope = 4.0 * progress * (1.0 - progress)
        value = baseline - (dip_amplitude * envelope)
        points.append(round(value, 3))

    return {
        "system": "DESI∞ INFINITY SYSTEM V6.2.0",
        "provider": "ATLAS Medical Intelligence",
        "label": label,
        "points": points,
    }
