from atlas_workspace.knowledge.voice_resolver import FacultyVoiceResolver


def test_voice_resolver_version():
    resolver = FacultyVoiceResolver()
    assert resolver.version == "v6.2.0"
