from urllib.parse import urlparse
from .errors import ValidationError

ALLOWED_SCHEMES = {"https"}

def validate_http_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in ALLOWED_SCHEMES or not parsed.netloc:
        raise ValidationError("Only absolute HTTPS URLs are accepted.")
    if parsed.username or parsed.password:
        raise ValidationError("URLs containing embedded credentials are rejected.")
    return url

def require_text(value: str, field: str, limit: int = 500) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{field} must be a non-empty string.")
    if len(value) > limit:
        raise ValidationError(f"{field} exceeds {limit} characters.")
    return value.strip()
