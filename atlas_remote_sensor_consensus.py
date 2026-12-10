"""DESI Infinity System - ATLAS Remote Sensor Consensus (v6.2.0).

Implements the consensus algorithm we discussed. Cross-validates 
phone camera PPG and fingerprint sensors before confirming heart rate.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SensorReading:
    sensor_type: str
    heart_rate_bpm: float
    confidence: float

class SensorConsensus:
    def __init__(self, variance_threshold: float = 5.0) -> None:
        self.variance_threshold = variance_threshold

    def verify_heart_rate(self, readings: list[SensorReading]) -> str:
        valid = [r for r in readings if r.confidence > 0.7]
        if len(valid) < 2:
            return "INVALID: Need at least two high-confidence sensors."
            
        avg = sum(r.heart_rate_bpm for r in valid) / len(valid)
        
        for r in valid:
            if abs(r.heart_rate_bpm - avg) > self.variance_threshold:
                return f"CONFLICT: {r.sensor_type} disagrees. Signal noise detected."
                
        return f"CONSENSUS REACHED: True Heart Rate is {avg:.1f} BPM."

def self_test() -> bool:
    consensus = SensorConsensus()
    readings = [
        SensorReading("Camera_PPG", 72.0, 0.9),
        SensorReading("Fingerprint_PPG", 73.0, 0.8)
    ]
    assert "CONSENSUS REACHED" in consensus.verify_heart_rate(readings)
    
    bad_readings = [
        SensorReading("Camera_PPG", 72.0, 0.9),
        SensorReading("Fingerprint_PPG", 120.0, 0.8)
    ]
    assert "CONFLICT" in consensus.verify_heart_rate(bad_readings)
    print("atlas_remote_sensor_consensus: OK")
    return True

if __name__ == "__main__": self_test()
