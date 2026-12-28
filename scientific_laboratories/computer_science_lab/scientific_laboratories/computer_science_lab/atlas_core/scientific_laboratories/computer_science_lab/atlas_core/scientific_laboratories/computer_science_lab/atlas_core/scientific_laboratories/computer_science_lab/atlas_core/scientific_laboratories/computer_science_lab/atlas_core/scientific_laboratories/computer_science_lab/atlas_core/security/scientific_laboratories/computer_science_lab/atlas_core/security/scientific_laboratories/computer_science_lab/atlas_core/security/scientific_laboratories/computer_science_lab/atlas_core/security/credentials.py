
"""Password hashing and verification."""

import hashlib
import hmac
import os


class CredentialHasher:
    ITERATIONS = 600_000
    SALT_SIZE = 16
    KEY_SIZE = 32

    @classmethod
    def hash_password(cls, password):
        cls._validate(password)

        salt = os.urandom(cls.SALT_SIZE)
        digest = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            cls.ITERATIONS,
            dklen=cls.KEY_SIZE,
        )

        return {
            "algorithm": "pbkdf2_sha256",
            "iterations": cls.ITERATIONS,
            "salt": salt.hex(),
            "digest": digest.hex(),
        }

    @classmethod
    def verify_password(cls, password, stored):
        cls._validate(password)

        if not isinstance(stored, dict):
            raise TypeError("Stored credential must be a dictionary.")

        if stored.get("algorithm") != "pbkdf2_sha256":
            raise ValueError("Unsupported password hashing algorithm.")

        iterations = stored.get("iterations")
        if not isinstance(iterations, int) or not 100_000 <= iterations <= 2_000_000:
            raise ValueError("Invalid hashing iteration count.")

        try:
            salt = bytes.fromhex(stored["salt"])
            expected = bytes.fromhex(stored["digest"])
        except (KeyError, ValueError, TypeError) as error:
            raise ValueError("Malformed stored credential.") from error

        actual = hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"),
            salt, iterations, dklen=len(expected)
        )

        return hmac.compare_digest(actual, expected)

    @staticmethod
    def _validate(password):
        if not isinstance(password, str) or len(password) < 12:
            raise ValueError("Password must contain at least 12 characters.")
