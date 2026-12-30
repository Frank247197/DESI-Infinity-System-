"""DESI∞ INFINITY SYSTEM V6.2.0 — Applies corrective guards for each detected weakness."""

from typing import Dict, Iterable, List

_FIX_MAP: Dict[str, str] = {
    "zombie_citation_mismatch": "DROP_CITATION_AND_REQUIRE_SPAN_MATCH",
    "framing_polarization": "MARK_CONTESTED_AND_SHOW_BOTH_FRAMES",
    "parametric_cutoff_drift": "FORCE_LIVE_RETRIEVAL_REFRESH",
    "sycophancy_under_pushback": "RE_EVALUATE_WITH_NEUTRAL_PREMISE",
    "fluent_overconfidence": "APPLY_ABSTENTION_CALIBRATION",
    "consensus_over_primary_source": "DOWNWEIGHT_ECHO_SOURCES",
}


def compute_corrective_actions(detected_weaknesses: Iterable[str]) -> Dict[str, object]:
    actions: List[str] = []
    for w in sorted({x.strip().lower() for x in detected_weaknesses if x.strip()}):
        actions.append(_FIX_MAP.get(w, "FLAG_FOR_HUMAN_REVIEW"))
    return {"corrective_actions": actions, "count": len(actions)}
