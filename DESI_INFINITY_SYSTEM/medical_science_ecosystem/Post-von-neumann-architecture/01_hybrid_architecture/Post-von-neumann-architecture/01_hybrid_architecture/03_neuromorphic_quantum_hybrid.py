"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Spike-encoded parameter routing between neuromorphic cores and QPU decoders.
"""

from typing import Dict, Sequence


def route_spikes_to_decoder(spike_counts: Sequence[int], gain: float = 0.01) -> Dict[str, object]:
    total_spikes = sum(max(0, s) for s in spike_counts)
    encoded_angles = [round((s * gain) % 3.14159, 4) for s in spike_counts]
    return {
        "total_spikes": total_spikes,
        "encoded_angles": encoded_angles,
        "decoder_ready": len(encoded_angles) > 0,
    }
