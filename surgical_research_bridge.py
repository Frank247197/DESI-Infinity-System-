"""DESI Infinity System - Surgical Research Bridge (v6.2.0).

This file fixes the alignment issue between the Historical Database
and the Literature Reviewer by acting as a translator.
"""
from __future__ import annotations
import logging
from typing import List

# Importing the two files you said are refusing to align
try:
    from surgical_historical_case_database import CaseDatabase, HistoricalCase
    from surgical_literature_retrieval import PaperSearch
except ImportError as e:
    raise ImportError(f"Ensure both database files are in the same folder: {e}")

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

class SurgicalResearchBridge:
    def __init__(self) -> None:
        self.db = CaseDatabase()
        # Set a default impact factor filter for literature
        self.literature = PaperSearch(query="", min_impact_factor=5.0)

    def align_patient_case_to_literature(self, case_id: str) -> dict:
        """Takes a historical case and finds the highest impact papers for it."""
        
        # 1. Get the case from the database
        # (Assuming CaseDatabase has a way to fetch by ID)
        if case_id not in self.db._cases:
            return {"error": "Case not found"}
            
        case = self.db._cases[case_id]
        
        # 2. Extract the diagnosis to use as the literature search query
        search_query = case.diagnosis
        
        # 3. Create dummy literature data that matches the PaperSearch format
        # (In a real system, this is where you would call the PubMed API)
        mock_pubmed_results = [
            {"title": f"New advances in {search_query}", "impact_factor": 12.5},
            {"title": f"Complications of {search_query}", "impact_factor": 3.0},
            {"title": f"Gold standard for {search_query}", "impact_factor": 8.2}
        ]
        
        # 4. Pass the data through the Literature Reviewer to filter it
        # We update the query in the literature search object
        self.literature.query = search_query
        aligned_papers = self.literature.filter_results(mock_pubmed_results)
        
        return {
            "case_id": case.case_id,
            "diagnosis": case.diagnosis,
            "historical_outcome": case.outcome,
            "aligned_literature": aligned_papers
        }

def self_test() -> bool:
    bridge = SurgicalResearchBridge()
    
    # 1. Add a case to the database
    bridge.db.add(HistoricalCase("C1", "Appendicitis", "Lap Appendectomy", "success"))
    
    # 2. Align it with the literature
    result = bridge.align_patient_case_to_literature("C1")
    
    # 3. Verify alignment
    assert result["case_id"] == "C1"
    assert result["diagnosis"] == "Appendicitis"
    assert len(result["aligned_literature"]) == 2 # Only the 12.5 and 8.2 impact factors should pass
    
    print("surgical_research_bridge: OK - Alignment Successful")
    return True

if __name__ == "__main__":
    self_test()
