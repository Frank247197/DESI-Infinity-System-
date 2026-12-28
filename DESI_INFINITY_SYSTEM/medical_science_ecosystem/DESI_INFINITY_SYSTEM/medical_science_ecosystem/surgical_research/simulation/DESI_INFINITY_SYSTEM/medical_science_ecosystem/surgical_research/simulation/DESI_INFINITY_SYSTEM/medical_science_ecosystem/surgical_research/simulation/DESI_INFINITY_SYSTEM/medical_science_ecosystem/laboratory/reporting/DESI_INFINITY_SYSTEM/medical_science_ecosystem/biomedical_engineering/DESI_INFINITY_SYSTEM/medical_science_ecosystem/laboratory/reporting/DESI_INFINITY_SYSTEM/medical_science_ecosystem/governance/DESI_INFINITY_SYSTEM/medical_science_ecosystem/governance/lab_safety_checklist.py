"""DESI∞ INFINITY SYSTEM V6.2.0 — Pre-run lab safety gate checks."""

from typing import Dict


def check_lab_readiness(ppe_verified: bool, waste_container_ready: bool, simulation_mode: bool = True) -> Dict[str, object]:
    ready = ppe_verified and waste_container_ready and simulation_mode
    return {"ready": ready, "simulation_mode": simulation_mode}
