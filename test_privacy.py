import pytest
from desi_resource_intelligence.security.privacy import detect_sensitive_metadata, assert_no_obvious_identifiers

def test_detects_sensitive_metadata():
    assert detect_sensitive_metadata({"patient_name": "Example"}) == ["patient_name"]

def test_sensitive_metadata_is_rejected():
    with pytest.raises(ValueError):
        assert_no_obvious_identifiers({"medical_record_number": "123"})
