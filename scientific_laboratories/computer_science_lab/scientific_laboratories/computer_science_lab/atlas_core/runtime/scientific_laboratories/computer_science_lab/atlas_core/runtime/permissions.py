
"""Native permission management for ATLAS runtime operations."""

from threading import RLock


class PermissionManager:
    def __init__(self):
        self._permissions = {}
        self._lock = RLock()

    def grant(self, identity, permission):
        self._check(identity, permission)

        with self._lock:
            self._permissions.setdefault(identity, set()).add(permission)

    def revoke(self, identity, permission):
        with self._lock:
            self._permissions.get(identity, set()).discard(permission)

    def has_permission(self, identity, permission):
        with self._lock:
            return permission in self._permissions.get(identity, set())

    def require(self, identity, permission):
        if not self.has_permission(identity, permission):
            raise PermissionError(
                f"{identity!r} lacks permission {permission!r}"
            )

    @staticmethod
    def _check(identity, permission):
        if not isinstance(identity, str) or not identity.strip():
            raise ValueError("Identity must be a non-empty string.")
        if not isinstance(permission, str) or not permission.strip():
            raise ValueError("Permission must be a non-empty string.")
