"""Basic ATLAS access control."""

from enum import Enum


class Permission(str, Enum):
    READ = "read"
    WRITE = "write"
    ADMIN = "admin"


class AccessController:
    def __init__(self):
        self.roles = {
            "student": {Permission.READ},
            "researcher": {Permission.READ, Permission.WRITE},
            "administrator": {
                Permission.READ,
                Permission.WRITE,
                Permission.ADMIN,
            },
        }

    def authorize(self, role, permission):
        if role not in self.roles:
            return False

        try:
            permission = Permission(permission)
        except ValueError:
            return False

        return permission in self.roles[role]

    def require(self, role, permission):
        if not self.authorize(role, permission):
            raise PermissionError("Access denied.")
