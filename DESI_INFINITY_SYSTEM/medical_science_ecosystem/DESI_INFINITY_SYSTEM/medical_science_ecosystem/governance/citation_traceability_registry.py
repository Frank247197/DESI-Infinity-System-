"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Registry enforcing traceable citations across medical research and lab outputs.
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class CitationRecord:
    record_id: str
    source_ref: str
    verified: bool = False
    notes: str = ""


@dataclass
class CitationTraceabilityRegistry:
    records: Dict[str, CitationRecord] = field(default_factory=dict)
    governance_boundary: str = "ClinicalSafetyBoundary: traceable citations required"

    def register(self, record_id: str, source_ref: str, notes: str = "") -> CitationRecord:
        if not source_ref.strip():
            raise ValueError("Citation source_ref cannot be empty.")
        rec = CitationRecord(record_id=record_id, source_ref=source_ref.strip(), verified=False, notes=notes)
        self.records[record_id] = rec
        return rec

    def verify(self, record_id: str) -> bool:
        if record_id not in self.records:
            return False
        self.records[record_id].verified = True
        return True

    def list_unverified(self) -> List[str]:
        return [rid for rid, rec in self.records.items() if not rec.verified]
