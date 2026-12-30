"""DESI∞ INFINITY SYSTEM V6.2.0 — Single runtime bridge connecting Truth-Seeking Engine to ATLAS."""

from typing import Dict, Iterable, List

from truth_seeking_engine.adversarial.correction_loop import compute_corrective_actions
from truth_seeking_engine.governance.weakness_risk_calculator import calculate_weakness_risk
from truth_seeking_engine.runtime.backend_router import route_claim_pipeline
from truth_seeking_engine.verification.abstention_calibrator import calibrate_verdict
from truth_seeking_engine.verification.hash_chain_ledger import HashChainLedger


def evaluate_claim_for_atlas(
    claim_id: str,
    support_score: float,
    contradiction_score: float,
    source_independence: float,
    entailed: bool,
    active_weaknesses: Iterable[str],
    is_mutable: bool = False,
    has_numeric_claim: bool = False,
    frame_instability: bool = False,
) -> Dict[str, object]:
    risk = calculate_weakness_risk(active_weaknesses)
    fixes = compute_corrective_actions(risk["active_weaknesses"])
    pipeline = route_claim_pipeline(is_mutable, has_numeric_claim, contradiction_score, frame_instability)
    calibration = calibrate_verdict(support_score, contradiction_score, source_independence, entailed)

    ledger = HashChainLedger()
    receipt = ledger.append(
        "CLAIM_EVALUATED",
        {"claim_id": claim_id, "risk_level": risk["risk_level"], "decision": calibration["decision"]},
    )

    return {
        "claim_id": claim_id,
        "decision": calibration["decision"],
        "risk": risk,
        "corrective_actions": fixes["corrective_actions"],
        "pipeline_stages": pipeline["pipeline_stages"],
        "audit_receipt_hash": receipt["hash"],
        "autonomous_clinical_authorization": False,
    }
