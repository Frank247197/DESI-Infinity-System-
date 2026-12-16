import pytest
from desi_resource_intelligence.paths import safe_join
from desi_resource_intelligence.errors import ValidationError

def test_safe_join_stays_inside_root(tmp_path):
    assert safe_join(tmp_path, "objects/a.bin").parent == (tmp_path / "objects").resolve()

def test_safe_join_rejects_traversal(tmp_path):
    with pytest.raises(ValidationError):
        safe_join(tmp_path, "../escape.txt")
