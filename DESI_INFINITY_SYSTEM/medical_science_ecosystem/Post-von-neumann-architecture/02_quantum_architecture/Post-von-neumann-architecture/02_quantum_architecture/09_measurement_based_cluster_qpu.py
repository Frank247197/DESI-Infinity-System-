"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Measurement-based one-way cluster state resource descriptor.
"""

from typing import Dict


def cluster_state_profile(rows: int, cols: int) -> Dict[str, object]:
    return {
        "modality": "measurement_based_cluster",
        "lattice_shape": (rows, cols),
        "total_ancillas": max(0, rows * cols),
        "computation_mode": "adaptive_single_qubit_measurements",
    }
