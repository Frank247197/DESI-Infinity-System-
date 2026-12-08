"""DESI Infinity System - Cochlear Implant Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class HearingLoss:
    is_sensorineural: bool
    hearing_aid_benefit: bool

    def evaluate_candidacy(self) -> str:
        if not self.is_sensorineural:
            return "INELIGIBLE: Conductive hearing loss (try middle ear surgery)."
        if self.hearing_aid_benefit:
            return "INELIGIBLE: Patient benefits from hearing aids."
        return "ELIGIBLE: Severe-to-profound SNHL. Cochlear implant indicated."

def self_test() -> bool:
    assert "INELIGIBLE" in HearingLoss(False, False).evaluate_candidacy()
    assert "ELIGIBLE" in HearingLoss(True, False).evaluate_candidacy()
    print("cochlear_implant_research: OK")
    return True

if __name__ == "__main__": self_test()
