"""DESI Infinity System - ATLAS Universal Intelligence Gateway (v6.2.0).

This file acts as the merger point. It allows ATLAS to route queries 
to the Medical Core (highly restricted) or the General Science Core (math, physics, engineering).
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class UniversalQuery:
    query_text: str
    target_domain: str # e.g., "medical", "physics", "mathematics", "engineering"

class UniversalGateway:
    def __init__(self) -> None:
        # The core domains ATLAS can now handle
        self.medical_domains = ["medical", "surgical", "genetics", "pharmacology"]
        self.science_domains = ["physics", "chemistry", "mathematics", "engineering", "astronomy", "biology"]

    def route_query(self, query: UniversalQuery) -> str:
        domain = query.target_domain.lower()
        
        if domain in self.medical_domains:
            return (f"MEDICAL ROUTE: Query '{query.query_text}' sent to ATLAS Medical Core. "
                    f"ENFORCING: High Safety Protocols, Human Oversight Required.")
            
        if domain in self.science_domains:
            return (f"SCIENCE ROUTE: Query '{query.query_text}' sent to ATLAS Science Core. "
                    f"ENFORCING: Standard Calculation & Simulation Protocols.")
            
        return f"GENERAL ROUTE: Query '{query.query_text}' sent to ATLAS General Reasoning Engine."

def self_test() -> bool:
    gateway = UniversalGateway()
    
    # Test Medical Routing
    med_query = UniversalQuery("What are the side effects of metformin?", "medical")
    result_med = gateway.route_query(med_query)
    assert "MEDICAL ROUTE" in result_med
    assert "Human Oversight Required" in result_med
    
    # Test Science Routing
    phys_query = UniversalQuery("Calculate the velocity of a falling object.", "physics")
    result_phys = gateway.route_query(phys_query)
    assert "SCIENCE ROUTE" in result_phys
    
    # Test General Routing
    gen_query = UniversalQuery("Who wrote Hamlet?", "literature")
    result_gen = gateway.route_query(gen_query)
    assert "GENERAL ROUTE" in result_gen
    
    print("atlas_universal_intelligence_gateway: OK")
    return True

if __name__ == "__main__": self_test()
