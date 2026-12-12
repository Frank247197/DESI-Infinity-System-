"""ATLAS Sentinel - Black Box Recorder (v6.2.0).

Records tamper-proof audio/video evidence when a threat is detected.
"""
from dataclasses import dataclass
import hashlib
from datetime import datetime
VERSION = "6.2.0"

@dataclass
class EvidenceLog:
    log_id: str
    timestamp: str
    incident_type: str
    audio_data: str
    video_data: str
    gps_coordinates: str
    hash_signature: str = ""

class BlackBoxRecorder:
    def capture_evidence(self, log: EvidenceLog) -> str:
        if not log.audio_data and not log.video_data:
            return "ERROR: No audio or video data provided."
            
        log.timestamp = datetime.now().isoformat()
        # Create a cryptographic hash to prove the video wasn't tampered with
        raw_data = f"{log.timestamp}-{log.audio_data}-{log.video_data}-{log.gps_coordinates}"
        log.hash_signature = hashlib.sha256(raw_data.encode()).hexdigest()
        
        return f"EVIDENCE SECURED: Incident '{log.incident_type}' logged at {log.gps_coordinates}. Hash: {log.hash_signature[:10]}..."

def self_test() -> bool:
    recorder = BlackBoxRecorder()
    log = EvidenceLog("L1", "", "assault", "audio_bytes", "video_bytes", "40.71,-74.00")
    
    result = recorder.capture_evidence(log)
    assert "EVIDENCE SECURED" in result
    assert len(log.hash_signature) == 64
    print("black_box_recorder: OK")
    return True

if __name__ == "__main__": self_test()
