
"""Atomic JSON storage backend for CLCE."""

import json
import os
from pathlib import Path
from threading import RLock
from typing import Any


class StorageBackend:
    def __init__(self, root: str = "atlas_data/clce"):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self._lock = RLock()

    def _path(self, key: str) -> Path:
        if not key or Path(key).name != key:
            raise ValueError("Invalid storage key.")

        path = (self.root / f"{key}.json").resolve()
        if path.parent != self.root:
            raise ValueError("Storage path is not permitted.")
        return path

    def save(self, key: str, data: Any) -> None:
        path = self._path(key)
        temporary = path.with_suffix(".tmp")

        with self._lock:
            try:
                with temporary.open("w", encoding="utf-8") as file:
                    json.dump(data, file, indent=2, sort_keys=True)
                    file.flush()
                    os.fsync(file.fileno())
                os.replace(temporary, path)
            finally:
                if temporary.exists():
                    temporary.unlink()

    def load(self, key: str) -> Any:
        path = self._path(key)
        with self._lock:
            if not path.exists():
                return None
            with path.open("r", encoding="utf-8") as file:
                return json.load(file)

    def delete(self, key: str) -> bool:
        path = self._path(key)
        with self._lock:
            if not path.exists():
                return False
            path.unlink()
            return True

    def exists(self, key: str) -> bool:
        return self._path(key).is_file()
