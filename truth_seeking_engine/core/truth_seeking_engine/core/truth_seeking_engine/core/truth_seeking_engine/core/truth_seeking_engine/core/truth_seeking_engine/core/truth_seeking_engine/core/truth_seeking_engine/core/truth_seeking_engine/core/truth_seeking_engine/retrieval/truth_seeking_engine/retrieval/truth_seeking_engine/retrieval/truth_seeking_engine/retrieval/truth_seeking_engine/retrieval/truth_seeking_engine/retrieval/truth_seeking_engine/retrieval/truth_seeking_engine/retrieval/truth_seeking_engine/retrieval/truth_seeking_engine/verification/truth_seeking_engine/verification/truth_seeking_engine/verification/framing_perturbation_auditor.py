"""DESI∞ INFINITY SYSTEM V6.2.0 — Flags verdicts that flip under framing shifts."""

from typing import Dict, Mapping


def audit_framing_stability(verdicts_by_frame: Mapping[str, str]) -> Dict[str, object]:
    normalized = {k: v.strip().lower() for k, v in verdicts_by_frame.items()}
    unique_verdicts = sorted(set(normalized.values()))
    flipped = len(unique_verdicts) > 1
    return {
        "frames_tested": len(normalized),
        "unique_verdicts": unique_verdicts,
        "frame_instability": flipped,
        "recommended_status": "contested" if flipped else (unique_verdicts[0] if unique_verdicts else "insufficient_evidence"),
    }
