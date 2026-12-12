import sys
from atlas_workspace.knowledge.tts_synthesizer import AtlasTTSSynthesizer
from atlas_workspace.knowledge.voice_resolver import FacultyVoiceResolver


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: python Atlas/scripts/speak_professor.py <prof_id> '<text>'")
        return
    prof_id = int(sys.argv[1])
    text = sys.argv[2]
    profile = FacultyVoiceResolver().resolve(prof_id)
    synth = AtlasTTSSynthesizer()
    audio_path = synth.synthesize(
        text=text,
        voice_id=str(profile["voice_id"]),
        filename=f"prof_{prof_id:02d}.mp3",
        rate=str(profile["rate"]),
        pitch=str(profile["pitch"]),
    )
    print(f"Saved {audio_path} using {profile['voice_id']} ({profile['rate']}, {profile['pitch']})")


if __name__ == "__main__":
    main()
