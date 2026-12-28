"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Aggregates subsystem readiness flags for the general compute fabric.
"""

from typing import Dict, Mapping


def evaluate_fabric_health(subsystems: Mapping[str, bool]) -> Dict[str, object]:
    down = sorted(name for name, ok in subsystems.items() if not ok)
    return {"healthy": len(down) == 0, "degraded_subsystems": down}
