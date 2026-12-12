"""ATLAS Career - Candidate Collusion Detector (v6.2.0).

Detects if two people in the same room are talking or copying each other.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class RoomProctorData:
    room_id: str
    audio_level_db: float
    eye_contact_detected: bool

class CollusionDetector:
    def analyze_room(self, data: RoomProctorData) -> str:
        if data.audio_level_db > 40.0:
            return "COLLUSION DETECTED: Voices detected in the exam room. All candidates in this room are flagged."
            
        if data.eye_contact_detected:
            return "COLLUSION DETECTED: Candidates are looking at each other's screens. Test terminated."
            
        return "ROOM SECURE: No collusion detected."

def self_test() -> bool:
    detector = CollusionDetector()
    
    noisy_room = RoomProctorData("R1", 60.0, False)
    assert "COLLUSION DETECTED" in detector.analyze_room(noisy_room)
    
    clean_room = RoomProctorData("R2", 10.0, False)
    assert "ROOM SECURE" in detector.analyze_room(clean_room)
    print("candidate_collusion_detector: OK")
    return True

if __name__ == "__main__": self_test()
