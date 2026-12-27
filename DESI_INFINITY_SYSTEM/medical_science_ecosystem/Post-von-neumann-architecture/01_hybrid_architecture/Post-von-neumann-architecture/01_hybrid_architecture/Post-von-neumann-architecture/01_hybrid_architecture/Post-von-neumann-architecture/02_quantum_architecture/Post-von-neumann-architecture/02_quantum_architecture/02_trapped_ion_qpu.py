"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Trapped-ion QPU all-to-all connectivity and gate fidelity model.
"""

from typing import Dict


def trapped_ion_profile(ions: int, two_qubit_fidelity: float = 0.996) -> Dict[str, object]:
    return {
        "modality": "trapped_ion",
        "ions": ions,
        "connectivity": "all_to_all_motional_bus",
        "two_qubit_fidelity": two_qubit_fidelity,
    }
