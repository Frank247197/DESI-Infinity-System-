"""Execution policy for isolated research environments.

This module defines policy only. It does not create an OS sandbox.
Actual isolation must be enforced by a separate runtime/container layer.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class SandboxPolicy:
    network_enabled: bool = False
    filesystem_write_enabled: bool = False
    host_access_enabled: bool = False
    maximum_runtime_seconds: int = 30
    maximum_memory_mb: int = 512

    def validate(self):
        if self.maximum_runtime_seconds <= 0:
            raise ValueError("Runtime limit must be positive.")

        if self.maximum_memory_mb <= 0:
            raise ValueError("Memory limit must be positive.")

        if self.host_access_enabled:
            raise ValueError("Unrestricted host access is prohibited.")

        return True

    def permissions(self):
        return {
            "network": self.network_enabled,
            "filesystem_write": self.filesystem_write_enabled,
            "host_access": self.host_access_enabled,
            "runtime_seconds": self.maximum_runtime_seconds,
            "memory_mb": self.maximum_memory_mb,
        }


DEFAULT_SANDBOX_POLICY = SandboxPolicy()
DEFAULT_SANDBOX_POLICY.validate()
