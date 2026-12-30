"""Atomic JSON storage for research records."""

import json
import os
import re
import tempfile
from pathlib import Path


class ResearchStorage:

    def __init__(self, directory="lab_data"):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _validate_key(key):
        if not isinstance(key, str):
            raise TypeError("Storage key must be text.")

        if not re.fullmatch(r"[A-Za-z0-9_-]{1,100}", key):
            raise ValueError("Invalid storage key.")

    def _path(self, key):
        self._validate_key(key)
        return self.directory / f"{key}.json"

    def save(self, key, data):
        path = self._path(key)

        encoded = json.dumps(
            data,
            ensure_ascii=False,
            indent=2,
            allow_nan=False,
        )

        temporary_path = None

        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.directory,
                delete=False,
            ) as temporary:
                temporary.write(encoded)
                temporary.flush()
                os.fsync(temporary.fileno())
                temporary_path = temporary.name

            os.replace(temporary_path, path)

        finally:
            if temporary_path and os.path.exists(temporary_path):
                os.unlink(temporary_path)

        return str(path)

    def load(self, key):
        path = self._path(key)

        if not path.exists():
            raise FileNotFoundError(key)

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def exists(self, key):
        return self._path(key).is_file()

    def delete(self, key):
        path = self._path(key)

        if path.exists():
            path.unlink()
            return True

        return False

    def health_check(self):
        return self.directory.is_dir()
