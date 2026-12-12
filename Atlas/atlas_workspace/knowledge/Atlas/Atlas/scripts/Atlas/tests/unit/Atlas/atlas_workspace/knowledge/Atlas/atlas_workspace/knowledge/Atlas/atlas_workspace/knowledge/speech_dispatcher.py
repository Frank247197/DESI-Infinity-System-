from atlas_workspace.knowledge.voice_resolver import FacultyVoiceResolver


class SpeechDispatcher:
    def __init__(self):
        self.version = "v6.2.0"
        self.resolver = FacultyVoiceResolver()

    def build_speech_job(self, prof_id: int, text: str) -> dict[str, object]:
        voice = self.resolver.resolve(prof_id)
        return {
            "ai": "Atlas",
            "version": self.version,
            "prof_id": prof_id,
            "voice_id": voice["voice_id"],
            "engine": voice["engine"],
            "text": text,
        }
