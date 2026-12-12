"""ATLAS Career - Live Proctoring Monitor (v6.2.0).

Uses webcam and screen tracking to prevent cheating during extreme tests.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class ProctorEvent:
    event_type: str # "face_not_detected", "multiple_faces", "tab_switch"
    timestamp: str

class ProctoringMonitor:
    def __init__(self) -> None:
        self.max_warnings = 3
        self.warnings = 0

    def log_event(self, event: ProctorEvent) -> str:
        if event.event_type in ["multiple_faces", "tab_switch"]:
            self.warnings += 1
            
        if self.warnings >= self.max_warnings:
            return "TEST TERMINATED: Multiple cheating flags detected. Candidate has been disqualified."
            
        return f"WARNING {self.warnings}/{self.max_warnings}: {event.event_type} detected. Do not look away or switch tabs."

def self_test() -> bool:
    monitor = ProctoringMonitor()
    assert "WARNING 1" in monitor.log_event(ProctorEvent("tab_switch", "10:00"))
    assert "WARNING 2" in monitor.log_event(ProctorEvent("multiple_faces", "10:05"))
    assert "TERMINATED" in monitor.log_event(ProctorEvent("tab_switch", "10:10"))
    print("live_proctoring_monitor: OK")
    return True

if __name__ == "__main__": self_test()
