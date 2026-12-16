from dataclasses import dataclass
from pathlib import Path
import os

@dataclass(frozen=True)
class Settings:
    data_dir: Path = Path(os.getenv("DESI_RESOURCE_HOME", "./data"))
    allow_network: bool = os.getenv("DESI_RESOURCE_ALLOW_NETWORK", "false").lower() == "true"
    max_download_bytes: int = int(os.getenv("DESI_RESOURCE_MAX_DOWNLOAD_MB", "100")) * 1024 * 1024

    @property
    def manifest_path(self) -> Path:
        return self.data_dir / "catalogue" / "resources.json"

    @property
    def storage_path(self) -> Path:
        return self.data_dir / "objects"
