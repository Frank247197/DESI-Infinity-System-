"""DESI∞ INFINITY SYSTEM V6.2.0 — Catalog of known failure modes across frontier AIs."""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class EngineProfile:
    engine_id: str
    strengths: List[str]
    weaknesses: List[str]
    mitigation_modules: List[str] = field(default_factory=list)


ENGINE_PROFILES: Dict[str, EngineProfile] = {
    "grok": EngineProfile(
        engine_id="grok",
        strengths=["real_time_social_signal", "multi_hop_deep_search", "counter_query_fanout"],
        weaknesses=["framing_polarization", "noisy_social_sources", "opaque_self_eval"],
        mitigation_modules=["framing_perturbation_auditor.py", "source_tier_scorer.py", "hash_chain_ledger.py"],
    ),
    "perplexity": EngineProfile(
        engine_id="perplexity",
        strengths=["retrieval_first_attribution", "fast_inline_citations", "source_synthesis"],
        weaknesses=["zombie_citation_mismatch", "over_claimed_summaries", "snippet_tunnel_vision"],
        mitigation_modules=["span_entailment_verifier.py", "rag_chunk_aligner.py", "scope_guard.py"],
    ),
    "chatgpt": EngineProfile(
        engine_id="chatgpt",
        strengths=["broad_general_synthesis", "structured_reasoning", "tool_ecosystem"],
        weaknesses=["parametric_cutoff_drift", "sycophancy_under_pushback", "fluent_overconfidence"],
        mitigation_modules=["freshness_gate.py", "sycophancy_filter.py", "abstention_calibrator.py"],
    ),
    "claude": EngineProfile(
        engine_id="claude",
        strengths=["spec_and_code_critique", "conservative_grounding", "long_doc_coherence"],
        weaknesses=["latency_cost_throttling", "polish_masking_uncertainty", "over_cautious_refusals"],
        mitigation_modules=["backend_router.py", "abstention_calibrator.py", "multi_stream_arbiter.py"],
    ),
    "deepseek": EngineProfile(
        engine_id="deepseek",
        strengths=["low_cost_moe_throughput", "parallel_hypothesis_fanout", "math_code_reasoning"],
        weaknesses=["uneven_long_doc_retention", "consensus_over_primary_source", "regional_constraints"],
        mitigation_modules=["provenance_dag_auditor.py", "deterministic_claim_checker.py", "backend_router.py"],
    ),
    "gemini": EngineProfile(
        engine_id="gemini",
        strengths=["native_multimodality", "long_context_synthesis", "search_grounded_workflows"],
        weaknesses=["over_synthesis_from_noisy_snippets", "tier_routing_variance", "summary_compression_loss"],
        mitigation_modules=["span_entailment_verifier.py", "retrieval_sanitizer.py", "contradiction_graph.py"],
    ),
}
