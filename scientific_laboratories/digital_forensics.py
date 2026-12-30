
"""Digital evidence integrity and chain-of-custody records."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
import hashlib


@dataclass
class EvidenceRecord:
    evidence_id: str
    filename: str
    sha256: str
    size_bytes: int
    collected_at: str
    custody_events: list = field(default_factory=list)


class DigitalForensics:
    def __init__(self):
        self.records = {}

    @staticmethod
    def hash_file(path, chunk_size=1024 * 1024):
        path = Path(path)
        if not path.is_file():
            raise FileNotFoundError("Evidence file does not exist.")

        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(chunk_size), b""):
                digest.update(chunk)

        return digest.hexdigest()

    def collect(self, path, evidence_id, collector):
        path = Path(path)

        if not evidence_id or evidence_id in self.records:
            raise ValueError("Evidence ID must be unique and non-empty.")
        if not isinstance(collector, str) or not collector.strip():
            raise ValueError("Collector identity is required.")

        record = EvidenceRecord(
            evidence_id=evidence_id,
            filename=path.name,
            sha256=self.hash_file(path),
            size_bytes=path.stat().st_size,
            collected_at=datetime.now(timezone.utc).isoformat()
        )

        self.records[evidence_id] = record
        self.add_custody_event(evidence_id, collector, "COLLECTED")
        return record

    def add_custody_event(self, evidence_id, custodian, action):
        record = self.get(evidence_id)

        if not isinstance(custodian, str) or not custodian.strip():
            raise ValueError("Custodian is required.")
        if not isinstance(action, str) or not action.strip():
            raise ValueError("Action is required.")

        record.custody_events.append({
            "custodian": custodian.strip(),
            "action": action.strip(),
            "timestamp": datetime.now(timezone.utc).isoformat()
        })

    def verify(self, evidence_id, current_path):
        record = self.get(evidence_id)
        return self.hash_file(current_path) == record.sha256

    def get(self, evidence_id):
        if evidence_id not in self.records:
            raise KeyError("Evidence record not found.")
        return self.records[evidence_id]
