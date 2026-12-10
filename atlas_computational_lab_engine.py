"""DESI Infinity System - ATLAS Computational Lab Engine (v6.2.0).

Allows students to run bioinformatics algorithms on virtual datasets.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class GenomeSequence:
    seq_id: str
    bases: str

class ComputationalLab:
    def calculate_gc_content(self, sequences: List[GenomeSequence]) -> dict:
        """Calculates the GC content of multiple genomes (a common bioinformatics task)."""
        results = {}
        for seq in sequences:
            bases = seq.bases.upper()
            if not bases:
                results[seq.seq_id] = 0.0
                continue
                
            gc_count = bases.count("G") + bases.count("C")
            gc_pct = (gc_count / len(bases)) * 100
            results[seq.seq_id] = round(gc_pct, 2)
            
        return results

def self_test() -> bool:
    lab = ComputationalLab()
    seqs = [GenomeSequence("S1", "GGCC"), GenomeSequence("S2", "ATAT")]
    results = lab.calculate_gc_content(seqs)
    
    assert results["S1"] == 100.0
    assert results["S2"] == 0.0
    print("atlas_computational_lab_engine: OK")
    return True

if __name__ == "__main__": self_test()
