# File: validation.py
"""
DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence
Input and URL validation utilities for repository and research resources.
"""

from urllib.parse import urlparse

try:
    from .errors import ValidationError  # type: ignore[import-not-found]
except ImportError:
    class ValidationError(ValueError):
        """Raised when an input or URL fails validation."""


ALLOWED_SCHEMES = {"https"}


def validate_http_url(url: str) -> str:
    """Validate and return a safe absolute HTTPS URL."""
    parsed = urlparse(url)
    if parsed.scheme not in ALLOWED_SCHEMES or not parsed.netloc:
        raise ValidationError("Only absolute HTTPS URLs are accepted.")
    if parsed.username or parsed.password:
        raise ValidationError("URLs containing embedded credentials are rejected.")
    return url


def require_text(value: str, field: str, limit: int = 500) -> str:
    """Validate a required non-empty text field within a maximum length."""
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{field} must be a non-empty string.")
    if len(value) > limit:
        raise ValidationError(f"{field} exceeds {limit} characters.")
    return value.strip()
