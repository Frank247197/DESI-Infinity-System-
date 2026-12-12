"""ATLAS Career - Exam Timeline Enforcer (v6.2.0).

A ticking clock that ruthlessly cuts off the exam when time expires.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta
VERSION = "6.2.0"

@dataclass
class ExamTimer:
    candidate_id: str
    total_hours_allowed: float
    start_time: datetime = None

class TimelineEnforcer:
    def start_timer(self, timer: ExamTimer) -> str:
        timer.start_time = datetime.now()
        return f"TIMER STARTED: {timer.candidate_id} has exactly {timer.total_hours_allowed} hours. The clock is ticking."

    def check_time(self, timer: ExamTimer) -> str:
        if not timer.start_time:
            return "ERROR: Timer not started."
            
        elapsed = datetime.now() - timer.start_time
        hours_left = timer.total_hours_allowed - (elapsed.total_seconds() / 3600.0)
        
        if hours_left <= 0:
            return "TIME EXPIRED: Exam terminated immediately. Any unsaved work is lost."
            
        return f"TIME REMAINING: {round(hours_left, 2)} hours left."

def self_test() -> bool:
    enforcer = TimelineEnforcer()
    timer = ExamTimer("C1", 2.0)
    
    assert "TIMER STARTED" in enforcer.start_timer(timer)
    # Simulate time passing by shifting start_time back by 1 hour
    timer.start_time = datetime.now() - timedelta(hours=1.5)
    assert "0.5 hours left" in enforcer.check_time(timer)
    
    # Simulate time expired
    timer.start_time = datetime.now() - timedelta(hours=3)
    assert "TIME EXPIRED" in enforcer.check_time(timer)
    print("exam_timeline_enforcer: OK")
    return True

if __name__ == "__main__": self_test()
