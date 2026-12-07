"""DESI Infinity System - Surgical Instrument Tracker (v6.2.0).

Before a patient is closed, every instrument must be accounted for. 
A missing sponge or clamp is a never-event.
"""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class Instrument:
    instrument_id: str
    name: str
    is_disposable: bool = False

class InstrumentTracker:
    def __init__(self, case_id: str) -> None:
        self.case_id = case_id
        self._in_use: Dict[str, Instrument] = {}
        self._in_patient: Dict[str, Instrument] = {}
        self._returned: Dict[str, Instrument] = {}

    def deploy(self, instrument: Instrument) -> None:
        self._in_use[instrument.instrument_id] = instrument

    def place_in_cavity(self, instrument_id: str) -> None:
        if instrument_id not in self._in_use:
            raise ValueError("Instrument not in use")
        self._in_patient[instrument_id] = self._in_use.pop(instrument_id)

    def retrieve(self, instrument_id: str) -> None:
        if instrument_id not in self._in_patient:
            raise ValueError("Instrument not in patient cavity")
        self._returned[instrument_id] = self._in_patient.pop(instrument_id)

    def can_close_patient(self) -> bool:
        """Surgery cannot end until all non-disposable instruments are returned."""
        return len(self._in_patient) == 0

def self_test() -> bool:
    tracker = InstrumentTracker("CASE_99")
    tracker.deploy(Instrument("I1", "Hemostat"))
    tracker.place_in_cavity("I1")
    
    assert tracker.can_close_patient() is False
    
    tracker.retrieve("I1")
    assert tracker.can_close_patient() is True
    print("surgical_instrument_tracker: OK")
    return True

if __name__ == "__main__":
    self_test()
