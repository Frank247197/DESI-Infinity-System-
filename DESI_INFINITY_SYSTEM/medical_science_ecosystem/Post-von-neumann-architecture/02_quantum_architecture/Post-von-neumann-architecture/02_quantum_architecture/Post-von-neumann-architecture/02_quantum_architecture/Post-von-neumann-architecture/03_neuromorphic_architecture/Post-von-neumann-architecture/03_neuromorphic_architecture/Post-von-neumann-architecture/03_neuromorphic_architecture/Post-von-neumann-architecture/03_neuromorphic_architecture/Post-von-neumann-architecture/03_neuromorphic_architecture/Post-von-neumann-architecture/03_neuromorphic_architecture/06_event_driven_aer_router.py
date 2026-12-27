"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Address-Event Representation (AER) packet router for sparse spike streams.
"""

from typing import Dict, Iterable, List, Tuple


def route_aer_events(events: Iterable[Tuple[int, int]]) -> Dict[str, object]:
    routed: List[Tuple[int, int]] = [(neuron_id, timestamp) for neuron_id, timestamp in events if neuron_id >= 0]
    return {"routed_count": len(routed), "events": routed}
