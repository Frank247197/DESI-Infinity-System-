"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

2.5D/3D chiplet interposer Manhattan hop and congestion estimator.
"""

from typing import Dict, Tuple


def estimate_hop_latency(src: Tuple[int, int], dst: Tuple[int, int], hop_ns: float = 1.4) -> Dict[str, object]:
    hops = abs(src[0] - dst[0]) + abs(src[1] - dst[1])
    return {"src": src, "dst": dst, "hops": hops, "latency_ns": round(hops * hop_ns, 2)}
