from pathlib import Path
import json

BASE_VOICES = [
    "en-US-AvaNeural", "en-US-AndrewNeural", "en-US-AriaNeural", "en-US-GuyNeural",
    "en-US-JennyNeural", "en-US-ChristopherNeural", "en-US-EmmaNeural", "en-US-EricNeural",
    "en-US-MichelleNeural", "en-US-RogerNeural", "en-US-SteffanNeural", "en-US-AnaNeural",
    "en-GB-SoniaNeural", "en-GB-RyanNeural", "en-GB-LibbyNeural", "en-GB-ThomasNeural",
    "en-GB-MaisieNeural", "en-AU-NatashaNeural", "en-AU-WilliamMultilingualNeural", "en-IE-EmilyNeural",
]


def build_50_voices(out_path: str = "Atlas/atlas_workspace/knowledge/faculty_voice_map.json") -> None:
    voices = {}
    for prof_id in range(1, 51):
        voice_id = BASE_VOICES[(prof_id - 1) % len(BASE_VOICES)]
        pitch_hz = ((prof_id % 7) - 3) * 3
        rate_pct = ((prof_id % 5) - 2) * 3
        voices[str(prof_id)] = {
            "voice_id": voice_id,
            "pitch": f"{pitch_hz:+d}Hz",
            "rate": f"{rate_pct:+d}%",
        }
    payload = {"ai": "Atlas", "version": "v6.2.0", "default_engine": "edge-tts", "voices": voices}
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(payload, indent=2), encoding="utf-8")


if __name__ == "__main__":
    build_50_voices()
