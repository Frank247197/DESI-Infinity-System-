"""DESI∞ INFINITY SYSTEM V6.2.0 — Models simulated chamber recovery after rupture."""

from typing import Dict


def step_pressure_recovery(current_mmhg: float, target_mmhg: float = 16.0, step_gain: float = 4.0) -> Dict[str, float]:
    if current_mmhg < target_mmhg:
        next_val = min(target_mmhg, current_mmhg + max(0.0, step_gain))
    else:
        next_val = max(target_mmhg, current_mmhg - max(0.0, step_gain))
    return {"current_mmhg": round(next_val, 2), "target_mmhg": target_mmhg}
