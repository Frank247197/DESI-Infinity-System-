from pathlib import Path
from .paths import safe_join
from .integrity import sha256_file
from .policy import GovernancePolicy
from .models import ResourceRecord
from .registry import ResourceRegistry

class LocalStorage:
    def __init__(self, root: str | Path):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    def inspect_and_register_file(self, source_path: str | Path, relative_target: str,
                                 record: ResourceRecord, registry: ResourceRegistry,
                                 policy: GovernancePolicy) -> ResourceRecord:
        policy.approve_for_use(record)
        source = Path(source_path).resolve()
        if not source.is_file():
            raise FileNotFoundError(source)
        if source.stat().st_size > policy.max_download_bytes:
            raise ValueError("File exceeds configured maximum size.")
        target = safe_join(self.root, relative_target)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source.read_bytes())
        record.local_path = str(target.relative_to(self.root))
        record.sha256 = sha256_file(target)
        record.size_bytes = target.stat().st_size
        registry.update(record)
        return record
