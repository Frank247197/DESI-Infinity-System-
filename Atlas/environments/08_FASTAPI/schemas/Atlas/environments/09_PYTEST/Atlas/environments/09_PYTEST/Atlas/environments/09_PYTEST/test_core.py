def test_atlas_metadata(atlas_meta):
    assert atlas_meta["ai"] == "Atlas"
    assert atlas_meta["version"] == "v6.2.0"
