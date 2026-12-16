class ResourceCentreError(Exception):
    """Base exception for resource-centre operations."""

class ValidationError(ResourceCentreError):
    """Input or metadata failed validation."""

class PolicyError(ResourceCentreError):
    """An operation is not allowed by governance policy."""

class IntegrityError(ResourceCentreError):
    """A resource checksum or file-integrity check failed."""

class NotFoundError(ResourceCentreError):
    """A requested resource does not exist in the catalogue."""
