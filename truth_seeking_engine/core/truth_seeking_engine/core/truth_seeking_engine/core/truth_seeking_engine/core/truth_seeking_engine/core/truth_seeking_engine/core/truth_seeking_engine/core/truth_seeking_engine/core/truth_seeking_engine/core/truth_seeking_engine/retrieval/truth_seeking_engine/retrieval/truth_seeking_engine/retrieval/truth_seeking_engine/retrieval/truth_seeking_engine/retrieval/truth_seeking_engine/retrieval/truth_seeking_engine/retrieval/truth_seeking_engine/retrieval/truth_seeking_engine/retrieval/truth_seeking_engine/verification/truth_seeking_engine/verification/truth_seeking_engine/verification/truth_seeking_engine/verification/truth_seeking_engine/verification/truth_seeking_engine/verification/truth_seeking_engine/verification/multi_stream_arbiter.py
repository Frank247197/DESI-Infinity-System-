"""DESI∞ INFINITY SYSTEM V6.2.0 — Arbitrates across web, docs, and rival models."""

from typing import Dict, Mapping


def arbitrate_streams(stream_verdicts: Mapping[str, str]) -> Dict[str, object]:
    counts: Dict[str, int] = {}
    for verdict in stream_verdicts.values():
        key = verdict.strip().lower()
        counts[key] = counts.get(key, 0) + 1

    if not counts:
        return {"consensus": "insufficient_evidence", "disagreement": False, "counts": {}}

    top_verdict, top_count = max(counts.items(), key=lambda kv: (kv[1], kv[0]))
    total = sum(counts.values())
    disagreement = len(counts) > 1 and (top_count / total) < 0.75
    return {
        "consensus": "contested" if disagreement else top_verdict,
        "disagreement": disagreement,
        "counts": counts,
    }
