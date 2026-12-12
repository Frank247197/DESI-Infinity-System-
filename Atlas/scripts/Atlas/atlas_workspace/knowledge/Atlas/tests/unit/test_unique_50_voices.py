from atlas_workspace.knowledge.voice_resolver import FacultyVoiceResolver
from scripts.generate_50_voice_map import build_50_voices


def test_all_50_professors_have_distinct_profiles(tmp_path):
    out_file = tmp_path / "faculty_voice_map.json"
    build_50_voices(str(out_file))
    resolver = FacultyVoiceResolver(str(out_file))
    profiles = [
        (r["voice_id"], r["pitch"], r["rate"])
        for r in (resolver.resolve(i) for i in range(1, 51))
    ]
    assert len(profiles) == 50
    assert len(set(profiles)) == 50
