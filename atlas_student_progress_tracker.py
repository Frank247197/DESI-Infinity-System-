"""DESI Infinity System - ATLAS Student Progress Tracker (v6.2.0).

Tracks the student's mastery of different subjects and tells the 
AI Professor exactly what to focus on next.
"""
from dataclasses import dataclass, field
from typing import Dict
VERSION = "6.2.0"

@dataclass
class StudentProfile:
    student_id: str
    # Maps topic -> mastery percentage (0 to 100)
    mastery_scores: Dict[str, float] = field(default_factory=dict)

class ProgressTracker:
    def update_score(self, profile: StudentProfile, topic: str, score: float) -> str:
        if not (0 <= score <= 100):
            return "ERROR: Score must be between 0 and 100."
            
        profile.mastery_scores[topic] = score
        
        if score < 50:
            return f"ALERT: {topic} mastery is at {score}%. Triggering remedial lesson."
        elif score >= 90:
            return f"EXCELLENT: {topic} mastery is at {score}%. Moving to advanced topics."
            
        return f"RECORDED: {topic} mastery is at {score}%."

    def get_weakest_topic(self, profile: StudentProfile) -> str:
        if not profile.mastery_scores:
            return "No data."
        return min(profile.mastery_scores, key=profile.mastery_scores.get)

def self_test() -> bool:
    tracker = ProgressTracker()
    student = StudentProfile("ST_99")
    
    tracker.update_score(student, "Calculus", 45.0)
    tracker.update_score(student, "Physics", 85.0)
    
    assert student.mastery_scores["Calculus"] == 45.0
    assert tracker.get_weakest_topic(student) == "Calculus"
    print("atlas_student_progress_tracker: OK")
    return True

if __name__ == "__main__": self_test()
