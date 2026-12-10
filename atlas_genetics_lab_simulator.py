"""DESI Infinity System - ATLAS Genetics Lab Simulator (v6.2.0).

Students can simulate DNA transcription, translation, and mutations.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

class GeneticsLab:
    def transcribe_dna_to_rna(self, dna_sequence: str) -> str:
        if not dna_sequence: return "ERROR: Empty sequence."
        # Replace Thymine (T) with Uracil (U)
        return dna_sequence.upper().replace("T", "U")

    def simulate_point_mutation(self, dna_sequence: str, position: int, new_base: str) -> str:
        if position >= len(dna_sequence) or position < 0:
            return "ERROR: Position out of bounds."
            
        seq_list = list(dna_sequence.upper())
        old_base = seq_list[position]
        seq_list[position] = new_base.upper()
        
        mutated_seq = "".join(seq_list)
        return f"MUTATION SUCCESSFUL: Base {old_base} at position {position} changed to {new_base}. New sequence: {mutated_seq}"

def self_test() -> bool:
    lab = GeneticsLab()
    assert lab.transcribe_dna_to_rna("ATGC") == "AUGC"
    assert "changed to G" in lab.simulate_point_mutation("ATGC", 0, "G")
    print("atlas_genetics_lab_simulator: OK")
    return True

if __name__ == "__main__": self_test()
