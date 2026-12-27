"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Spike-Timing-Dependent Plasticity (STDP) local weight update rule.
"""


def stdp_weight_update(weight: float, delta_t_ms: float, lr: float = 0.01) -> float:
    if delta_t_ms > 0:
        updated = weight + lr * (2.71828 ** (-delta_t_ms / 20.0))
    elif delta_t_ms < 0:
        updated = weight - lr * (2.71828 ** (delta_t_ms / 20.0))
    else:
        updated = weight
    return round(max(0.0, min(1.0, updated)), 5)
