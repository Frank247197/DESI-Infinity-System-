"""Central configuration for the Computer Science Laboratory."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class LabConfig:
    name: str = "DESI Computer Science Laboratory"
    version: str = "1.0.0"
    audit_enabled: bool = True
    strict_validation: bool = True
    sandbox_required: bool = True
    max_input_bytes: int = 5_000_000
    max_execution_seconds: int = 30
    data_directory: Path = Path("lab_data")
    audit_directory: Path = Path("lab_audit")

    def validate(self):
        if self.max_input_bytes <= 0:
            raise ValueError("Input limit must be positive.")
        if self.max_execution_seconds <= 0:
            raise ValueError("Execution limit must be positive.")
        return True


DEFAULT_CONFIG = LabConfig()
DEFAULT_CONFIG.validate()
