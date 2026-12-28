
"""Unified ATLAS security management."""

import secrets

from .credentials import CredentialHasher
from .events import SecurityEventLog
from .identity import IdentityRecord
from .policies import SecurityPolicy
from .rate_limiter import RateLimiter
from .tokens import TokenManager


class SecurityManager:
    def __init__(self, signing_key=None):
        self.credentials = CredentialHasher()
        self.events = SecurityEventLog()
        self.policy = SecurityPolicy()
        self.rate_limiter = RateLimiter()
        self.tokens = TokenManager(signing_key or secrets.token_bytes(32))
        self._identities = {}
        self._credential_store = {}

    def register(self, username, password):
        if username in self._identities:
            raise ValueError("Identity already exists.")

        identity = IdentityRecord(username=username)
        credential = self.credentials.hash_password(password)

        self._identities[username] = identity
        self._credential_store[username] = credential

        self.events.record("identity_registered", username)
        return identity

    def authenticate(self, username, password):
        if not self.rate_limiter.allow(str(username)):
            self.events.record("authentication_rate_limited", str(username))
            raise PermissionError("Authentication rate limit exceeded.")

        identity = self._identities.get(username)
        credential = self._credential_store.get(username)

        if identity is None or credential is None or not identity.active:
            self.events.record("authentication_failed", str(username))
            raise PermissionError("Authentication failed.")

        if not self.credentials.verify_password(password, credential):
            self.events.record("authentication_failed", str(username))
            raise PermissionError("Authentication failed.")

        token = self.tokens.issue(identity.identity_id)
        self.events.record("authentication_succeeded", username)

        return token

    def authorize(self, token, action):
        payload = self.tokens.verify(token)

        identity = next(
            (
                item for item in self._identities.values()
                if item.identity_id == payload["sub"]
            ),
            None,
        )

        if identity is None:
            raise PermissionError("Unknown identity.")

        self.policy.require(identity, action)
        self.events.record("authorization_succeeded", identity.username, {
            "action": action
        })

        return identity

    def deactivate(self, username):
        identity = self._identities.get(username)

        if identity is None:
            raise KeyError("Identity not found.")

        identity.deactivate()
        self.events.record("identity_deactivated", username)
