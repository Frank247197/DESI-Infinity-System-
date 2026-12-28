
"""Central registry for available virtual laboratories."""

from .errors import LabNotFoundError
from .models import LabDefinition


class LabRegistry:
    def __init__(self):
        self._labs: dict[str, LabDefinition] = {}

    def register(self, lab: LabDefinition) -> None:
        key = lab.lab_id.strip().lower()
        if not key or key in self._labs:
            raise ValueError("Invalid or duplicate laboratory ID.")
        self._labs[key] = lab

    def get(self, lab_id: str) -> LabDefinition:
        try:
            return self._labs[lab_id.strip().lower()]
        except KeyError:
            raise LabNotFoundError(f"Laboratory not found: {lab_id}") from None

    def list_labs(self) -> list[LabDefinition]:
        return list(self._labs.values())


def create_default_registry() -> LabRegistry:
    registry = LabRegistry()

    labs = [
        ("physics", "Physics Laboratory", "science"),
        ("chemistry", "Chemistry Laboratory", "science"),
        ("biology", "Biology Laboratory", "science"),
        ("electronics", "Electronics Laboratory", "engineering"),
        ("robotics", "Robotics Laboratory", "engineering"),
        ("materials", "Materials Science Laboratory", "engineering"),
    ]

    for lab_id, name, category in labs:
        registry.register(
            LabDefinition(lab_id, name, category)
        )

    return registry
