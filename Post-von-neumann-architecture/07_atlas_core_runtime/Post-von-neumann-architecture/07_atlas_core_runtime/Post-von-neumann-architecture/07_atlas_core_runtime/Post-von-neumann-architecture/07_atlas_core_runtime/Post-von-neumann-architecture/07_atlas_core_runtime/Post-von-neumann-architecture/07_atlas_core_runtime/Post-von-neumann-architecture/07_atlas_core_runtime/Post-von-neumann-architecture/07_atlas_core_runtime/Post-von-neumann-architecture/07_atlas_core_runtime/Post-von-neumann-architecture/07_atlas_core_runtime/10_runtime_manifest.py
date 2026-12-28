"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS.

Manifest for the general ATLAS core runtime folder.
"""

from typing import Dict, List

FILES: List[str] = [
    "01_atlas_engine.py",
    "02_task_router.py",
    "03_state_bus.py",
    "04_scheduler.py",
    "05_telemetry.py",
    "06_memory_planner.py",
    "07_checkpoint.py",
    "08_fault_guard.py",
    "09_capability_registry.py",
    "10_runtime_manifest.py",
]


def manifest() -> Dict[str, object]:
    return {"system": "DESI∞ INFINITY SYSTEM V6.2.0", "engine": "ATLAS", "files": FILES}
