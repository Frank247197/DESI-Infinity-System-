"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

XOR-delta reversible state rollback helper for long-running compute graphs.
"""

from typing import List


def encode_xor_delta(current: List[int], previous: List[int]) -> List[int]:
    n = max(len(current), len(previous))
    return [
        (current[i] if i < len(current) else 0) ^ (previous[i] if i < len(previous) else 0)
        for i in range(n)
    ]


def decode_xor_delta(delta: List[int], previous: List[int]) -> List[int]:
    return encode_xor_delta(delta, previous)
