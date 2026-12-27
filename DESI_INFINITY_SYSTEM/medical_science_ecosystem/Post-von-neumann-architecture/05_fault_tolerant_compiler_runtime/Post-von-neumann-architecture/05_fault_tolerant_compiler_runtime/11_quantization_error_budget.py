"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Estimates mixed-precision bit-width selection under SNR constraints.
"""

from typing import Dict


def recommend_precision(snr_db: float) -> Dict[str, object]:
    if snr_db >= 48.0:
        bits = 16
    elif snr_db >= 30.0:
        bits = 8
    else:
        bits = 4
    return {"snr_db": snr_db, "recommended_bits": bits}
