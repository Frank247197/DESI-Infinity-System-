
"""Atomic JSON-backed persistent storage."""

import json
import os
import tempfile
from pathlib import Path
from threading import RLock


class PersistentStore:
    def __init__(self, directory):
        self.directory = Path(directory).resolve()
        self.directory.mkdir(parents=True, exist_ok=True)
        self._lock = RLock()

    def _path(self, key):
        if not isinstance(key, str) or not key.strip():
            raise ValueError("Storage key must be a non-empty string.")

        if Path(key).name != key or key in {".", ".."}:
            raise ValueError("Storage key must be a simple filename.")

        return self.directory / f"{key}.json"

    def save(self, key, data):
        target = self._path(key)

        with self._lock:
            fd, temporary = tempfile.mkstemp(
                prefix=".atlas-", suffix=".tmp", dir=self.directory
            )

            try:
                with os.fdopen(fd, "w", encoding="utf-8") as stream:
                    json.dump(
                        data, stream, ensure_ascii=False,
                        indent=2, allow_nan=False
                    )
                    stream.flush()
                    os.fsync(stream.fileno())

                os.replace(temporary, target)

            except Exception:
                try:
                    os.unlink(temporary)
                except FileNotFoundError:
                    pass
                raise

        return target

    def load(self, key, default=None):
        target = self._path(key)

        with self._lock:
            if not target.exists():
                return default

            with target.open("r", encoding="utf-8") as stream:
                return json.load(stream)

    def delete(self, key):
        target = self._path(key)

        with self._lock:
            if target.exists():
                target.unlink()
                return True

        return False
