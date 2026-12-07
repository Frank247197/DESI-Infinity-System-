"""DESI Infinity System - Surgical Telemetry Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class TelemetryPacket:
    packet_id: int
    latency_ms: float
    joint_temps_c: List[float]
    battery_pct: float

class TelemetryEngine:
    def __init__(self, max_latency_ms: float = 2.0, max_temp_c: float = 60.0) -> None:
        self.max_latency = max_latency_ms
        self.max_temp = max_temp_c
        self._packets: List[TelemetryPacket] = []

    def log_packet(self, packet: TelemetryPacket) -> str:
        if packet.latency_ms > self.max_latency:
            return "CRITICAL: Network latency too high for surgery"
        if any(t > self.max_temp for t in packet.joint_temps_c):
            return "CRITICAL: Motor overheating detected"
        if packet.battery_pct < 20.0:
            return "WARNING: Low battery, connect AC power"
            
        self._packets.append(packet)
        return "OK"

def self_test() -> bool:
    telemetry = TelemetryEngine(max_latency_ms=2.0)
    
    p1 = TelemetryPacket(1, 1.5, [40.0, 42.0], 80.0)
    assert telemetry.log_packet(p1) == "OK"
    
    p2 = TelemetryPacket(2, 5.0, [40.0, 42.0], 80.0) # High latency
    assert "CRITICAL" in telemetry.log_packet(p2)
    
    p3 = TelemetryPacket(3, 1.0, [65.0, 42.0], 80.0) # Overheat
    assert "CRITICAL" in telemetry.log_packet(p3)
    
    print("surgical_telemetry_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
