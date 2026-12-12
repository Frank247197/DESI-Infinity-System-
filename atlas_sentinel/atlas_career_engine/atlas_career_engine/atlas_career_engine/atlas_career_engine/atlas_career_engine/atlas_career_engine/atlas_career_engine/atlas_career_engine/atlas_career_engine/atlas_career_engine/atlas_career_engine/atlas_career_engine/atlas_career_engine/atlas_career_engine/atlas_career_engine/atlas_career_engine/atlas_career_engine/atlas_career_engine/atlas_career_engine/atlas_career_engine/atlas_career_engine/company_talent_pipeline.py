"""ATLAS Career - Company Talent Pipeline (v6.2.0).

Allows companies to view broadcasted candidates in their dashboard.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class CompanyDashboard:
    company_id: str
    viewed_candidates: List[str] = None

    def __post_init__(self) -> None:
        if self.viewed_candidates is None:
            self.viewed_candidates = []

class TalentPipeline:
    def view_inbox(self, dashboard: CompanyDashboard, inbox: List[str]) -> str:
        if not inbox:
            return "INBOX EMPTY: No candidates broadcasted to this company yet."
            
        # Mark as viewed
        dashboard.viewed_candidates.extend(inbox)
        return f"DASHBOARD: {dashboard.company_id} has {len(inbox)} new top-tier candidates to review."

def self_test() -> bool:
    dashboard = CompanyDashboard("Google")
    inbox = ["Candidate_1", "Candidate_2", "Candidate_3"]
    
    result = TalentPipeline().view_inbox(dashboard, inbox)
    assert "3 new top-tier candidates" in result
    assert len(dashboard.viewed_candidates) == 3
    print("company_talent_pipeline: OK")
    return True

if __name__ == "__main__": self_test()
