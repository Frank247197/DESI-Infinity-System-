
"""Threat intelligence collection and indicator normalisation."""

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import hashlib
import ipaddress
import json
import re


@dataclass(frozen=True)
class ThreatIndicator:
    indicator: str
    indicator_type: str
    source: str
    confidence: float
    observed_at: str
    fingerprint: str


class ThreatIntelligence:
    TYPES = {"ipv4", "ipv6", "domain", "sha256"}

    def normalise(self, value, kind):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Indicator must be non-empty text.")

        value = value.strip().lower()

        if kind in {"ipv4", "ipv6"}:
            address = ipaddress.ip_address(value)
            if (kind == "ipv4") != (address.version == 4):
                raise ValueError("IP version does not match indicator type.")
            return str(address)

        if kind == "domain":
            if len(value) > 253 or not re.fullmatch(
                r"(?=.{1,253}$)([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}",
                value
            ):
                raise ValueError("Invalid domain indicator.")
            return value

        if kind == "sha256":
            if not re.fullmatch(r"[0-9a-f]{64}", value):
                raise ValueError("SHA-256 must contain 64 hexadecimal characters.")
            return value

        raise ValueError("Unsupported indicator type.")

    def register(self, value, kind, source, confidence):
        if not isinstance(source, str) or not source.strip():
            raise ValueError("Source is required.")
        if isinstance(confidence, bool) or not isinstance(confidence, (int, float)):
            raise ValueError("Confidence must be numeric.")
        if not 0 <= confidence <= 1:
            raise ValueError("Confidence must be between 0 and 1.")

        indicator = self.normalise(value, kind)
        payload = f"{kind}|{indicator}|{source.strip()}"
        fingerprint = hashlib.sha256(payload.encode()).hexdigest()

        return ThreatIndicator(
            indicator=indicator,
            indicator_type=kind,
            source=source.strip(),
            confidence=float(confidence),
            observed_at=datetime.now(timezone.utc).isoformat(),
            fingerprint=fingerprint
        )

    def export_json(self, indicators):
        return json.dumps(
            [asdict(item) for item in indicators],
            indent=2,
            sort_keys=True
        )
