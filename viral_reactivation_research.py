"""DESI Infinity System - Viral Reactivation Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ReactivationEvent:
    event_id: str
    virus_id: str
    trigger_condition: str
    time_to_reactivation_days: float
    severity: str
    evidence_level: str

    def __post_init__(self) -> None:
        if not self.event_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.severity not in ("mild", "moderate", "severe"):
            raise ValueError("Invalid severity")

class ReactivationResearch:
    def __init__(self) -> None:
        self._events: Dict[str, ReactivationEvent] = {}

    def add(self, event: ReactivationEvent) -> None:
        if event.event_id in self._events:
            raise ValueError(f"duplicate event_id: {event.event_id}")
        self._events[event.event_id] = event

    def by_virus(self, virus_id: str) -> List[ReactivationEvent]:
        return [e for e in self._events.values() if e.virus_id == virus_id]

    def by_trigger(self, trigger: str) -> List[ReactivationEvent]:
        return [e for e in self._events.values() if e.trigger_condition == trigger]

    def high_severity(self, virus_id: str) -> List[ReactivationEvent]:
        return [e for e in self.by_virus(virus_id) if e.severity == "severe"]

def self_test() -> bool:
    research = ReactivationResearch()
    research.add(ReactivationEvent("RE1", "VS_hsv1", "immunosuppression", 5.0, "severe", "clinical"))
    research.add(ReactivationEvent("RE2", "VS_vzv", "aging", 10.0, "moderate", "observational"))
    
    assert len(research.by_virus("VS_hsv1")) == 1
    assert len(research.by_trigger("immunosuppression")) == 1
    assert len(research.high_severity("VS_hsv1")) == 1
    print("viral_reactivation_research: OK")
    return True

if __name__ == "__main__":
    self_test()
