"""DESI Infinity System - Human vs Viral Sequence Distinction (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class SequenceClassification:
    seq_id: str
    origin: str # "exogenous_infection", "endogenous_viral_element", "human"
    is_active_infection: bool
    confidence: float

class SequenceDistinctionEngine:
    """
    CRITICAL SAFETY ENGINE: Ensures viral-like sequences found in human DNA
    are classified as EVEs, NOT active infections.
    """
    def classify(self, seq_id: str, viral_homology: float, is_human_genome: bool, is_integrated: bool) -> SequenceClassification:
        if not (0.0 <= viral_homology <= 1.0):
            raise ValueError("viral_homology must be 0-1")

        if is_human_genome and is_integrated:
            return SequenceClassification(seq_id, "endogenous_viral_element", False, 0.95)
        elif is_human_genome and not is_integrated:
            return SequenceClassification(seq_id, "human", False, 0.99)
        elif not is_human_genome and viral_homology > 0.8:
            return SequenceClassification(seq_id, "exogenous_infection", True, 0.90)
        
        return SequenceClassification(seq_id, "unknown", False, 0.50)

def self_test() -> bool:
    engine = SequenceDistinctionEngine()
    
    # Integrated human viral sequence -> EVE, NOT active infection
    r1 = engine.classify("S1", 0.90, is_human_genome=True, is_integrated=True)
    assert r1.origin == "endogenous_viral_element" and r1.is_active_infection is False
    
    # Free viral sequence -> Active infection
    r2 = engine.classify("S2", 0.95, is_human_genome=False, is_integrated=False)
    assert r2.origin == "exogenous_infection" and r2.is_active_infection is True
    
    # Normal human sequence
    r3 = engine.classify("S3", 0.05, is_human_genome=True, is_integrated=False)
    assert r3.origin == "human" and r3.is_active_infection is False
    print("human_viral_sequence_distinction: OK")
    return True

if __name__ == "__main__":
    self_test()
