"""DESI Infinity System - ATLAS Avatar Kinesics Engine (v6.2.0).

This engine controls the 3D body language, whiteboard interactions, 
and physical movements of the ATLAS virtual specialist.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class KinesicsCommand:
    animation: str # e.g., "idle", "sit", "stand", "point", "draw_diagram"
    facial_expression: str # e.g., "neutral", "empathetic", "serious"
    speech_pacing: str # "normal", "slow"

class AvatarKinesicsEngine:
    def __init__(self) -> None:
        self.current_state = "idle"

    def generate_movement(self, context: str, is_complex_topic: bool) -> KinesicsCommand:
        """Translates AI text context into 3D body movements."""
        
        context_lower = context.lower()
        
        # Empathy Mode (Bad news delivery)
        if "sorry" in context_lower or "diagnosis" in context_lower or "complication" in context_lower:
            return KinesicsCommand(
                animation="lean_forward",
                facial_expression="empathetic",
                speech_pacing="slow"
            )
            
        # Teaching Mode (Whiteboard & Anatomy)
        if is_complex_topic or "how it works" in context_lower:
            return KinesicsCommand(
                animation="walk_to_whiteboard_and_point",
                facial_expression="serious",
                speech_pacing="normal"
            )
            
        # Casual Check-in Mode
        if "hello" in context_lower or "how are you" in context_lower:
            return KinesicsCommand(
                animation="wave_hand_and_sit",
                facial_expression="smiling",
                speech_pacing="normal"
            )
            
        return KinesicsCommand(animation="stand_idle", facial_expression="neutral", speech_pacing="normal")

def self_test() -> bool:
    engine = AvatarKinesicsEngine()
    
    # Test Empathy Mode
    cmd1 = engine.generate_movement("I am sorry, but the test results show a complication.", is_complex_topic=False)
    assert cmd1.animation == "lean_forward"
    assert cmd1.facial_expression == "empathetic"
    
    # Test Teaching Mode
    cmd2 = engine.generate_movement("Let me explain how the heart works.", is_complex_topic=True)
    assert cmd2.animation == "walk_to_whiteboard_and_point"
    
    print("atlas_avatar_kinesics_engine: OK")
    return True

if __name__ == "__main__": self_test()
