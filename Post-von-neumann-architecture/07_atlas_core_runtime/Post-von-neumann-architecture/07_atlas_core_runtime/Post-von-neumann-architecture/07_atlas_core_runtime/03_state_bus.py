"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS.

Shared key-value state bus for cross-architecture coordination.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Optional


@dataclass
class AtlasStateBus:
    channels: Dict[str, Any] = field(default_factory=dict)

    def publish(self, channel: str, payload: Any) -> None:
        self.channels[channel] = payload

    def read(self, channel: str) -> Optional[Any]:
        return self.channels.get(channel)
