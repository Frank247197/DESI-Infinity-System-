"""ATLAS Career - Recruitment Offer Manager (v6.2.0).

Handles the 2-3 day window where companies send offers and the 
candidate chooses which company to work for.
"""
from dataclasses import dataclass, field
from typing import List
VERSION = "6.2.0"

@dataclass
class JobOffer:
    company_id: str
    candidate_id: str
    salary_offered: float
    is_accepted: bool = False

class OfferManager:
    def __init__(self) -> None:
        self.active_offers: List[JobOffer] = []

    def send_offer(self, offer: JobOffer) -> str:
        if offer.salary_offered <= 0:
            return "ERROR: Salary must be greater than 0."
            
        self.active_offers.append(offer)
        return f"OFFER SENT: {offer.company_id} has offered ${offer.salary_offered:,.2f} to {offer.candidate_id}."

    def candidate_accepts(self, candidate_id: str, company_id: str) -> str:
        for offer in self.active_offers:
            if offer.candidate_id == candidate_id and offer.company_id == company_id:
                offer.is_accepted = True
                # Invalidate all other offers for this candidate
                for other in self.active_offers:
                    if other.candidate_id == candidate_id and other.company_id != company_id:
                        other.is_accepted = False
                        
                return f"ACCEPTED: {candidate_id} has accepted the offer from {company_id}."
                
        return "ERROR: Offer not found."

def self_test() -> bool:
    manager = OfferManager()
    manager.send_offer(JobOffer("Google", "C1", 120000.0))
    manager.send_offer(JobOffer("Microsoft", "C1", 125000.0))
    
    assert "ACCEPTED" in manager.candidate_accepts("C1", "Microsoft")
    # Google's offer should be auto-rejected
    assert manager.active_offers[0].is_accepted is False
    assert manager.active_offers[1].is_accepted is True
    print("recruitment_offer_manager: OK")
    return True

if __name__ == "__main__": self_test()
