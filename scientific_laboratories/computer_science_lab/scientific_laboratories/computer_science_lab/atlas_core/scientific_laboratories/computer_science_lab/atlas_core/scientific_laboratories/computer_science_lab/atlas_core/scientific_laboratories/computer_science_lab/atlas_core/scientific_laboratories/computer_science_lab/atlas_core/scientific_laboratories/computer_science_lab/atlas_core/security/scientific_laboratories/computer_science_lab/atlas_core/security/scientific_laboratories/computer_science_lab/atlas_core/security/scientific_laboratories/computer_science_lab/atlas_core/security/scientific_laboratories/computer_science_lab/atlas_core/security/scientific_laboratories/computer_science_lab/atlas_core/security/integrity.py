
"""File integrity verification."""

import hashlib
import hmac
from pathlib import Path


class IntegrityChecker:
    @staticmethod
    def hash_file(file_path, algorithm="sha256"):
        if algorithm not in hashlib.algorithms_guaranteed:
            raise ValueError("Unsupported hashing algorithm.")

        path = Path(file_path)
        if not path.is_file():
            raise FileNotFoundError(path)

        digest = hashlib.new(algorithm)

        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)

        return digest.hexdigest()

    @classmethod
    def verify_file(cls, file_path, expected_hash, algorithm="sha256"):
        if not isinstance(expected_hash, str):
            raise TypeError("Expected hash must be a string.")

        actual = cls.hash_file(file_path, algorithm)
        return hmac.compare_digest(actual.lower(), expected_hash.lower())
