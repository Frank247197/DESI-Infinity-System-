"""DESI∞ INFINITY SYSTEM V6.2.0 — ASTM/LIS2-A2 analyzer frame encoder/decoder."""

from typing import Dict, List


def parse_astm_frames(frames: List[str]) -> List[Dict[str, object]]:
    parsed: List[Dict[str, object]] = []
    for frame in frames:
        body = frame.strip().lstrip("\x02").rstrip("\x03\r\n")
        parts = body.split("|")
        record_type = parts[0][1:] if len(parts[0]) > 1 else parts[0]
        parsed.append({"record_type": record_type, "fields": parts[1:]})
    return parsed


def build_astm_query_frame(seq: int, specimen_id: str) -> str:
    return f"{seq}Q|1|^{specimen_id}||ALL||||||||O"
