"""DESI∞ INFINITY SYSTEM V6.2.0 — Role-based multi-engine router avoiding single-model failure."""

from typing import Dict, List


def route_claim_pipeline(
    is_mutable: bool,
    has_numeric_claim: bool,
    contradiction_score: float,
    frame_instability: bool,
) -> Dict[str, object]:
    stages: List[str] = ["primary_grounded_draft"]
    if is_mutable:
        stages.append("freshness_web_refresh")
    if has_numeric_claim:
        stages.append("deterministic_math_code_check")
    stages.append("parallel_challenger_fanout")
    if contradiction_score >= 0.35 or frame_instability:
        stages.append("adversarial_spec_audit")
    stages.append("hash_chain_commit")
    return {"pipeline_stages": stages, "single_model_trusted": False}
