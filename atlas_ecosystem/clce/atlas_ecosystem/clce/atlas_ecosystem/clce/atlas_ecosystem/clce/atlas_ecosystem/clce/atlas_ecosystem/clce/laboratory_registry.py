"""Registers laboratories and their supported research capabilities."""

from threading import RLock
from .contracts import Laboratory


class LaboratoryRegistry:
    def __init__(self):
        self._laboratories: dict[str, Laboratory] = {}
        self._lock = RLock()

    def register(self, laboratory: Laboratory) -> None:
        if not laboratory.laboratory_id or not laboratory.name:
            raise ValueError("Laboratory ID and name are required.")

        with self._lock:
            if laboratory.laboratory_id in self._laboratories:
                raise ValueError("Laboratory already registered.")
            self._laboratories[laboratory.laboratory_id] = laboratory

    def get(self, laboratory_id: str) -> Laboratory | None:
        with self._lock:
            return self._laboratories.get(laboratory_id)

    def supports(self, laboratory_id: str, capability: str) -> bool:
        laboratory = self.get(laboratory_id)
        return bool(
            laboratory
            and laboratory.active
            and capability in laboratory.capabilities
        )

    def list_laboratories(self) -> list[Laboratory]:
        with self._lock:
            return list(self._laboratories.values())

    def deactivate(self, laboratory_id: str) -> None:
        with self._lock:
            laboratory = self._laboratories.get(laboratory_id)
            if laboratory is None:
                raise KeyError("Laboratory not found.")
            laboratory.active = False
