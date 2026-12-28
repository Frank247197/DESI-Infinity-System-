
"""Domain exceptions for DESI Virtual Labs."""


class LabError(Exception):
    """Base exception for laboratory operations."""


class LabNotFoundError(LabError):
    """Raised when a laboratory does not exist."""


class SafetyViolation(LabError):
    """Raised when safety requirements are not satisfied."""


class MeasurementError(LabError):
    """Raised when measurement data is invalid."""


class SessionError(LabError):
    """Raised when a laboratory session is invalid."""
