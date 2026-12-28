
"""Secure configuration access without exposing secret values."""

import os


class SecureConfig:
    def __init__(self, prefix="ATLAS_"):
        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string.")

        self.prefix = prefix

    def get_secret(self, name, required=True):
        self._validate_name(name)

        value = os.environ.get(self.prefix + name)

        if required and not value:
            raise RuntimeError(f"Required secret is unavailable: {name}")

        return value

    def has_secret(self, name):
        self._validate_name(name)
        return bool(os.environ.get(self.prefix + name))

    @staticmethod
    def _validate_name(name):
        if not isinstance(name, str) or not name:
            raise ValueError("Secret name must not be empty.")

        if not name.replace("_", "").isalnum():
            raise ValueError("Secret name contains invalid characters.")
