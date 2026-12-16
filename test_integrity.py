import pytest
from desi_resource_intelligence.integrity import sha256_file, verify_sha256
from desi_resource_intelligence.errors import IntegrityError

def test_checksum_and_verification(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text("DESI infinity")
    digest = sha256_file(path)
    assert len(digest) == 64
    assert verify_sha256(path, digest)

def test_wrong_checksum_fails(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text("data")
    with pytest.raises(IntegrityError):
        verify_sha256(path, "0" * 64)
