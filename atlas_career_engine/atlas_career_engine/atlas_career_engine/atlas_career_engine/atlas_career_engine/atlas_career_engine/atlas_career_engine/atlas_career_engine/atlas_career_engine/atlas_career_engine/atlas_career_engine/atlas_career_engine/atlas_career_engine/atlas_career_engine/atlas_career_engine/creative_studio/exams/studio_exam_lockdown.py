"""ATLAS Creative Studio - Exam Lockdown (v6.2.0).

Locks down the AI generation tools during the art exam. 
The student must draw manually.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class StudioSession:
    student_id: str
    is_ai_locked: bool = False
    is_clipboard_locked: bool = False

class StudioLockdown:
    def start_exam_lockdown(self, session: StudioSession) -> str:
        session.is_ai_locked = True
        session.is_clipboard_locked = True
        return f"STUDIO LOCKED: AI generation and external assets disabled for {session.student_id}. You must draw from scratch."

    def attempt_ai_usage(self, session: StudioSession, tool: str) -> str:
        if session.is_ai_locked and tool in ["generate_image", "ai_stroke", "style_transfer"]:
            return "VIOLATION: Attempted to use AI generation during the Art Capstone. Exam terminated."
        return "TOOL OK."

def self_test() -> bool:
    lockdown = StudioLockdown()
    session = StudioSession("Student_99")
    
    assert "STUDIO LOCKED" in lockdown.start_exam_lockdown(session)
    assert "VIOLATION" in lockdown.attempt_ai_usage(session, "generate_image")
    assert "TOOL OK" in lockdown.attempt_ai_usage(session, "manual_brush")
    print("studio_exam_lockdown: OK")
    return True

if __name__ == "__main__": self_test()
