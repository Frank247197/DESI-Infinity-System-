"""ATLAS UKRC - Response Labeler (v6.2.0).

CRITICAL SAFETY FILE: Ensures all AI-generated answers are clearly labeled 
so users know they are not human experts.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class CommunityResponse:
    text: str
    generated_by: str # "ATLAS_AI", "HUMAN_EXPERT", "HUMAN_COMMUNITY"

class ResponseLabeler:
    def format_response(self, response: CommunityResponse) -> str:
        if response.generated_by == "ATLAS_AI":
            return f"[🤖 ATLAS AI ASSISTANT]: {response.text}\n(Note: This is an AI-generated explanation. Always verify with human experts.)"
            
        elif response.generated_by == "HUMAN_EXPERT":
            return f"[🏅 VERIFIED EXPERT]: {response.text}\n(Note: Credentials independently verified.)"
            
        return f"[👤 COMMUNITY MEMBER]: {response.text}"

def self_test() -> bool:
    labeler = ResponseLabeler()
    
    ai_resp = CommunityResponse("Here is how gravity works...", "ATLAS_AI")
    assert "ATLAS AI ASSISTANT" in labeler.format_response(ai_resp)
    
    expert_resp = CommunityResponse("As a physicist, I can confirm...", "HUMAN_EXPERT")
    assert "VERIFIED EXPERT" in labeler.format_response(expert_resp)
    print("response_labeler: OK")
    return True

if __name__ == "__main__": self_test()
