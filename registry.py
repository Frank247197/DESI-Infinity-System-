import json
from pathlib import Path
from .errors import NotFoundError
from .models import ResourceCandidate, ResourceRecord, ReviewStatus
from .ids import make_resource_id
from .validation import require_text

class ResourceRegistry:
    def __init__(self, manifest_path: str | Path):
        self.path = Path(manifest_path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write([])

    def _read(self):
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"Manifest is not valid JSON: {self.path}") from exc

    def _write(self, rows):
        temp = self.path.with_suffix(self.path.suffix + ".tmp")
        temp.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
        temp.replace(self.path)

    def list(self) -> list[ResourceRecord]:
        return [ResourceRecord.from_dict(row) for row in self._read()]

    def get(self, resource_id: str) -> ResourceRecord:
        for record in self.list():
            if record.resource_id == resource_id:
                return record
        raise NotFoundError(resource_id)

    def register(self, candidate: ResourceCandidate) -> ResourceRecord:
        require_text(candidate.title, "title")
        require_text(candidate.source, "source")
        resource_id = make_resource_id(candidate)
        existing = {r.resource_id for r in self.list()}
        if resource_id in existing:
            return self.get(resource_id)
        record = ResourceRecord(
            resource_id=resource_id, title=candidate.title.strip(),
            source=candidate.source.strip(), kind=candidate.kind.value,
            description=candidate.description, source_url=candidate.source_url,
            license_id=candidate.license_id, version=candidate.version,
            status=ReviewStatus.NEEDS_REVIEW.value, metadata=candidate.metadata
        )
        rows = self._read()
        rows.append(record.to_dict())
        self._write(rows)
        return record

    def update(self, record: ResourceRecord) -> None:
        rows = self._read()
        for index, row in enumerate(rows):
            if row["resource_id"] == record.resource_id:
                rows[index] = record.to_dict()
                self._write(rows)
                return
        raise NotFoundError(record.resource_id)

    def remove(self, resource_id: str) -> None:
        rows = self._read()
        kept = [row for row in rows if row["resource_id"] != resource_id]
        if len(kept) == len(rows):
            raise NotFoundError(resource_id)
        self._write(kept)
