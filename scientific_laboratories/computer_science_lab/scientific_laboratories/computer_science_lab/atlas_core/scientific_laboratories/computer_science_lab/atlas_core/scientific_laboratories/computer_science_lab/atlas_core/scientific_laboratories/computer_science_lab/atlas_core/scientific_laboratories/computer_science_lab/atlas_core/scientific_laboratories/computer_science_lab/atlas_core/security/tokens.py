
"""Signed, time-limited security tokens."""

import base64
import hashlib
import hmac
import json
import secrets
import time


class TokenManager:
    def __init__(self, signing_key):
        if not isinstance(signing_key, bytes) or len(signing_key) < 32:
            raise ValueError("Signing key must contain at least 32 bytes.")

        self._key = signing_key

    def issue(self, subject, lifetime=900):
        if not isinstance(subject, str) or not subject.strip():
            raise ValueError("Token subject is required.")

        if not isinstance(lifetime, int) or not 1 <= lifetime <= 86400:
            raise ValueError("Lifetime must be between 1 and 86400 seconds.")

        payload = {
            "sub": subject,
            "iat": int(time.time()),
            "exp": int(time.time()) + lifetime,
            "jti": secrets.token_hex(16),
        }

        raw = json.dumps(
            payload, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")

        body = base64.urlsafe_b64encode(raw).decode("ascii").rstrip("=")
        signature = self._sign(body.encode("ascii"))

        return f"{body}.{signature}"

    def verify(self, token):
        if not isinstance(token, str) or token.count(".") != 1:
            raise ValueError("Malformed token.")

        body, signature = token.split(".", 1)
        expected = self._sign(body.encode("ascii"))

        if not hmac.compare_digest(signature, expected):
            raise PermissionError("Invalid token signature.")

        try:
            padded = body + "=" * (-len(body) % 4)
            payload = json.loads(
                base64.urlsafe_b64decode(padded.encode("ascii"))
            )
        except Exception as error:
            raise ValueError("Invalid token payload.") from error

        if not isinstance(payload, dict):
            raise ValueError("Invalid token structure.")

        if not isinstance(payload.get("exp"), int):
            raise ValueError("Invalid token expiry.")

        if payload["exp"] <= int(time.time()):
            raise PermissionError("Token has expired.")

        return payload

    def _sign(self, message):
        digest = hmac.new(self._key, message, hashlib.sha256).digest()
        return base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")
