"""DESI∞ Creative Studio - Animation Engine (v6.2.0).

Handles 2D/3D keyframes, interpolation, and character rigging state.
"""
from dataclasses import dataclass, field
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class Keyframe:
    time_sec: float
    property_name: str
    value: float # e.g., X position, Opacity, Rotation

@dataclass
class AnimationTrack:
    track_id: str
    target_object: str
    keyframes: List[Keyframe] = field(default_factory=list)

    def add_keyframe(self, keyframe: Keyframe) -> str:
        self.keyframes.append(keyframe)
        self.keyframes.sort(key=lambda k: k.time_sec)
        return f"KEYFRAME ADDED: {keyframe.property_name} at {keyframe.time_sec}s."

    def evaluate_at_time(self, time_sec: float, property_name: str) -> float:
        """Calculates the interpolated value at a specific time."""
        prop_frames = [k for k in self.keyframes if k.property_name == property_name]
        if not prop_frames:
            return 0.0
            
        # If time is before the first or after the last frame
        if time_sec <= prop_frames[0].time_sec:
            return prop_frames[0].value
        if time_sec >= prop_frames[-1].time_sec:
            return prop_frames[-1].value

        # Linear interpolation between two frames
        for i in range(len(prop_frames) - 1):
            k1, k2 = prop_frames[i], prop_frames[i+1]
            if k1.time_sec <= time_sec <= k2.time_sec:
                # Calculate t (0.0 to 1.0)
                t = (time_sec - k1.time_sec) / (k2.time_sec - k1.time_sec)
                return k1.value + (k2.value - k1.value) * t
        return 0.0

def self_test() -> bool:
    track = AnimationTrack("T1", "Character")
    track.add_keyframe(Keyframe(0.0, "X_Position", 0.0))
    track.add_keyframe(Keyframe(2.0, "X_Position", 100.0))
    
    # At 1.0s, the X position should be exactly halfway (50.0)
    assert track.evaluate_at_time(1.0, "X_Position") == 50.0
    print("animation_engine: OK")
    return True

if __name__ == "__main__": self_test()
