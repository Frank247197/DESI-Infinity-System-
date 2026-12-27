"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Lightweight parity checksum guard for synthetic archival sequence blocks.
"""

from typing import Dict, Sequence


def compute_block_parity(blocks: Sequence[bytes]) -> Dict[str, object]:
    parity = bytearray()
    width = max((len(b) for b in blocks), default=0)
    for i in range(width):
        acc = 0
        for blk in blocks:
            if i < len(blk):
                acc ^= blk[i]
        parity.append(acc)
    return {"block_count": len(blocks), "parity_hex": parity.hex()}
