"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Leaky integrate-and-fire spiking neural network core step.
"""

from typing import Dict, List


def step_lif_core(potentials: List[float], currents: List[float], threshold: float = 1.0) -> Dict[str, object]:
    spikes: List[int] = []
    updated: List[float] = []
    for v, i in zip(potentials, currents):
        v_next = (v * 0.9) + i
        if v_next >= threshold:
            spikes.append(1)
            updated.append(0.0)
        else:
            spikes.append(0)
            updated.append(round(v_next, 4))
    return {"spikes": spikes, "potentials": updated}
