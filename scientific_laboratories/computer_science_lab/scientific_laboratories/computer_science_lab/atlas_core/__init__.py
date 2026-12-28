
"""ATLAS Computer Lab Core."""

VERSION = "1.0.0"
SYSTEM_NAME = "ATLAS Computer Lab"

from .contracts import ModuleDescriptor, ModuleStatus
from .registry import ModuleRegistry
from .events import Event, EventBus

__all__ = [
    "VERSION",
    "SYSTEM_NAME",
    "ModuleDescriptor",
    "ModuleStatus",
    "ModuleRegistry",
    "Event",
    "EventBus",
]
