
"""Central error definitions for ATLAS Computer Lab."""


class ATLASCoreError(Exception):
    """Base exception for ATLAS core operations."""


class RegistrationError(ATLASCoreError):
    """Raised when module registration fails."""


class ConfigurationError(ATLASCoreError):
    """Raised when configuration is invalid."""


class WorkspaceError(ATLASCoreError):
    """Raised when workspace operations fail."""


class SecurityPolicyError(ATLASCoreError):
    """Raised when an operation violates system policy."""


class ModuleNotFoundError(ATLASCoreError):
    """Raised when a requested module is unavailable."""
