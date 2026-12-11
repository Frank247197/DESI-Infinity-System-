import os


def verify_api_key(token: str | None) -> bool:
    expected = os.getenv("ATLAS_API_KEY", "")
    return bool(expected) and token == expected
