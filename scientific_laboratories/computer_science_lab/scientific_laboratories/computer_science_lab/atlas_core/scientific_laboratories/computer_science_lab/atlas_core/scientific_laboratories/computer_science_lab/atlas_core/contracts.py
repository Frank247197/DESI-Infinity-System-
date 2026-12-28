
"""Standard module contracts for ATLAS."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict


class ModuleStatus(str, Enum):
    REGISTERED = "REGISTERED"
    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"
    FAILED = "FAILED"
    EXPERIMENTAL = "EXPERIMENTAL"


@dataclass(frozen=True)
class ModuleDescriptor:
    module_id: str
    name: str
    version: str
    description: str
    category: str
    status: ModuleStatus = ModuleStatus.REGISTERED
    metadata: Dict[str, str] = field(default_factory=dict)

    def __post_init__(self):
        for field_name in ("module_id", "name", "version", "category"):
            if not getattr(self, field_name).strip():
                raise ValueError(f"{field_name} cannot be empty")


def self_test():
    module = ModuleDescriptor(
        module_id="atlas.sorting",
        name="Sorting Engine",
        version="1.0.0",
        description="Sorting capability",
        category="algorithms",
    )
    assert module.status == ModuleStatus.REGISTERED
    print("contracts: OK")
    return True


if __name__ == "__main__":
    self_test()
