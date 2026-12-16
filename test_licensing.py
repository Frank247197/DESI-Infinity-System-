from desi_resource_intelligence.licensing import license_is_recognized, license_warning

def test_known_license_identifier():
    assert license_is_recognized("MIT")
    assert "unknown" in license_warning("unknown").lower()
