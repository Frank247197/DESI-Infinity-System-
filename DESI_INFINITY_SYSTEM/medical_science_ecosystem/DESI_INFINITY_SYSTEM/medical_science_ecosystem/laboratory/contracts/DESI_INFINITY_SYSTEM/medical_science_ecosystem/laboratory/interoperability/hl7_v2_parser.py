"""DESI∞ INFINITY SYSTEM V6.2.0 — Lightweight HL7 v2 ORU/ORM segment parser."""

from typing import Dict, List


def parse_hl7_message(raw_message: str) -> Dict[str, object]:
    segments: Dict[str, List[List[str]]] = {}
    for line in raw_message.splitlines():
        cleaned = line.strip()
        if not cleaned:
            continue
        fields = cleaned.split("|")
        seg_id = fields[0]
        segments.setdefault(seg_id, []).append(fields)

    observations = []
    for obx in segments.get("OBX", []):
        observations.append(
            {
                "set_id": obx[1] if len(obx) > 1 else "",
                "value_type": obx[2] if len(obx) > 2 else "",
                "identifier": obx[3] if len(obx) > 3 else "",
                "value": obx[5] if len(obx) > 5 else "",
                "units": obx[6] if len(obx) > 6 else "",
                "flags": obx[8] if len(obx) > 8 else "",
            }
        )

    return {
        "segment_counts": {k: len(v) for k, v in segments.items()},
        "observations": observations,
        "simulation_only": True,
    }
