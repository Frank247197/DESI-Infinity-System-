"""ATLAS Career - Strict Exam Timer (v6.2.0).

Starts, pauses (only for authorized breaks), and terminates the exam.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta
VERSION = "6.2.0"

@dataclass
class ExamClock:
    candidate_id: str
    start_time: datetime = None
    end_time: datetime = None
    is_active: bool = False

class StrictTimer:
    def start_clock(self, clock: ExamClock, duration_minutes: int) -> str:
        clock.start_time = datetime.now()
        clock.end_time = clock.start_time + timedelta(minutes=duration_minutes)
        clock.is_active = True
        return f"CLOCK STARTED: You have exactly {duration_minutes} minutes. The countdown has begun."

    def get_time_remaining(self, clock: ExamClock) -> str:
        if not clock.is_active:
            return "ERROR: Clock is not active."
            
        now = datetime.now()
        remaining = clock.end_time - now
        
        if remaining.total_seconds() <= 0:
            clock.is_active = False
            return "TIME EXPIRED: The system is locking your screen. Exam over."
            
        minutes = int(remaining.total_seconds() // 60)
        seconds = int(remaining.total_seconds() % 60)
        return f"TIME REMAINING: {minutes}m {seconds}s."

def self_test() -> bool:
    timer = StrictTimer()
    clock = ExamClock("C1")
    
    assert "CLOCK STARTED" in timer.start_clock(clock, 90)
    assert "TIME REMAINING" in timer.get_time_remaining(clock)
    
    # Simulate expired time
    clock.end_time = datetime.now() - timedelta(seconds=1)
    assert "TIME EXPIRED" in timer.get_time_remaining(clock)
    print("strict_exam_timer: OK")
    return True

if __name__ == "__main__": self_test()
