"""DESI Resource Intelligence compatibility package."""

from ..errors import ValidationError
from ..validation import validate_http_url

__all__ = [
    "ValidationError",
    "validate_http_url",
]

