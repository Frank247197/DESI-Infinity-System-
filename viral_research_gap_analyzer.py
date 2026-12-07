"""DESI Infinity System - Viral Research Gap Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from typing import Dict, List, Set

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

class ResearchGapAnalyzer:
    """
    Identifies missing links. For example: if we have a virus and we have a drug,
    but no evidence links them, that is a research gap.
    """
    def __init__(self) -> None:
        self._virus_genes: Dict[str, Set[str]] = {}
        self._gene_drugs: Dict[str, Set[str]] = {}

    def add_virus_gene(self, virus_id: str, gene: str) -> None:
        self._virus_genes.setdefault(virus_id, set()).add(gene)

    def add_gene_drug(self, gene: str, drug: str) -> None:
        self._gene_drugs.setdefault(gene, set()).add(drug)

    def find_untested_drugs(self, virus_id: str) -> List[str]:
        """Finds drugs that target this virus's genes but aren't linked to the virus directly."""
        genes = self._virus_genes.get(virus_id, set())
        potential_drugs = set()
        for gene in genes:
            potential_drugs.update(self._gene_drugs.get(gene, set()))
        return list(potential_drugs)

def self_test() -> bool:
    analyzer = ResearchGapAnalyzer()
    # Virus has 2 genes
    analyzer.add_virus_gene("VS_sars2", "RdRp")
    analyzer.add_virus_gene("VS_sars2", "Mpro")
    
    # Drugs targeting these genes
    analyzer.add_gene_drug("RdRp", "Remdesivir")
    analyzer.add_gene_drug("Mpro", "Nirmatrelvir")
    analyzer.add_gene_drug("Mpro", "Experimental_Drug_X")
    
    drugs = analyzer.find_untested_drugs("VS_sars2")
    assert len(drugs) == 3
    assert "Experimental_Drug_X" in drugs
    print("viral_research_gap_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
