from pathlib import Path
from .errors import ValidationError

def safe_join(root: str | Path, relative: str) -> Path:
    base = Path(root).resolve()
    candidate = (base / relative).resolve()
    if candidate != base and base not in candidate.parents:
        raise ValidationError("Path escapes the configured resource directory.")
    return candidate
