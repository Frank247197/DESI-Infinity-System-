import hashlib
from pathlib import Path
from .errors import IntegrityError

def sha256_file(path: str | Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()

def verify_sha256(path: str | Path, expected: str) -> bool:
    actual = sha256_file(path)
    if actual.lower() != expected.lower():
        raise IntegrityError(f"SHA-256 mismatch for {path}")
    return True
