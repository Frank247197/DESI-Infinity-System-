"""ATLAS UKRC - Evidence Classifier (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Claim:
    claim_id: str
    source_type: str # "peer_reviewed", "preclinical", "hypothesis", "speculative"

class EvidenceClassifier:
    def classify(self, claim: Claim) -> str:
        mapping = {
            "peer_reviewed": "ESTABLISHED: Peer-reviewed research.",
            "preclinical": "EARLY-STAGE: Preclinical evidence only.",
            "hypothesis": "UNVERIFIED: Hypothesis, requires testing.",
            "speculative": "SPECULATIVE: Theoretical concept."
        }
        return mapping.get(claim.source_type, "UNKNOWN: Evidence class not recognized.")

def self_test() -> bool:
    clf = EvidenceClassifier()
    assert "ESTABLISHED" in clf.classify(Claim("C1", "peer_reviewed"))
    assert "SPECULATIVE" in clf.classify(Claim("C2", "speculative"))
    print("evidence_classifier: OK")
    return True

if __name__ == "__main__": self_test()
