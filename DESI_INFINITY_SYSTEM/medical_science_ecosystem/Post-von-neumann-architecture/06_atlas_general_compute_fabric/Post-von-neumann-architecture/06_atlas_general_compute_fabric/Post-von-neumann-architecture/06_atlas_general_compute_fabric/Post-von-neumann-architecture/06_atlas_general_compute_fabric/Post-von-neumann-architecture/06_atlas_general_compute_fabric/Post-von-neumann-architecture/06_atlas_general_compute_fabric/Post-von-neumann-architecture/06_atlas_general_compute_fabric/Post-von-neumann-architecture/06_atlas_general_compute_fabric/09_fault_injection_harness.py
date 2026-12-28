"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Injects synthetic node-drop or bit-flip faults to verify resilience policies.
"""

from typing import Dict


def inject_fault(target_id: str, fault_type: str, severity: float = 0.25) -> Dict[str, object]:
    return {
        "target_id": target_id,
        "fault_type": fault_type,
        "severity": min(1.0, max(0.0, severity)),
        "simulation_only": True,
    }
