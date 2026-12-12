"""ATLAS Career - Brutal Exam Session Orchestrator (v6.2.0).

The master controller that runs the timeline, camera, and paper exam.
"""
from dataclasses import dataclass
from atlas_career_engine.camera_guardian_protocol import CameraFeed, CameraGuardian
from atlas_career_engine.exam_timeline_enforcer import ExamTimer, TimelineEnforcer
VERSION = "6.2.0"

@dataclass
class ExamSession:
    session_id: str
    candidate_id: str
    timer: ExamTimer
    camera: CameraFeed

class BrutalSessionOrchestrator:
    def __init__(self) -> None:
        self.guardian = CameraGuardian()
        self.timeline = TimelineEnforcer()

    def run_health_check(self, session: ExamSession) -> str:
        # 1. Check Camera
        cam_status = self.guardian.monitor_feed(session.camera)
        if "TERMINATED" in cam_status:
            return cam_status
            
        # 2. Check Time
        time_status = self.timeline.check_time(session.timer)
        if "EXPIRED" in time_status:
            return time_status
            
        return f"SESSION HEALTHY: {cam_status} | {time_status}"

def self_test() -> bool:
    orchestrator = BrutalSessionOrchestrator()
    
    timer = ExamTimer("C1", 2.0)
    orchestrator.timeline.start_timer(timer)
    camera = CameraFeed("C1", True, True)
    
    session = ExamSession("S1", "C1", timer, camera)
    
    assert "SESSION HEALTHY" in orchestrator.run_health_check(session)
    
    # Break the camera
    session.camera.is_active = False
    assert "TERMINATED" in orchestrator.run_health_check(session)
    
    print("brutal_exam_session_orchestrator: OK")
    return True

if __name__ == "__main__": self_test()
