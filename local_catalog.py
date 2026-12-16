import json
from pathlib import Path
from .base import DiscoveryProvider
from .types import DiscoveryQuery
from ..models import ResourceCandidate, ResourceKind

class LocalCatalogProvider(DiscoveryProvider):
    name = "local-json"
    def __init__(self, path: str | Path):
        self.path = Path(path)
    def search(self, query: DiscoveryQuery) -> list[ResourceCandidate]:
        if not self.path.exists():
            return []
        rows = json.loads(self.path.read_text(encoding="utf-8"))
        terms = query.text.casefold().split()
        found = []
        for row in rows:
            haystack = (row.get("title", "") + " " + row.get("description", "")).casefold()
            if all(term in haystack for term in terms):
                kind = ResourceKind(row.get("kind", "scientific_dataset"))
                found.append(ResourceCandidate(
                    title=row["title"], source=row.get("source", "local-catalog"),
                    kind=kind, description=row.get("description", ""),
                    source_url=row.get("source_url", ""),
                    license_id=row.get("license_id", "unknown"),
                    version=row.get("version", "unknown"), metadata=row.get("metadata", {})
                ))
            if len(found) >= max(1, query.limit):
                break
        return found
