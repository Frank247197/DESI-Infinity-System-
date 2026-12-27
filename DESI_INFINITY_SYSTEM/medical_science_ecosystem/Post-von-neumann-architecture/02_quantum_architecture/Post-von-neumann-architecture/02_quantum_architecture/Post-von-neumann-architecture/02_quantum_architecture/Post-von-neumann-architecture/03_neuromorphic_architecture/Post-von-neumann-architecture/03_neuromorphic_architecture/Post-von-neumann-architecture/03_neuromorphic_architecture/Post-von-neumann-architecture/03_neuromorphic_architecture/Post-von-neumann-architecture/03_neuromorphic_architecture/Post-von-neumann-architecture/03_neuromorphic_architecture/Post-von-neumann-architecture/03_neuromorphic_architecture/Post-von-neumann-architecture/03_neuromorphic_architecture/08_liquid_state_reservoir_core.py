"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Fixed-weight liquid-state reservoir temporal projection step.
"""

from typing import List


def reservoir_step(state: List[float], inputs: List[float], leak: float = 0.3) -> List[float]:
    size = max(len(state), len(inputs))
    next_state: List[float] = []
    for idx in range(size):
        s = state[idx] if idx < len(state) else 0.0
        x = inputs[idx] if idx < len(inputs) else 0.0
        updated = (1.0 - leak) * s + leak * (0.5 * (s + x))
        next_state.append(round(max(-1.0, min(1.0, updated)), 4))
    return next_state
