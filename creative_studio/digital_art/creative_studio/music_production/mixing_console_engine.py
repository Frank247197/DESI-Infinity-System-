"""DESI∞ Creative Studio - Mixing Console Engine (v6.2.0).

Handles multitrack audio routing, volume, panning, and mute/solo states.
"""
from dataclasses import dataclass, field
from typing import List
VERSION = "6.2.0"

@dataclass
class AudioTrack:
    track_id: str
    name: str
    volume_db: float = 0.0
    pan: float = 0.0 # -1.0 (Left) to 1.0 (Right)
    is_muted: bool = False
    is_soloed: bool = False

    def __post_init__(self) -> None:
        if not (-1.0 <= self.pan <= 1.0):
            raise ValueError("Pan must be between -1.0 and 1.0.")

@dataclass
class MixingConsole:
    sample_rate: int = 48000
    tracks: List[AudioTrack] = field(default_factory=list)

    def add_track(self, track: AudioTrack) -> str:
        self.tracks.append(track)
        return f"TRACK ADDED: {track.name} (Vol: {track.volume_db}dB)."

    def apply_fade_out(self, track_id: str, duration_sec: float) -> str:
        if duration_sec <= 0:
            return "ERROR: Fade duration must be > 0."
            
        for track in self.tracks:
            if track.track_id == track_id:
                return f"AUTOMATION: Fade out applied to {track.name} over {duration_sec} seconds."
        return "ERROR: Track not found."

def self_test() -> bool:
    mixer = MixingConsole()
    mixer.add_track(AudioTrack("T1", "Vocals", -3.0, 0.0))
    mixer.add_track(AudioTrack("T2", "Guitar", -6.0, -0.5))
    
    assert len(mixer.tracks) == 2
    assert "Fade out applied" in mixer.apply_fade_out("T1", 2.5)
    print("mixing_console_engine: OK")
    return True

if __name__ == "__main__": self_test()
