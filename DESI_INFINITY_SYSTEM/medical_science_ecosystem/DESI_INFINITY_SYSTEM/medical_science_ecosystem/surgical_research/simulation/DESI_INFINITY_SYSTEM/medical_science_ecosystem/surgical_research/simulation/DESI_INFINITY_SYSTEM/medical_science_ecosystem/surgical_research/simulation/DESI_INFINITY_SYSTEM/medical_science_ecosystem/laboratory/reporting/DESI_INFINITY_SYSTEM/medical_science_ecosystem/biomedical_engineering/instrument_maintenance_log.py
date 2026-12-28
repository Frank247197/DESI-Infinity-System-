"""DESI∞ INFINITY SYSTEM V6.2.0 — Tracks preventive maintenance checks."""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class MaintenanceLog:
    instrument_id: str
    records: List[Dict[str, str]] = field(default_factory=list)

    def add_record(self, date_iso: str, summary: str) -> None:
        self.records.append({"date": date_iso, "summary": summary})
