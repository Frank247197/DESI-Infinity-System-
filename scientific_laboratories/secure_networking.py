
"""Secure networking configuration validation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class NetworkPolicy:
    require_tls: bool = True
    minimum_tls_version: str = "TLSv1.2"
    verify_certificates: bool = True
    allow_plaintext: bool = False
    connection_timeout: float = 10.0


class SecureNetworking:
    TLS_ORDER = {
        "TLSv1.0": 10,
        "TLSv1.1": 11,
        "TLSv1.2": 12,
        "TLSv1.3": 13
    }

    def __init__(self, policy=None):
        self.policy = policy or NetworkPolicy()
        self.validate_policy()

    def validate_policy(self):
        p = self.policy

        if p.minimum_tls_version not in self.TLS_ORDER:
            raise ValueError("Unsupported TLS version.")

        if p.require_tls and p.allow_plaintext:
            raise ValueError("TLS-required policy cannot allow plaintext.")

        if p.require_tls and self.TLS_ORDER[p.minimum_tls_version] < 12:
            raise ValueError("TLS 1.2 or newer is required.")

        if not p.verify_certificates:
            raise ValueError("Certificate verification must remain enabled.")

        if (
            isinstance(p.connection_timeout, bool)
            or not isinstance(p.connection_timeout, (int, float))
            or p.connection_timeout <= 0
        ):
            raise ValueError("Connection timeout must be positive.")

        return True

    def assess_connection(self, tls_version, certificate_verified):
        if not self.policy.require_tls:
            raise ValueError("This assessment requires TLS.")

        if tls_version not in self.TLS_ORDER:
            return {"approved": False, "reason": "Unknown TLS version."}

        minimum = self.TLS_ORDER[self.policy.minimum_tls_version]

        if self.TLS_ORDER[tls_version] < minimum:
            return {"approved": False, "reason": "TLS version too old."}

        if certificate_verified is not True:
            return {"approved": False, "reason": "Certificate not verified."}

        return {"approved": True, "reason": "Policy requirements satisfied."}
