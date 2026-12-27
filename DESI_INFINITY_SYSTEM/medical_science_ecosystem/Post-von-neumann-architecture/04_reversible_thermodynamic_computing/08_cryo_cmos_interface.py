"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Cryogenic-to-room-temperature control link budget evaluator.
"""

from typing import Dict


def evaluate_cryo_link(channels: int, power_mw_per_ch: float = 1.8, cooling_cop: float = 0.003) -> Dict[str, object]:
    raw_mw = max(0, channels) * max(0.0, power_mw_per_ch)
    room_w = (raw_mw / 1000.0) / max(1e-6, cooling_cop)
    return {
        "channels": channels,
        "cryo_load_mw": round(raw_mw, 3),
        "room_temp_cooling_w": round(room_w, 3),
    }
