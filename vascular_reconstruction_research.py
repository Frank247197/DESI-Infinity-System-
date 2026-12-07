"""DESI Infinity System - Vascular Reconstruction Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class BypassGraft:
    graft_id: str
    conduit_type: str # Autologous (vein), Synthetic (PTFE/Dacron)
    infection_present: bool

class VascularReconstructionResearch:
    def select_conduit(self, graft: BypassGraft) -> str:
        """Recommends the safest graft material based on the surgical field."""
        c_type = graft.conduit_type.lower()
        
        if graft.infection_present:
            if c_type == "synthetic":
                raise RuntimeError("CONTRAINDICATION: Never place synthetic graft in infected field. Risk of catastrophic graft infection.")
            return "REQUIRED: Autologous vein (e.g., great saphenous) is mandatory in infected fields."
            
        if c_type == "autologous":
            return "PREFERRED: Autologous vein has highest long-term patency."
        elif c_type == "synthetic":
            return "ACCEPTABLE: Synthetic grafts (PTFE) are acceptable for large vessels (e.g., aorta)."
            
        return "UNKNOWN: Invalid conduit type."

def self_test() -> bool:
    research = VascularReconstructionResearch()
    
    clean_bypass = BypassGraft("B1", "Autologous", False)
    assert "PREFERRED" in research.select_conduit(clean_bypass)
    
    infected_bypass = BypassGraft("B2", "Synthetic", True)
    try:
        research.select_conduit(infected_bypass)
        raise AssertionError("Expected contraindication error")
    except RuntimeError:
        pass
    print("vascular_reconstruction_research: OK")
    return True

if __name__ == "__main__":
    self_test()
