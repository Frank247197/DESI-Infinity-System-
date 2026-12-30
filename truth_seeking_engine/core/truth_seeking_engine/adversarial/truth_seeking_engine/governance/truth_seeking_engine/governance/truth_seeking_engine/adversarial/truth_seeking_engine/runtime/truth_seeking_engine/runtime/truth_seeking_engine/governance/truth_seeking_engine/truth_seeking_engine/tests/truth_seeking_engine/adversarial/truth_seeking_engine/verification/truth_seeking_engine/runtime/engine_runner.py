"""DESI∞ INFINITY SYSTEM V6.2.0 — End-to-end Truth-Seeking Engine runner."""

from typing import Dict, Iterable, List

from truth_seeking_engine.adversarial.adversarial_injection_guard import scan_for_injection
from truth_seeking_engine.adversarial.consensus_collapse_guard import check_consensus_collapse
from truth_seeking_engine.core.claim_decomposer import decompose_text
from truth_seeking_engine.runtime.atlas_truth_bridge import evaluate_claim_for_atlas
from truth_seeking_engine.verification.citation_sla_gate import enforce_citation_sla
from truth_seeking_engine.verification.span_entailment_verifier import verify_claim_against_spans


def run_truth_pipeline(
    text: str,
    spans: Iterable[str],
    citation_urls: Iterable[str],
    category: str = "scientific_consensus",
    oldest_source_age_days: float = 0.0,
    num_models: int = 2,
    distinct_source_roots: int = 2,
    active_weaknesses: Iterable[str] = (),
    domain: str = "general",
) -> Dict[str, object]:
    injection = scan_for_injection(text)
    if injection["quarantine_required"]:
        return {
            "status": "QUARANTINED_INJECTION",
            "injection": injection,
            "claims": [],
            "autonomous_clinical_authorization": False,
        }

    sla = enforce_citation_sla(category, citation_urls, oldest_source_age_days)
    collapse = check_consensus_collapse(num_models, distinct_source_roots)
    claims = decompose_text(text, domain=domain)

    span_list: List[str] = list(spans)
    evaluated = []
    for clm in claims:
        ent = verify_claim_against_spans(clm.statement, span_list)
        indep = 0.25 if collapse["consensus_collapsed"] else 0.80
        verdict = evaluate_claim_for_atlas(
            claim_id=clm.claim_id,
            support_score=float(ent["best_coverage"]),
            contradiction_score=0.0,
            source_independence=indep,
            entailed=bool(ent["entailed"]) and bool(sla["passed"]),
            active_weaknesses=list(active_weaknesses),
            is_mutable=category in {"pricing_or_quota", "policy_or_law", "live_status_or_outage"},
            has_numeric_claim=any(ch.isdigit() for ch in clm.statement),
        )
        evaluated.append({"claim": clm.statement, "entailment": ent, "evaluation": verdict})

    return {
        "status": "COMPLETED",
        "sla": sla,
        "consensus_collapse": collapse,
        "claims": evaluated,
        "autonomous_clinical_authorization": False,
    }
