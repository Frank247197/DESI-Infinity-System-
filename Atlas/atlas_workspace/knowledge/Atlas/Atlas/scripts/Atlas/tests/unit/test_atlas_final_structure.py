from app_main import health


def test_atlas_v6_2_0_health_endpoint():
    res = health()
    assert res["ai"] == "Atlas"
    assert res["version"] == "v6.2.0"
    assert res["total_faculty"] == 104
    assert res["cloth_rumple_ratio"] == 0.21
