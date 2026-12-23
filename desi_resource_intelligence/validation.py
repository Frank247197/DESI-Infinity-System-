from .errors import ValidationError

def validate_http_url(url: str) -> bool:
    if not isinstance(url, str):
        raise ValidationError("URL must be a string.")
    if not url.strip():
        raise ValidationError("URL cannot be empty.")
    return url.startswith("http://") or url.startswith("https://")
