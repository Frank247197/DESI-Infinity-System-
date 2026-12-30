
"""Dataset integrity verification using chunk hashes and Merkle roots."""

import hashlib
from pathlib import Path


class DataIntegrity:
    def __init__(self, chunk_size=1024 * 1024):
        if (
            isinstance(chunk_size, bool)
            or not isinstance(chunk_size, int)
            or chunk_size < 1
        ):
            raise ValueError("Chunk size must be a positive integer.")

        self.chunk_size = chunk_size

    @staticmethod
    def _hash(data):
        return hashlib.sha256(data).hexdigest()

    def file_chunks(self, path):
        path = Path(path)
        if not path.is_file():
            raise FileNotFoundError("Dataset file not found.")

        hashes = []
        with path.open("rb") as stream:
            while True:
                chunk = stream.read(self.chunk_size)
                if not chunk:
                    break
                hashes.append(self._hash(chunk))

        if not hashes:
            hashes.append(self._hash(b""))

        return hashes

    def merkle_root(self, hashes):
        if not hashes:
            raise ValueError("At least one hash is required.")

        level = list(hashes)

        for value in level:
            if (
                not isinstance(value, str)
                or len(value) != 64
                or any(c not in "0123456789abcdef" for c in value)
            ):
                raise ValueError("Invalid SHA-256 hash.")

        while len(level) > 1:
            if len(level) % 2:
                level.append(level[-1])

            level = [
                self._hash((level[i] + level[i + 1]).encode("ascii"))
                for i in range(0, len(level), 2)
            ]

        return level[0]

    def fingerprint(self, path):
        chunks = self.file_chunks(path)
        return {
            "chunk_count": len(chunks),
            "chunk_hashes": chunks,
            "merkle_root": self.merkle_root(chunks)
        }

    def verify(self, path, expected_root):
        actual = self.fingerprint(path)["merkle_root"]
        return actual == expected_root
