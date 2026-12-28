"""DESI∞ INFINITY SYSTEM V6.2.0 — Reagent lot readiness and expiration check."""

from typing import Dict


def check_reagent_lot(lot_id: str, days_remaining: int, calibrated: bool = True) -> Dict[str, object]:
    usable = calibrated and days_remaining > 0
    return {
        "lot_id": lot_id,
        "days_remaining": days_remaining,
        "calibrated": calibrated,
        "usable": usable,
    }
