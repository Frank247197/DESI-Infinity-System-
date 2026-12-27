
from urllib.parse import urlsplit

from .errors import ValidationError


def validate_http_url(url: str) -> str:
    """Validate an HTTPS URL and return the original URL."""

    if not isinstance(url, str):
        raise ValidationError("URL must be a string.")

    url = url.strip()

    if not url:
        raise ValidationError("URL cannot be empty.")

    try:
        parsed = urlsplit(url)

        if parsed.scheme != "https":
            raise ValidationError(
                "Only HTTPS URLs are allowed."
            )

        if not parsed.hostname:
            raise ValidationError(
                "URL must contain a valid hostname."
            )

        if parsed.username is not None or parsed.password is not None:
            raise ValidationError(
                "URL credentials are not allowed."
            )

        if parsed.port is not None and not 1 <= parsed.port <= 65535:
            raise ValidationError("Invalid URL port.")

    except ValueError:
        raise ValidationError("Invalid URL.")

    return url

