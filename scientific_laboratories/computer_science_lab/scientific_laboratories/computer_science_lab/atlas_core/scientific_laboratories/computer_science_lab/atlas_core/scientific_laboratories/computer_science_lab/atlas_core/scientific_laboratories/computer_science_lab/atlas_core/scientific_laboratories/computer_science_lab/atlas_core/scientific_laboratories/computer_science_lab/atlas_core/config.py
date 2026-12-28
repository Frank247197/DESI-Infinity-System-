
"""Validated ATLAS core configuration."""

from dataclasses import dataclass
from .errors import ConfigurationError


@dataclass(frozen=True)
class CoreConfig:
    system_name: str = "ATLAS Computer Lab"
    version: str = "1.0.0"
    max_registered_modules: int = 1000
    audit_enabled: bool = True
    safe_mode: bool = True

    def validate(self):
        if not self.system_name.strip():
            raise ConfigurationError("System name is required")

        if self.max_registered_modules < 1:
            raise ConfigurationError(
                "Module limit must be greater than zero"
            )

        return True


def self_test():
    config = CoreConfig()
    assert config.validate()
    print("config: OK")
    return True


if __name__ == "__main__":
    self_test()
