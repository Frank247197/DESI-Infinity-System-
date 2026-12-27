"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Maps organ/compartment perfusion ratios under simulated baseline or crisis states.
"""

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class PerfusionReading:
    compartment: str
    flow_ratio: float
    ischemia_risk: str
    citation_required: bool = True


def compute_perfusion_map(map_pressure_mmhg: float, vascular_resistance: float = 1.0) -> Dict[str, PerfusionReading]:
    safe_resistance = max(0.2, vascular_resistance)
    base_ratio = max(0.05, min(1.5, (map_pressure_mmhg / 75.0) / safe_resistance))

    compartments = {
        "cerebral": base_ratio * 1.05,
        "coronary": base_ratio * 0.98,
        "renal": base_ratio * 0.85,
        "splanchnic": base_ratio * 0.78,
    }

    result: Dict[str, PerfusionReading] = {}
    for name, ratio in compartments.items():
        rounded = round(ratio, 3)
        if rounded < 0.45:
            risk = "SEVERE_HYPOPERFUSION"
        elif rounded < 0.75:
            risk = "MODERATE_COMPROMISE"
        else:
            risk = "ADEQUATE"
        result[name] = PerfusionReading(compartment=name, flow_ratio=rounded, ischemia_risk=risk)
    return result
