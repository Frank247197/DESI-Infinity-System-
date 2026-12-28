
"""Central security policy definitions."""

class SecurityPolicy:
    def __init__(self):
        self._rules = {}

    def define(self, action, allowed_roles):
        self._validate_action(action)

        roles = set(allowed_roles)
        if not all(isinstance(role, str) and role.strip() for role in roles):
            raise ValueError("All roles must be non-empty strings.")

        self._rules[action] = roles

    def permits(self, identity, action):
        self._validate_action(action)

        if not getattr(identity, "active", False):
            return False

        allowed_roles = self._rules.get(action, set())
        return bool(set(identity.roles).intersection(allowed_roles))

    def require(self, identity, action):
        if not self.permits(identity, action):
            raise PermissionError(
                f"Identity is not authorized for action: {action}"
            )

    @staticmethod
    def _validate_action(action):
        if not isinstance(action, str) or not action.strip():
            raise ValueError("Action must be a non-empty string.")
