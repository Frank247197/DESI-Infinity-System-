from desi_master_core import AI_NAME, VERSION, AtlasCore


def test_atlas_core_status():
    core = AtlasCore()
    assert core.ai_name == AI_NAME
    assert core.version == VERSION
