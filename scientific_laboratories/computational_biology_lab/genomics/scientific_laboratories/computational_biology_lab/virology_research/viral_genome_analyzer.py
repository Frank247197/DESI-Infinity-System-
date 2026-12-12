"""ATLAS Biology Lab - Viral Genome Analyzer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ViralGenome:
    virus_name: str
    genome_sequence: str

    def classify_genome(self) -> str:
        seq = self.genome_sequence.upper()
        if "U" in seq:
            return "RNA Virus"
        elif "T" in seq:
            return "DNA Virus"
        return "Unknown"

def self_test() -> bool:
    covid = ViralGenome("SARS-CoV-2", "AUGCUAGCUA")
    assert covid.classify_genome() == "RNA Virus"
    
    herpes = ViralGenome("HSV-1", "ATGCGTACGT")
    assert herpes.classify_genome() == "DNA Virus"
    print("viral_genome_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
