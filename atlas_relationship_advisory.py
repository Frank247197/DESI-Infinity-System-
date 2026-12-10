"""DESI Infinity System - ATLAS Relationship Advisory (v6.2.0).

Provides social and relationship advice based on communication psychology.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class RelationshipQuery:
    context: str # e.g., "argument", "dating", "business"
    user_feeling: str # e.g., "angry", "nervous"

class RelationshipAdvisory:
    def give_advice(self, query: RelationshipQuery) -> str:
        context = query.context.lower()
        feeling = query.user_feeling.lower()
        
        if context == "argument" and feeling == "angry":
            return "ADVICE: Do not send that text right now. Take 10 minutes to breathe. Use 'I feel' statements instead of blaming."
            
        if context == "dating" and feeling == "nervous":
            return "ADVICE: It's normal to be nervous. Ask open-ended questions about their passions to take the pressure off yourself."
            
        if context == "business" and feeling == "frustrated":
            return "ADVICE: Keep the message strictly professional. Remove emotional language and focus on the contract facts."
            
        return "ADVICE: Listen actively and communicate your boundaries clearly."

def self_test() -> bool:
    advisor = RelationshipAdvisory()
    
    angry_text = RelationshipQuery("argument", "angry")
    assert "Take 10 minutes" in advisor.give_advice(angry_text)
    
    nervous_date = RelationshipQuery("dating", "nervous")
    assert "open-ended questions" in advisor.give_advice(nervous_date)
    
    print("atlas_relationship_advisory: OK")
    return True

if __name__ == "__main__": self_test()
