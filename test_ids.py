# File: test_ids.py
"""
DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence
Unit tests for deterministic resource identifier generation.
"""

from dataclasses import dataclass
from enum import Enum
import hashlib
import unittest


class ResourceKind(str, Enum):
    GENOMICS_DATABASE = "genomics_database"
    CLINICAL_DATASET = "clinical_dataset"
    PATHOLOGY_ATLAS = "pathology_atlas"


@dataclass(frozen=True)
class ResourceCandidate:
    title: str
    provider: str
    kind: ResourceKind
    source_url: str
    version: str = "1"


def make_resource_id(candidate: ResourceCandidate) -> str:
    """Generate a deterministic identifier for a resource candidate."""
    payload = "|".join([
        candidate.title.strip(),
        candidate.provider.strip(),
        candidate.kind.value if isinstance(candidate.kind, Enum) else str(candidate.kind),
        candidate.source_url.strip(),
        str(candidate.version).strip(),
    ])
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16].upper()
    return f"ATLAS-{digest}"


class TestResourceIds(unittest.TestCase):
    """Tests for resource ID stability across repeated calls."""

    def test_id_is_stable(self) -> None:
        c = ResourceCandidate(
            "Genome Data",
            "NCBI",
            ResourceKind.GENOMICS_DATABASE,
            source_url="https://example.org/data",
            version="1",
        )
        self.assertEqual(make_resource_id(c), make_resource_id(c))


if __name__ == "__main__":
    unittest.main()
