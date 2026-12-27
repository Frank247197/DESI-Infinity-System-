"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Neutral-atom Rydberg blockade array configuration model.
"""

from typing import Dict


def rydberg_array_profile(atoms: int, blockade_radius_um: float = 8.5) -> Dict[str, object]:
    return {
        "modality": "neutral_atom_rydberg",
        "atoms": atoms,
        "blockade_radius_um": blockade_radius_um,
        "reconfigurable_tweezers": True,
    }
