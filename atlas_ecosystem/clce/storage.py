"""Persistent JSON storage for ATLAS."""

import json
import os
from pathlib import Path
from threading import RLock


class Storage:
    def __init__(self, root="atlas_data"):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.lock = RLock()

    def _path(self, key):
        if not isinstance(key, str) or not key:
            raise ValueError("Invalid storage key.")

        if Path(key).name != key or key in {".", ".."}:
            raise ValueError("Unsafe storage key.")

        return self.root / f"{key}.json"

    def save(self, key, data):
        path = self._path(key)
        temporary = path.with_suffix(".tmp")

        with self.lock:
            try:
                with open(temporary, "w", encoding="utf-8") as file:
                    json.dump(data, file, indent=2)
                    file.flush()
                    os.fsync(file.fileno())

                os.replace(temporary, path)
            finally:
                if temporary.exists():
                    temporary.unlink()

        return True

    def load(self, key, default=None):
        path = self._path(key)

        with self.lock:
            if not path.exists():
                return default

            with open(path, encoding="utf-8") as file:
                return json.load(file)

    def delete(self, key):
        path = self._path(key)

        with self.lock:
            if path.exists():
                path.unlink()
                return True

        return False
