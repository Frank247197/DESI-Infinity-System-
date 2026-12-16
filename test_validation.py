import pytest
from desi_resource_intelligence.validation import validate_http_url
from desi_resource_intelligence.errors import ValidationError

def test_https_url_accepted():
    assert validate_http_url("https://example.org/data") == "https://example.org/data"

@pytest.mark.parametrize("url", ["http://example.org", "file:///etc/passwd", "https://user:pass@example.org"])
def test_unsafe_url_rejected(url):
    with pytest.raises(ValidationError):
        validate_http_url(url)
