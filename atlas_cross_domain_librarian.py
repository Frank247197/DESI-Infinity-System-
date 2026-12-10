"""DESI Infinity System - ATLAS Cross-Domain Librarian (v6.2.0).

If a specific professor (e.g., Physics) is asked about a book outside 
their domain (e.g., Biology), this engine detects the mismatch and 
instantly "switches" the professor to the correct expert.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class QueryContext:
    current_professor_domain: str
    book_topic: str

class CrossDomainLibrarian:
    def check_expertise(self, context: QueryContext) -> str:
        prof = context.current_professor_domain.lower()
        topic = context.book_topic.lower()
        
        if prof != topic:
            return f"PROFESSOR SWITCH REQUIRED: The {prof} professor is not the expert here. Calling the {topic.capitalize()} professor to handle this book."
            
        return "EXPERT MATCH: The current professor is fully qualified to explain this."

def self_test() -> bool:
    librarian = CrossDomainLibrarian()
    
    mismatch = QueryContext("physics", "biology")
    assert "SWITCH REQUIRED" in librarian.check_expertise(mismatch)
    
    match = QueryContext("physics", "physics")
    assert "EXPERT MATCH" in librarian.check_expertise(match)
    print("atlas_cross_domain_librarian: OK")
    return True

if __name__ == "__main__": self_test()
