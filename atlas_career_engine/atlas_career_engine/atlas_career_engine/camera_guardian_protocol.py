"""ATLAS Career - Camera Guardian Protocol (v6.2.0).

If the camera goes off or the candidate leaves the frame, the exam shuts down.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class CameraFeed:
    candidate_id: str
    is_active: bool
    face_detected: bool
    seconds_out_of_frame: float = 0.0

class CameraGuardian:
    def monitor_feed(self, feed: CameraFeed) -> str:
        if not feed.is_active:
            return "EXAM TERMINATED: Camera was disconnected or turned off. This is a violation of exam integrity."
            
        if not feed.face_detected:
            return "WARNING: Face not detected. Return to the center of the frame immediately."
            
        return "CAMERA OK: Candidate verified."

    def track_absence(self, feed: CameraFeed, delta_seconds: float) -> str:
        if not feed.face_detected:
            feed.seconds_out_of_frame += delta_seconds
            
        if feed.seconds_out_of_frame >= 5.0:
            return "EXAM TERMINATED: Candidate left the frame for more than 5 seconds."
            
        return "TRACKING..."

def self_test() -> bool:
    guardian = CameraGuardian()
    
    off_feed = CameraFeed("C1", False, False)
    assert "EXAM TERMINATED" in guardian.monitor_feed(off_feed)
    
    away_feed = CameraFeed("C2", True, False)
    assert "EXAM TERMINATED" in guardian.track_absence(away_feed, 6.0)
    
    good_feed = CameraFeed("C3", True, True)
    assert "CAMERA OK" in guardian.monitor_feed(good_feed)
    print("camera_guardian_protocol: OK")
    return True

if __name__ == "__main__": self_test()
