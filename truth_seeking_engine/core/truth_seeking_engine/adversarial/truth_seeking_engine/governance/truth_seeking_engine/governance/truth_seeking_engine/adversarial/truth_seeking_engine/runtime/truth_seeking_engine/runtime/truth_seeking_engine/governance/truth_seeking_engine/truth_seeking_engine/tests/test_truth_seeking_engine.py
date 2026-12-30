"""DESI∞ INFINITY SYSTEM V6.2.0 — Smoke tests for the Truth-Seeking Engine weakness & risk suite.

Run: python -m unittest truth_seeking_engine/tests/test_truth_seeking_engine.py
"""

import unittest

from truth_seeking_engine.adversarial.consensus_collapse_guard import check_consensus_collapse
from truth_seeking_engine.governance.weakness_risk_calculator import calculate_weakness_risk
from truth_seeking_engine.runtime.atlas_truth_bridge import evaluate_claim_for_atlas


class TruthSeekingEngineTest(unittest.TestCase):
    def test_high_risk_blocks_auto_accept(self) -> None:
        res = calculate_weakness_risk(["zombie_citation_mismatch", "framing_polarization"])
        self.assertTrue(res["block_auto_accept"])

    def test_consensus_collapse_detected(self) -> None:
        out = check_consensus_collapse(num_models=3, distinct_source_roots=1)
        self.assertTrue(out["consensus_collapsed"])
        self.assertEqual(out["effective_votes"], 1)

    def test_atlas_bridge_abstains_without_entailment(self) -> None:
        out = evaluate_claim_for_atlas(
            claim_id="clm_001",
            support_score=0.9,
            contradiction_score=0.1,
            source_independence=0.8,
            entailed=False,
            active_weaknesses=["zombie_citation_mismatch"],
        )
        self.assertEqual(out["decision"], "ABSTAIN_INSUFFICIENT_GROUNDING")
        self.assertFalse(out["autonomous_clinical_authorization"])


if __name__ == "__main__":
    unittest.main()
