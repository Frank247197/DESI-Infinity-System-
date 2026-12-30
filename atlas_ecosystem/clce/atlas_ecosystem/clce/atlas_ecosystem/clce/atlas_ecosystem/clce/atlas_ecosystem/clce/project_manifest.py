"""Project manifest describing transferable research resources."""

from dataclasses import dataclass, field, asdict
from typing import Any
import json


@dataclass
class ProjectManifest:
    project_id: str
    project_name: str
    origin_lab: str
    current_lab: str
    files: list[str] = field(default_factory=list)
    datasets: list[str] = field(default_factory=list)
    models: list[str] = field(default_factory=list)
    experiments: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
    schema_version: str = "1.0"

    def validate(self) -> bool:
        return bool(
            self.project_id
            and self.project_name
            and self.origin_lab
            and self.current_lab
            and self.schema_version
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_json(self) -> str:
        if not self.validate():
            raise ValueError("Cannot export an invalid project manifest.")
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)

    @classmethod
    def from_json(cls, content: str) -> "ProjectManifest":
        data = json.loads(content)
        manifest = cls(**data)
        if not manifest.validate():
            raise ValueError("Imported manifest failed validation.")
        return manifest
