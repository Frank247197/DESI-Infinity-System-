"""DESI Infinity System - ATLAS Telemetry Collector (v6.2.0).

Reads the physical output from the student's board to see if the 
circuit is behaving as expected.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class PhysicalReading:
    channel: str
    measured_voltage: float
    measured_current_ma: float

class TelemetryCollector:
    def read_board_output(self, reading: PhysicalReading) -> str:
        if reading.measured_current_ma > 2000.0:
            return "DANGER: Overcurrent detected. Auto-shutting down the board."
            
        return f"READING: {reading.channel} is outputting {reading.measured_voltage}V at {reading.measured_current_ma}mA."

def self_test() -> bool:
    collector = TelemetryCollector()
    
    safe_read = PhysicalReading("Output_Pin_1", 3.3, 50.0)
    assert "READING" in collector.read_board_output(safe_read)
    
    danger_read = PhysicalReading("Output_Pin_2", 5.0, 2500.0)
    assert "DANGER" in collector.read_board_output(danger_read)
    
    print("atlas_telemetry_collector: OK")
    return True

if __name__ == "__main__": self_test()
