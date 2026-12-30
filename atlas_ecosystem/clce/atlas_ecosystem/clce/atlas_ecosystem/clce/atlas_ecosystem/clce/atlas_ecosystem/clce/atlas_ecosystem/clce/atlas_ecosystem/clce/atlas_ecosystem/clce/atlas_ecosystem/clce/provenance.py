"""Append-only project activity and research provenance ledger."""

from dataclasses import dataclass, asdict
from threading import RLock
from .contracts import utc_now


@dataclass(frozen=True)
class ProvenanceEntry:
    project_id: str
    action: str
    actor: str
    laboratory_id: str
    details: str
    timestamp: str


class ProvenanceLedger:
    def __init__(self):
        self._entries: dict[str, list[ProvenanceEntry]] = {}
        self._lock = RLock()

    def record(
        self,
        project_id: str,
        action: str,
        actor: str,
        laboratory_id: str,
        details: str = "",
    ) -> ProvenanceEntry:
        if not all([project_id, action, actor, laboratory_id]):
            raise ValueError("Required provenance fields are missing.")

        entry = ProvenanceEntry(
            project_id=project_id,
            action=action,
            actor=actor,
            laboratory_id=laboratory_id,
            details=details,
            timestamp=utc_now(),
        )

        with self._lock:
            self._entries.setdefault(project_id, []).append(entry)

        return entry

    def history(self, project_id: str) -> list[dict]:
        with self._lock:
            return [
                asdict(entry)
                for entry in self._entries.get(project_id, [])
            ]

    def count(self, project_id: str) -> int:
        with self._lock:
            return len(self._entries.get(project_id, []))
