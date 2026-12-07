"""DESI Infinity System - Surgical Master Core (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class SurgicalModule:
    module_id: str
    name: str
    specialty: str # e.g., neurosurgery, general, robotics
    is_active: bool = True

class SurgicalMasterCore:
    def __init__(self) -> None:
        self._modules: Dict[str, SurgicalModule] = {}

    def register_module(self, module: SurgicalModule) -> None:
        if module.module_id in self._modules:
            raise ValueError(f"duplicate module_id: {module.module_id}")
        self._modules[module.module_id] = module

    def get_active_modules(self) -> List[SurgicalModule]:
        return [m for m in self._modules.values() if m.is_active]

    def by_specialty(self, specialty: str) -> List[SurgicalModule]:
        return [m for m in self._modules.values() if m.specialty == specialty]

    def deactivate_module(self, module_id: str) -> None:
        if module_id not in self._modules:
            raise ValueError("module not found")
        self._modules[module_id].is_active = False

def self_test() -> bool:
    core = SurgicalMasterCore()
    core.register_module(SurgicalModule("M1", "Neuro Core", "neurosurgery"))
    core.register_module(SurgicalModule("M2", "Robot Core", "robotics"))
    core.register_module(SurgicalModule("M3", "General Core", "general"))
    
    assert len(core.get_active_modules()) == 3
    assert len(core.by_specialty("robotics")) == 1
    
    core.deactivate_module("M3")
    assert len(core.get_active_modules()) == 2
    print("surgical_master_core: OK")
    return True

if __name__ == "__main__":
    self_test()
