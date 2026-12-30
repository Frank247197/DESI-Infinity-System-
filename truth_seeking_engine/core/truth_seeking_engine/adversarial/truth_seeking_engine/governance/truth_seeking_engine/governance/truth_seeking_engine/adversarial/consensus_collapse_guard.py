"""DESI∞ INFINITY SYSTEM V6.2.0 — Prevents fake agreement built from shared upstream data."""

from typing import Dict


def check_consensus_collapse(num_models: int, distinct_source_roots: int) -> Dict[str, object]:
    collapsed = num_models >= 2 and distinct_source_roots <= 1
    return {
        "num_models": num_models,
        "distinct_source_roots": distinct_source_roots,
        "consensus_collapsed": collapsed,
        "effective_votes": min(num_models, max(0, distinct_source_roots)),
    }
