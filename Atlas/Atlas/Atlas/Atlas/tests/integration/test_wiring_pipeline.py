from wiring_pipeline import AtlasWiringPipeline


def test_wiring_pipeline_end_to_end():
    pipe = AtlasWiringPipeline()
    res = pipe.run_task("Test prompt for Atlas v6.2.0")
    assert res["ai"] == "Atlas"
    assert res["version"] == "v6.2.0"
    assert res["evaluation"]["passed"] is True
