"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Yield calculator for noisy-to-clean magic-state distillation factories.
"""

from typing import Dict


def distillation_yield(input_states: int, raw_error_rate: float = 1e-3) -> Dict[str, object]:
    factor = max(0.0, 1.0 - (raw_error_rate * 15.0))
    output_states = int(max(0, input_states) * factor)
    return {"input_states": input_states, "output_states": output_states, "factory_ready": output_states > 0}
