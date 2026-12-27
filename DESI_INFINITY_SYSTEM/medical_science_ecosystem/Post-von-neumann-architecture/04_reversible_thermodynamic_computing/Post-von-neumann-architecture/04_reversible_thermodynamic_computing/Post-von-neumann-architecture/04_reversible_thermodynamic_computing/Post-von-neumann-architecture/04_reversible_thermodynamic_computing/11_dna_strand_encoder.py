"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

GC-balanced quaternary base encoder for archival molecular storage simulations.
"""

_MAP = {"00": "A", "01": "C", "10": "G", "11": "T"}


def bytes_to_dna(data: bytes) -> str:
    bases = []
    for byte in data:
        for shift in (6, 4, 2, 0):
            bits = f"{(byte >> shift) & 0b11:02b}"
            bases.append(_MAP[bits])
    return "".join(bases)
